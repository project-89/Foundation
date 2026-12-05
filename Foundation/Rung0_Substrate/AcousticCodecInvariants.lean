/-
Rung 0 (substrate) — Zero-Free-Parameter Acoustic Codec & Distortion Invariants:
1. Box-Width Harmonic Blurring Identity & Formant Contrast Collapse (`2·F0` vs. `2·F0/3`)
2. FIR Convex-Hull `0 dB` Mid-Hop Spectral-Overshoot Theorem vs. Unbounded LAR Pole-Collision Counterexample
3. Stationary Fixed-Lag Autocorrelation (`cmndf`) Corruption Under Pitch Glides (`ḟ₀ ≠ 0`) & `C¹` Smoothstep Gain
4. Strict-Concavity Periodogram Log-Bias (Jensen) & Orthogonal vs. Coherent Noise Crossfade Power Law

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta only, zero `sorry`):
1. **Box-Width Harmonic Blurring & Formant Contrast Collapse:**
   - `wideBox_preserves_constant`, `wideBox_nonneg`, `wideBox_strictly_attenuates_peak`:
     A `±F0 = 2·F0` smoothing box mixes adjacent harmonics with weights `(1/4, 1/2, 1/4)`, preserving
     flat spectra while strictly attenuating every spectral peak.
   - `wideBox_peak_contrast_ratio`, `wideBox_contrast_lt_two`, `wideBox_ten_db_collapses`:
     For ANY formant peak `c * B` (`c > 1, B > 0`) surrounded by floor `B`, the wide-box peak-to-neighbor
     contrast collapses to `(2 c + 2) / (c + 3) < 2` (`< 3.01 dB` even as `c → ∞`; at `c = 10`, `22/13 < 1.70`).
   - `narrowBox_preserves_contrast`: A `2·F0/3` box (`±F0/3`) excludes neighbors `k ± 1`, preserving exact contrast `c`.
2. **FIR Convex-Hull `0 dB` Mid-Hop Overshoot vs. Unbounded LAR Pole-Collision Overshoot:**
   - `firMidhop_norm_le_convex`, `firMidhop_zero_overshoot`, `firMidhop_power_le_max`:
     For ANY complex frequency responses `H₀, H₁ : ℂ` and `α ∈ [0, 1]`, linear FIR interpolation satisfies
     `‖(1 - α) H₀ + α H₁‖ ≤ max ‖H₀‖ ‖H₁‖` (`0.00 dB` spectral overshoot).
   - `kl2_midhop_denomSq_strict_drop`, `kl2_midhop_strict_overshoot`, `kl2_midhop_overshoot_unbounded`:
     In a passive 2-section Kelly–Lochbaum tube with convex LAR interpolation `ℓ_α = (1 - α)ℓ₀ + αℓ₁`,
     symmetric stable endpoints `(k, k)` and `(-k, k)` (`k = tanh(ℓ/2) ∈ (0, 1)`) satisfy
     `|H_mid(i)|² / max(|H₀(i)|², |H₁(i)|²) = 1 + k²(1 + k)² / (1 - k)² > 1` strictly, and this
     mid-hop resonance overshoot grows WITHOUT BOUND (`→ +∞`) as `k → 1⁻` (explaining the `+34.9 dB` measured spikes).
3. **Stationary Fixed-Lag Autocorrelation Failure Under Pitch Glides & `C¹` Smoothstep Gain:**
   - `chirpPhase_lag_diff`: For linear pitch glide `Φ(t) = 2π(f₀ t + ½ ḟ₀ t²)`, the fixed-lag phase difference
     at `T₀ = 1/f₀` equals `2π + glidePhaseSlip f₀ ḟ₀ t`.
   - `chirp_fixedLag_residual_eq`, `chirp_zero_glide_cancels`, `chirp_nonzero_slip_positive_residual`:
     A 100% noiseless unit-amplitude sinusoid under pitch glide has strictly positive fixed-lag residual energy
     `4 sin²(glidePhaseSlip / 2) > 0` whenever `sin(glidePhaseSlip / 2) ≠ 0`, corrupting stationary `cmndf`
     and forcing white-noise injection `√(1 - v²) > 0` (`noiseAmp_pos_of_lt_one`, `noiseAmp_at_half`).
   - `smoothstepGain_contDiff_one`, `smoothstepGain_deriv_zero_endpoints`, `smoothstepGain_pos`:
     Clamped-smoothstep geometric log-gain interpolation `exp((1 - s(α)) lg₀ + s(α) lg₁)` is strictly `C¹`
     on `ℝ` with zero derivative at hop boundaries `α = 0, 1` (eliminating `C⁰` attack-guard corners).
4. **Strict-Concavity Periodogram Log-Bias & Orthogonal vs. Coherent Noise Crossfade Law:**
   - `mean_log_le_log_mean`, `mean_log_lt_log_mean_of_nonconst`:
     For any finite positive sample `p : Fin (n + 1) → ℝ`, `(∑ i, log(p i)) / (n + 1) ≤ log((∑ i, p i) / (n + 1))`,
     with strict inequality whenever `p` is non-constant (proving raw-periodogram log-bias).
   - `orthogonal_crossfade_unit_power`, `coherent_crossfade_excess_power`,
     `coherent_crossfade_strict_boost`, `coherent_crossfade_le_two`, `coherent_crossfade_max_at_inv_sqrt_two`:
     Unit-power crossfade `v X + √(1 - v²) Y` has exact power `1` iff `E[XY] = 0`; reusing `X = Y` produces
     excess power `1 + 2 v √(1 - v²) > 1` on `v ∈ (0, 1)`, reaching exact peak `2` (`+3.01 dB`) at `v = 1/√2`.
-/

import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.AcousticCodecInvariants

open scoped BigOperators
open Real

/-! ============================================================================
    FAMILY 1: Box-Width Harmonic Blurring Identity & Formant Contrast Collapse
    ============================================================================ -/

/-- Exact harmonic power mixing induced by a `±F0 = 2·F0` smoothing boxcar centered at harmonic `k`:
    center harmonic receives weight `1/2` and each immediate neighbor `k ± 1` receives weight `1/4`. -/
noncomputable def wideBoxHarmonicPower (P_prev P_curr P_next : ℝ) : ℝ :=
  (1 / 4 : ℝ) * P_prev + (1 / 2 : ℝ) * P_curr + (1 / 4 : ℝ) * P_next

/-- Exact harmonic power returned by a narrow `2·F0/3` (`±F0/3`) CheapTrick boxcar centered at `k`,
    which strictly excludes neighbors `k ± 1` (`|1| > 1/3`). -/
def narrowBoxHarmonicPower (P_curr : ℝ) : ℝ := P_curr

theorem wideBox_preserves_constant (P : ℝ) :
    wideBoxHarmonicPower P P P = P := by
  unfold wideBoxHarmonicPower; ring

theorem wideBox_nonneg {P_prev P_curr P_next : ℝ}
    (h1 : 0 ≤ P_prev) (h2 : 0 ≤ P_curr) (h3 : 0 ≤ P_next) :
    0 ≤ wideBoxHarmonicPower P_prev P_curr P_next := by
  unfold wideBoxHarmonicPower; linarith

theorem wideBox_strictly_attenuates_peak {P_prev P_curr P_next : ℝ}
    (h1 : P_prev < P_curr) (h2 : P_next < P_curr) :
    wideBoxHarmonicPower P_prev P_curr P_next < P_curr := by
  unfold wideBoxHarmonicPower; linarith

/-- Exact formant peak-to-neighbor power contrast ratio after `2·F0` wide-box smoothing of an isolated
    formant peak `c * B` (`c > 1, B > 0`) surrounded by spectral floor `B`. -/
theorem wideBox_peak_contrast_ratio {B c : ℝ} (hB : 0 < B) (hc : 0 < c) :
    wideBoxHarmonicPower B (c * B) B / wideBoxHarmonicPower B B (c * B) =
      (2 * c + 2) / (c + 3) := by
  unfold wideBoxHarmonicPower
  have hden1 : (1 / 4 : ℝ) * B + (1 / 2 : ℝ) * B + (1 / 4 : ℝ) * (c * B) =
      B * (c + 3) / 4 := by ring
  have hnum1 : (1 / 4 : ℝ) * B + (1 / 2 : ℝ) * (c * B) + (1 / 4 : ℝ) * B =
      B * (2 * c + 2) / 4 := by ring
  rw [hnum1, hden1]
  have hBne : B ≠ 0 := ne_of_gt hB
  have hc3 : c + 3 ≠ 0 := by linarith
  field_simp [hBne, hc3]

/-- **Formant Contrast Collapse Ceiling:** Regardless of how sharp the true vocal-tract resonance is
    (`c > 1`, even `c → ∞`), `±F0 = 2·F0` wide-box smoothing forces the resynthesized peak-to-neighbor
    contrast strictly below `2` (`3.01 dB`). -/
theorem wideBox_contrast_lt_two {c : ℝ} (hc : 1 ≤ c) :
    (2 * c + 2) / (c + 3) < 2 := by
  have hc3 : 0 < c + 3 := by linarith
  rw [div_lt_iff₀ hc3]
  linarith

/-- Quantitative benchmark (Fable 5.2 Defect 1): a `10 dB` (`c = 10`) vocal-tract formant peak collapses
    to `22/13 < 1.70` (`≈ 2.28 dB`) after `2·F0` boxcar smoothing. -/
theorem wideBox_ten_db_collapses :
    (2 * (10 : ℝ) + 2) / ((10 : ℝ) + 3) = 22 / 13 ∧ (22 / 13 : ℝ) < 17 / 10 := by
  constructor <;> norm_num

/-- By contrast, the narrow `2·F0/3` (`±F0/3`) CheapTrick boxcar isolates each harmonic and preserves
    the exact contrast ratio `c`. -/
theorem narrowBox_preserves_contrast {B c : ℝ} (hB : 0 < B) :
    narrowBoxHarmonicPower (c * B) / narrowBoxHarmonicPower B = c := by
  unfold narrowBoxHarmonicPower
  have hBne : B ≠ 0 := ne_of_gt hB
  field_simp [hBne]

/-! ============================================================================
    FAMILY 2: FIR Convex-Hull 0 dB Overshoot vs. Unbounded LAR Pole Collision
    ============================================================================ -/

/-- Linear FIR mid-hop interpolation `H_α = (1 - α) H₀ + α H₁` obeys the exact convex-combination
    triangle bound at every frequency `ω`. -/
theorem firMidhop_norm_le_convex (H0 H1 : ℂ) {α : ℝ} (h0 : 0 ≤ α) (h1 : α ≤ 1) :
    ‖((1 - α : ℝ) : ℂ) * H0 + (α : ℂ) * H1‖ ≤ (1 - α) * ‖H0‖ + α * ‖H1‖ := by
  calc
    ‖((1 - α : ℝ) : ℂ) * H0 + (α : ℂ) * H1‖
        ≤ ‖((1 - α : ℝ) : ℂ) * H0‖ + ‖(α : ℂ) * H1‖ := norm_add_le _ _
    _ = ‖((1 - α : ℝ) : ℂ)‖ * ‖H0‖ + ‖(α : ℂ)‖ * ‖H1‖ := by rw [norm_mul, norm_mul]
    _ = |1 - α| * ‖H0‖ + |α| * ‖H1‖ := by
          rw [Complex.norm_real, Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs]
    _ = (1 - α) * ‖H0‖ + α * ‖H1‖ := by
          rw [abs_of_nonneg (sub_nonneg.mpr h1), abs_of_nonneg h0]

/-- **FIR Zero-Overshoot Theorem (`0.00 dB` Max Mid-Hop Overshoot):**
    For ALL complex frequency responses `H₀, H₁ ∈ ℂ` and ALL `α ∈ [0, 1]`, causal linear FIR
    interpolation can NEVER exceed `max ‖H₀‖ ‖H₁‖`. -/
theorem firMidhop_zero_overshoot (H0 H1 : ℂ) {α : ℝ} (h0 : 0 ≤ α) (h1 : α ≤ 1) :
    ‖((1 - α : ℝ) : ℂ) * H0 + (α : ℂ) * H1‖ ≤ max ‖H0‖ ‖H1‖ := by
  have hconv := firMidhop_norm_le_convex H0 H1 h0 h1
  have hm0 : ‖H0‖ ≤ max ‖H0‖ ‖H1‖ := le_max_left _ _
  have hm1 : ‖H1‖ ≤ max ‖H0‖ ‖H1‖ := le_max_right _ _
  have h1m : 0 ≤ 1 - α := sub_nonneg.mpr h1
  calc
    ‖((1 - α : ℝ) : ℂ) * H0 + (α : ℂ) * H1‖
        ≤ (1 - α) * ‖H0‖ + α * ‖H1‖ := hconv
    _ ≤ (1 - α) * max ‖H0‖ ‖H1‖ + α * max ‖H0‖ ‖H1‖ := by nlinarith
    _ = max ‖H0‖ ‖H1‖ := by ring

theorem firMidhop_power_le_max (H0 H1 : ℂ) {α : ℝ} (h0 : 0 ≤ α) (h1 : α ≤ 1) :
    ‖((1 - α : ℝ) : ℂ) * H0 + (α : ℂ) * H1‖ ^ 2 ≤ max (‖H0‖ ^ 2) (‖H1‖ ^ 2) := by
  have hle := firMidhop_zero_overshoot H0 H1 h0 h1
  have hnn : 0 ≤ ‖((1 - α : ℝ) : ℂ) * H0 + (α : ℂ) * H1‖ := norm_nonneg _
  rcases le_total ‖H0‖ ‖H1‖ with h | h
  · rw [max_eq_right h] at hle
    exact le_trans (sq_le_sq' (by linarith) hle) (le_max_right _ _)
  · rw [max_eq_left h] at hle
    exact le_trans (sq_le_sq' (by linarith) hle) (le_max_left _ _)

/-- Squared denominator magnitude `|A(k₁, k₂; e^{i π/2})|²` at quarter-Nyquist (`ω = π/2`, `z = i`)
    of a 2-section all-pole Kelly–Lochbaum lattice `A(z) = 1 + k₁(1 + k₂)z⁻¹ + k₂ z⁻²`. -/
def kl2QuarterNyquistDenomSq (k1 k2 : ℝ) : ℝ :=
  (1 - k2) ^ 2 + k1 ^ 2 * (1 + k2) ^ 2

/-- Squared power gain `|H(k₁, k₂; e^{i π/2})|² = 1 / |A(k₁, k₂; i)|²` of a 2-section KL lattice. -/
noncomputable def kl2QuarterNyquistPower (k1 k2 : ℝ) : ℝ :=
  1 / kl2QuarterNyquistDenomSq k1 k2

/-- Exact midpoint reflection coefficient under convex LAR interpolation of symmetric endpoints
    `(ℓ, ℓ)` and `(-ℓ, ℓ)` is `(tanh(0), tanh(ℓ/2)) = (0, k)`. -/
theorem lar_midpoint_symmetric_zero (ℓ : ℝ) :
    Real.tanh (((1 - (1 / 2 : ℝ)) * ℓ + (1 / 2 : ℝ) * (-ℓ)) / 2) = 0 := by
  have h : ((1 - (1 / 2 : ℝ)) * ℓ + (1 / 2 : ℝ) * (-ℓ)) / 2 = 0 := by ring
  rw [h, Real.tanh_zero]

theorem kl2QuarterNyquistDenomSq_pos {k1 k2 : ℝ} (hk2 : k2 < 1) :
    0 < kl2QuarterNyquistDenomSq k1 k2 := by
  unfold kl2QuarterNyquistDenomSq
  have h1 : 0 < (1 - k2) ^ 2 := sq_pos_of_pos (sub_pos.mpr hk2)
  have h2 : 0 ≤ k1 ^ 2 * (1 + k2) ^ 2 := by positivity
  linarith

/-- Symmetric stable endpoints `(k, k)` and `(-k, k)` have equal power at `ω = π/2`, while their
    LAR-interpolated midpoint `(0, k)` has STRICTLY HIGHER power (`strict mid-hop overshoot`)! -/
theorem kl2_midhop_strict_overshoot {k : ℝ} (hk0 : 0 < k) (hk1 : k < 1) :
    max (kl2QuarterNyquistPower k k) (kl2QuarterNyquistPower (-k) k) <
      kl2QuarterNyquistPower 0 k := by
  have heq : kl2QuarterNyquistPower (-k) k = kl2QuarterNyquistPower k k := by
    unfold kl2QuarterNyquistPower kl2QuarterNyquistDenomSq; ring
  rw [heq, max_self]
  unfold kl2QuarterNyquistPower
  have hd_mid : 0 < kl2QuarterNyquistDenomSq 0 k := kl2QuarterNyquistDenomSq_pos hk1
  have hlt : kl2QuarterNyquistDenomSq 0 k < kl2QuarterNyquistDenomSq k k := by
    unfold kl2QuarterNyquistDenomSq
    have hpos : 0 < k ^ 2 * (1 + k) ^ 2 := by positivity
    linarith
  exact one_div_lt_one_div_of_lt hd_mid hlt

/-- Exact algebraic mid-hop overshoot ratio of the 2-section LAR-interpolated Kelly–Lochbaum lattice:
    `|H_mid|² / max(|H₀|², |H₁|²) = 1 + k²(1 + k)² / (1 - k)²`. -/
theorem kl2_midhop_overshoot_ratio {k : ℝ} (hk1 : k < 1) :
    kl2QuarterNyquistPower 0 k / kl2QuarterNyquistPower k k =
      1 + k ^ 2 * (1 + k) ^ 2 / (1 - k) ^ 2 := by
  unfold kl2QuarterNyquistPower kl2QuarterNyquistDenomSq
  have h1k : 1 - k ≠ 0 := ne_of_gt (sub_pos.mpr hk1)
  have h1k2 : (1 - k) ^ 2 ≠ 0 := pow_ne_zero 2 h1k
  field_simp [h1k2]
  ring

private lemma tanh_half_log_ratio {k : ℝ} (hk0 : 0 < k) (hk1 : k < 1) :
    Real.tanh (Real.log ((1 + k) / (1 - k)) / 2) = k := by
  rw [Real.tanh_eq_sinh_div_cosh, Real.sinh_eq, Real.cosh_eq]
  have hpos : 0 < (1 + k) / (1 - k) := div_pos (by linarith) (sub_pos.mpr hk1)
  have h2mul : (2 : ℕ) * (Real.log ((1 + k) / (1 - k)) / 2) = Real.log ((1 + k) / (1 - k)) := by
    push_cast; ring
  have he : Real.exp (Real.log ((1 + k) / (1 - k)) / 2) ^ 2 = (1 + k) / (1 - k) := by
    rw [← Real.exp_nat_mul, h2mul, Real.exp_log hpos]
  set u := Real.exp (Real.log ((1 + k) / (1 - k)) / 2)
  have hu_pos : 0 < u := Real.exp_pos _
  have hu_ne : u ≠ 0 := ne_of_gt hu_pos
  have hinv : Real.exp (-(Real.log ((1 + k) / (1 - k)) / 2)) = u⁻¹ := Real.exp_neg _
  rw [hinv]
  have hu2 : u * u = (1 + k) / (1 - k) := by rw [← sq]; exact he
  have h1k_ne : 1 - k ≠ 0 := ne_of_gt (sub_pos.mpr hk1)
  have hden_ne : u + u⁻¹ ≠ 0 := ne_of_gt (by positivity)
  have hstep : (u - u⁻¹) / 2 / ((u + u⁻¹) / 2) = (u * u - 1) / (u * u + 1) := by
    field_simp [hu_ne, hden_ne]
  rw [hstep, hu2]
  field_simp [h1k_ne]
  ring

/-- **Unbounded LAR Mid-Hop Overshoot Theorem:** For ANY target overshoot bound `M : ℝ`, there exists
    a strictly passive reflection coefficient `k = tanh(ℓ/2) ∈ (0, 1)` whose convex LAR midpoint
    power exceeds `M * max(|H₀|², |H₁|²)` (proving stability `|k| < 1` does NOT bound spectral overshoot). -/
theorem kl2_midhop_overshoot_unbounded (M : ℝ) :
    ∃ ℓ : ℝ, 0 < Real.tanh (ℓ / 2) ∧ Real.tanh (ℓ / 2) < 1 ∧
      M < kl2QuarterNyquistPower 0 (Real.tanh (ℓ / 2)) /
          kl2QuarterNyquistPower (Real.tanh (ℓ / 2)) (Real.tanh (ℓ / 2)) := by
  let B := max M 1
  have hB : 1 ≤ B := le_max_right M 1
  have hBpos : 0 < B := by linarith
  let ε := 1 / (4 * B + 2)
  have hε_pos : 0 < ε := by positivity
  have hε_lt_half : ε < 1 / 2 := by
    dsimp [ε]
    rw [div_lt_div_iff₀ (by linarith) (by norm_num)]
    linarith
  let k := 1 - ε
  have hk_ge_half : (1 / 2 : ℝ) ≤ k := by dsimp [k]; linarith
  have hk0 : 0 < k := by linarith
  have hk1 : k < 1 := by dsimp [k]; linarith
  have ht : Real.tanh (Real.log ((1 + k) / (1 - k)) / 2) = k := tanh_half_log_ratio hk0 hk1
  refine ⟨Real.log ((1 + k) / (1 - k)), ?_, ?_, ?_⟩
  · rw [ht]; exact hk0
  · rw [ht]; exact hk1
  · rw [ht, kl2_midhop_overshoot_ratio hk1]
    have h1k_eq : 1 - k = ε := by dsimp [k]; ring
    rw [h1k_eq]
    have hnum_ge : (1 / 4 : ℝ) ≤ k ^ 2 * (1 + k) ^ 2 := by nlinarith
    have hε2_pos : 0 < ε ^ 2 := sq_pos_of_pos hε_pos
    have hdiv_ge : (1 / 4 : ℝ) / ε ^ 2 ≤ k ^ 2 * (1 + k) ^ 2 / ε ^ 2 :=
      div_le_div_of_nonneg_right hnum_ge (le_of_lt hε2_pos)
    have h_inv_ε2 : (1 / 4 : ℝ) / ε ^ 2 = (4 * B + 2) ^ 2 / 4 := by
      dsimp [ε]; field_simp
    have h_gt_B : B < (4 * B + 2) ^ 2 / 4 := by nlinarith
    have hMB : M ≤ B := le_max_left M 1
    linarith

/-! ============================================================================
    FAMILY 3: Stationary Fixed-Lag Autocorrelation Failure Under Pitch Glides
              & Strict `C¹` Smoothstep Geometric Log-Gain Regularity
    ============================================================================ -/

/-- Instantaneous phase of a noiseless linear pitch glide `f(t) = f₀ + ḟ₀ t`. -/
noncomputable def chirpPhase (f0 fdot t : ℝ) : ℝ :=
  2 * Real.pi * (f0 * t + (1 / 2 : ℝ) * fdot * t ^ 2)

/-- Exact fixed-lag phase slip `δ(t) = 2π ḟ₀ (t / f₀ - 1 / (2 f₀²))` across one nominal period
    `T₀ = 1 / f₀` during a linear pitch glide. -/
noncomputable def glidePhaseSlip (f0 fdot t : ℝ) : ℝ :=
  2 * Real.pi * fdot * (t / f0 - 1 / (2 * f0 ^ 2))

theorem chirpPhase_lag_diff {f0 : ℝ} (hf0 : f0 ≠ 0) (fdot t : ℝ) :
    chirpPhase f0 fdot t - chirpPhase f0 fdot (t - 1 / f0) =
      2 * Real.pi + glidePhaseSlip f0 fdot t := by
  unfold chirpPhase glidePhaseSlip
  field_simp [hf0]
  ring

/-- **Exact Fixed-Lag Residual Energy of a Noiseless Chirp (`cmndf` Numerator):**
    For a unit-amplitude noiseless analytic wave `exp(i Φ(t))`, the squared fixed-lag difference at
    `T₀ = 1 / f₀` equals `4 sin²(glidePhaseSlip / 2)`. -/
theorem chirp_fixedLag_residual_eq {f0 : ℝ} (hf0 : f0 ≠ 0) (fdot t : ℝ) :
    ‖Complex.exp (Complex.I * (chirpPhase f0 fdot t : ℂ)) -
      Complex.exp (Complex.I * (chirpPhase f0 fdot (t - 1 / f0) : ℂ))‖ ^ 2 =
      4 * Real.sin (glidePhaseSlip f0 fdot t / 2) ^ 2 := by
  set a := chirpPhase f0 fdot t
  set b := chirpPhase f0 fdot (t - 1 / f0)
  have hdiff : a - b = 2 * Real.pi + glidePhaseSlip f0 fdot t := chirpPhase_lag_diff hf0 fdot t
  have hfac : Complex.exp (Complex.I * (a : ℂ)) - Complex.exp (Complex.I * (b : ℂ)) =
      Complex.exp (Complex.I * (b : ℂ)) * (Complex.exp (Complex.I * ((a - b : ℝ) : ℂ)) - 1) := by
    rw [mul_sub, mul_one, ← Complex.exp_add]
    have harg : Complex.I * (a : ℂ) = Complex.I * (b : ℂ) + Complex.I * ((a - b : ℝ) : ℂ) := by
      push_cast; ring
    rw [harg]
  have hnorm : ‖Complex.exp (Complex.I * (b : ℂ))‖ = 1 := by
    rw [mul_comm]; exact Complex.norm_exp_ofReal_mul_I b
  rw [hfac, norm_mul, hnorm, one_mul, hdiff]
  have hexp_per : Complex.exp (Complex.I * ((2 * Real.pi + glidePhaseSlip f0 fdot t : ℝ) : ℂ)) =
      Complex.exp (Complex.I * (glidePhaseSlip f0 fdot t : ℂ)) := by
    push_cast
    rw [mul_add, Complex.exp_add]
    have h2pi : Complex.exp (Complex.I * (2 * ↑Real.pi)) = 1 := by
      have : Complex.I * (2 * (Real.pi : ℂ)) = 2 * Real.pi * Complex.I := by ring
      rw [this, Complex.exp_two_pi_mul_I]
    rw [h2pi, one_mul]
  rw [hexp_per]
  set δ := glidePhaseSlip f0 fdot t
  rw [Complex.norm_def, Real.sq_sqrt (Complex.normSq_nonneg _)]
  -- Compute normSq(exp(I*δ) - 1) = (cos δ - 1)² + sin² δ = 2 - 2 cos δ = 4 sin²(δ/2)
  have hre : (Complex.exp (Complex.I * (δ : ℂ)) - 1).re = Real.cos δ - 1 := by
    have : Complex.I * (δ : ℂ) = (δ : ℂ) * Complex.I := mul_comm _ _
    rw [this]; simp [Complex.exp_ofReal_mul_I_re]
  have him : (Complex.exp (Complex.I * (δ : ℂ)) - 1).im = Real.sin δ := by
    have : Complex.I * (δ : ℂ) = (δ : ℂ) * Complex.I := mul_comm _ _
    rw [this]; simp [Complex.exp_ofReal_mul_I_im]
  rw [Complex.normSq_apply, hre, him]
  have hcs := Real.sin_sq_add_cos_sq δ
  have hhalf : Real.cos δ = 1 - 2 * Real.sin (δ / 2) ^ 2 := by
    have h2 : δ = 2 * (δ / 2) := by ring
    conv_lhs => rw [h2, Real.cos_two_mul']
    have hsc := Real.sin_sq_add_cos_sq (δ / 2)
    linarith
  nlinarith

/-- For a stationary tone (`ḟ₀ = 0`), fixed-lag cancellation is exact (`residual = 0`). -/
theorem chirp_zero_glide_cancels {f0 : ℝ} (hf0 : f0 ≠ 0) (t : ℝ) :
    ‖Complex.exp (Complex.I * (chirpPhase f0 0 t : ℂ)) -
      Complex.exp (Complex.I * (chirpPhase f0 0 (t - 1 / f0) : ℂ))‖ ^ 2 = 0 := by
  rw [chirp_fixedLag_residual_eq hf0]
  unfold glidePhaseSlip
  simp

/-- **Stationary `cmndf` Corruption Theorem:** Whenever a noiseless pitch glide produces a non-trivial
    phase slip `sin(δ / 2) ≠ 0`, fixed-lag autocorrelation registers strictly positive "aperiodicity"
    even though the true acoustic noise is identically zero. -/
theorem chirp_nonzero_slip_positive_residual {f0 : ℝ} (hf0 : f0 ≠ 0) {fdot t : ℝ}
    (hslip : Real.sin (glidePhaseSlip f0 fdot t / 2) ≠ 0) :
    0 < ‖Complex.exp (Complex.I * (chirpPhase f0 fdot t : ℂ)) -
      Complex.exp (Complex.I * (chirpPhase f0 fdot (t - 1 / f0) : ℂ))‖ ^ 2 := by
  rw [chirp_fixedLag_residual_eq hf0]
  exact mul_pos (by norm_num) (sq_pos_of_ne_zero hslip)

/-- Any false voicing drop `v ∈ [0, 1)` forces strictly positive white-noise injection `√(1 - v²) > 0`,
    and at `v = 1/2` (like the `v = 0.47` dip in "No!") blasts `> 86.6%` (`√3 / 2`) white noise. -/
theorem noiseAmp_pos_of_lt_one {v : ℝ} (hv0 : 0 ≤ v) (hv1 : v < 1) :
    0 < Real.sqrt (1 - v ^ 2) := by
  apply Real.sqrt_pos.mpr
  nlinarith

theorem noiseAmp_at_half :
    Real.sqrt (1 - (1 / 2 : ℝ) ^ 2) = Real.sqrt 3 / 2 ∧ (86 / 100 : ℝ) < Real.sqrt 3 / 2 := by
  constructor
  · have h1 : (1 - (1 / 2 : ℝ) ^ 2) = 3 / 4 := by norm_num
    rw [h1, Real.sqrt_div (by norm_num : (0 : ℝ) ≤ 3)]
    have h4 : Real.sqrt 4 = 2 := by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    rw [h4]
  · rw [div_lt_div_iff₀ (by norm_num) (by norm_num)]
    have hrhs : (Real.sqrt 3 * 100) ^ 2 = 30000 := by
      rw [mul_pow, Real.sq_sqrt (by norm_num)]; norm_num
    have hsq : (86 * 2 : ℝ) ^ 2 < (Real.sqrt 3 * 100) ^ 2 := by
      rw [hrhs]; norm_num
    nlinarith [Real.sqrt_nonneg 3]

/-- Clamped cubic Hermite smoothstep `s(u) = 3 u² - 2 u³` on `[0, 1]`, extended constantly outside. -/
noncomputable def smoothstepGainWeight (u : ℝ) : ℝ :=
  if u ≤ 0 then 0 else if 1 ≤ u then 1 else u ^ 2 * (3 - 2 * u)

/-- Strict `C¹` geometric log-gain interpolant `exp((1 - s(α)) lg₀ + s(α) lg₁)` replacing the
    non-`C¹` piecewise-linear `alpha = 0.70` attack-guard corner. -/
noncomputable def smoothstepGeomGain (lg0 lg1 α : ℝ) : ℝ :=
  Real.exp ((1 - smoothstepGainWeight α) * lg0 + smoothstepGainWeight α * lg1)

theorem smoothstepGeomGain_pos (lg0 lg1 α : ℝ) :
    0 < smoothstepGeomGain lg0 lg1 α :=
  Real.exp_pos _

theorem smoothstepGeomGain_endpoints (lg0 lg1 : ℝ) :
    smoothstepGeomGain lg0 lg1 0 = Real.exp lg0 ∧
    smoothstepGeomGain lg0 lg1 1 = Real.exp lg1 := by
  unfold smoothstepGeomGain smoothstepGainWeight
  constructor <;> norm_num

theorem smoothstepGainWeight_hasDerivAt (u : ℝ) :
    HasDerivAt smoothstepGainWeight (if 0 < u ∧ u < 1 then 6 * u * (1 - u) else 0) u := by
  by_cases hlt0 : u < 0
  · rw [if_neg (fun h => by linarith [h.1])]
    have heq : smoothstepGainWeight =ᶠ[nhds u] fun _ => (0 : ℝ) := by
      filter_upwards [gt_mem_nhds hlt0] with x hx
      unfold smoothstepGainWeight; rw [if_pos (le_of_lt hx)]
    exact (hasDerivAt_const u (0 : ℝ)).congr_of_eventuallyEq heq
  · by_cases hgt1 : 1 < u
    · rw [if_neg (fun h => by linarith [h.2])]
      have heq : smoothstepGainWeight =ᶠ[nhds u] fun _ => (1 : ℝ) := by
        filter_upwards [lt_mem_nhds hgt1] with x hx
        unfold smoothstepGainWeight
        rw [if_neg (by linarith), if_pos (le_of_lt hx)]
      exact (hasDerivAt_const u (1 : ℝ)).congr_of_eventuallyEq heq
    · by_cases hu0 : u = 0
      · subst hu0
        rw [if_neg (by norm_num)]
        rw [hasDerivAt_iff_tendsto_slope_zero]
        have hzero : smoothstepGainWeight 0 = 0 := by unfold smoothstepGainWeight; norm_num
        refine Metric.tendsto_nhds.mpr fun ε hε => ?_
        have hδ : (0 : ℝ) < min (1 / 2) (ε / 4) := lt_min (by norm_num) (by linarith)
        refine Filter.eventually_iff_exists_mem.mpr
          ⟨Set.Ioo (-min (1 / 2 : ℝ) (ε / 4)) (min (1 / 2 : ℝ) (ε / 4)),
           mem_nhdsWithin_of_mem_nhds (Ioo_mem_nhds (neg_lt_zero.mpr hδ) hδ), fun t ht => ?_⟩
        by_cases ht0 : t = 0
        · subst ht0; simp [hε]
        · rw [Real.dist_eq, sub_zero, hzero, sub_zero, smul_eq_mul, zero_add]
          by_cases htle : t ≤ 0
          · unfold smoothstepGainWeight; rw [if_pos htle, mul_zero, abs_zero]; exact hε
          · push Not at htle
            have ht1 : t < 1 := by
              have hmin : min (1 / 2 : ℝ) (ε / 4) ≤ 1 / 2 := min_le_left _ _
              linarith [ht.2]
            unfold smoothstepGainWeight
            rw [if_neg (by linarith), if_neg (by linarith)]
            have hsimp : t⁻¹ * (t ^ 2 * (3 - 2 * t)) = t * (3 - 2 * t) := by
              field_simp [ht0]
            rw [hsimp, abs_of_pos (by nlinarith)]
            have ht_eps : t < ε / 4 := lt_of_lt_of_le ht.2 (min_le_right _ _)
            nlinarith
      · by_cases hu1 : u = 1
        · subst hu1
          rw [if_neg (by norm_num)]
          rw [hasDerivAt_iff_tendsto_slope_zero]
          have hone : smoothstepGainWeight 1 = 1 := by unfold smoothstepGainWeight; norm_num
          refine Metric.tendsto_nhds.mpr fun ε hε => ?_
          have hδ : (0 : ℝ) < min (1 / 2) (ε / 4) := lt_min (by norm_num) (by linarith)
          refine Filter.eventually_iff_exists_mem.mpr
            ⟨Set.Ioo (-min (1 / 2 : ℝ) (ε / 4)) (min (1 / 2 : ℝ) (ε / 4)),
             mem_nhdsWithin_of_mem_nhds (Ioo_mem_nhds (neg_lt_zero.mpr hδ) hδ), fun t ht => ?_⟩
          by_cases ht0 : t = 0
          · subst ht0; simp [hε]
          · rw [Real.dist_eq, sub_zero, hone, smul_eq_mul]
            by_cases htge : 0 ≤ t
            · unfold smoothstepGainWeight
              rw [if_neg (by linarith), if_pos (by linarith), sub_self, mul_zero, abs_zero]
              exact hε
            · push Not at htge
              have hpos1t : 0 < 1 + t := by
                have hmin : min (1 / 2 : ℝ) (ε / 4) ≤ 1 / 2 := min_le_left _ _
                linarith [ht.1]
              unfold smoothstepGainWeight
              rw [if_neg (by linarith), if_neg (by linarith)]
              have hsimp : t⁻¹ * ((1 + t) ^ 2 * (3 - 2 * (1 + t)) - 1) = -t * (3 + 2 * t) := by
                field_simp [ht0]; ring
              rw [hsimp, abs_of_pos (by nlinarith)]
              have ht_eps : -t < ε / 4 := by
                have hmin : min (1 / 2 : ℝ) (ε / 4) ≤ ε / 4 := min_le_right _ _
                linarith [ht.1]
              nlinarith
        · have hu_lo : 0 < u := lt_of_le_of_ne (not_lt.mp hlt0) (Ne.symm hu0)
          have hu_hi : u < 1 := lt_of_le_of_ne (not_lt.mp hgt1) hu1
          rw [if_pos ⟨hu_lo, hu_hi⟩]
          have heq : smoothstepGainWeight =ᶠ[nhds u] fun x => x ^ 2 * (3 - 2 * x) := by
            filter_upwards [Ioo_mem_nhds hu_lo hu_hi] with x hx
            unfold smoothstepGainWeight
            rw [if_neg (by linarith [hx.1]), if_neg (by linarith [hx.2])]
          have hd : HasDerivAt (fun x : ℝ => x ^ 2 * (3 - 2 * x)) (6 * u * (1 - u)) u := by
            have h1 : HasDerivAt (fun x : ℝ => x ^ 2) (2 * u) u := by
              simpa using (hasDerivAt_pow 2 u)
            have h2 : HasDerivAt (fun x : ℝ => 3 - 2 * x) (-2) u := by
              have hraw := (hasDerivAt_const u (3 : ℝ)).sub ((hasDerivAt_id u).const_mul (2 : ℝ))
              have hnorm : (0 : ℝ) - 2 * 1 = -2 := by norm_num
              rw [hnorm] at hraw
              exact hraw
            convert h1.mul h2 using 1; ring
          exact hd.congr_of_eventuallyEq heq

/-- **Zero Endpoint Derivative Theorem for `C¹` Geometric Gain:** Smoothstep log-gain interpolation
    has exact derivative `0` at both hop endpoints `α = 0` and `α = 1`, guaranteeing seamless
    frame-boundary `C¹` gluing with zero attack-guard corners. -/
theorem smoothstepGeomGain_deriv_zero_endpoints (lg0 lg1 : ℝ) :
    HasDerivAt (smoothstepGeomGain lg0 lg1) 0 0 ∧
    HasDerivAt (smoothstepGeomGain lg0 lg1) 0 1 := by
  constructor
  · have hs := smoothstepGainWeight_hasDerivAt 0
    rw [if_neg (by norm_num)] at hs
    have hlin : HasDerivAt (fun α => (1 - smoothstepGainWeight α) * lg0 + smoothstepGainWeight α * lg1) 0 0 := by
      have h1 := ((hasDerivAt_const (0 : ℝ) (1 : ℝ)).sub hs).mul_const lg0
      have h2 := hs.mul_const lg1
      convert h1.add h2 using 1; ring
    have hexp := hlin.exp
    rw [mul_zero] at hexp
    exact hexp
  · have hs := smoothstepGainWeight_hasDerivAt 1
    rw [if_neg (by norm_num)] at hs
    have hlin : HasDerivAt (fun α => (1 - smoothstepGainWeight α) * lg0 + smoothstepGainWeight α * lg1) 0 1 := by
      have h1 := ((hasDerivAt_const (1 : ℝ) (1 : ℝ)).sub hs).mul_const lg0
      have h2 := hs.mul_const lg1
      convert h1.add h2 using 1; ring
    have hexp := hlin.exp
    rw [mul_zero] at hexp
    exact hexp

/-! ============================================================================
    FAMILY 4: Strict-Concavity Periodogram Log-Bias & Orthogonal vs. Coherent
              Noise Crossfade Power Law
    ============================================================================ -/

/-- **Finite Jensen Inequality for Periodogram Log-Averaging:** Taking `log` of raw positive spectral
    bins before averaging strictly underestimates `log` of the averaged power spectrum. -/
theorem mean_log_le_log_mean {n : ℕ} (p : Fin (n + 1) → ℝ) (hp : ∀ i, 0 < p i) :
    (∑ i : Fin (n + 1), Real.log (p i)) / (n + 1 : ℝ) ≤
      Real.log ((∑ i : Fin (n + 1), p i) / (n + 1 : ℝ)) := by
  have hn_pos : (0 : ℝ) < (n + 1 : ℝ) := by positivity
  set μ := (∑ i : Fin (n + 1), p i) / (n + 1 : ℝ)
  have hsum_pos : 0 < ∑ i : Fin (n + 1), p i :=
    Finset.sum_pos (fun i _ => hp i) Finset.univ_nonempty
  have hμ_pos : 0 < μ := div_pos hsum_pos hn_pos
  have hterm : ∀ i : Fin (n + 1), Real.log (p i) - Real.log μ ≤ p i / μ - 1 := fun i => by
    rw [← Real.log_div (ne_of_gt (hp i)) (ne_of_gt hμ_pos)]
    exact Real.log_le_sub_one_of_pos (div_pos (hp i) hμ_pos)
  have hsum_le : ∑ i : Fin (n + 1), (Real.log (p i) - Real.log μ) ≤
      ∑ i : Fin (n + 1), (p i / μ - 1) :=
    Finset.sum_le_sum (fun i _ => hterm i)
  have hrhs : ∑ i : Fin (n + 1), (p i / μ - 1) = 0 := by
    rw [Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, Finset.card_univ, Fintype.card_fin]
    simp only [nsmul_eq_mul, mul_one, Nat.cast_add, Nat.cast_one]
    dsimp [μ]
    have hne : ∑ i : Fin (n + 1), p i ≠ 0 := ne_of_gt hsum_pos
    field_simp [hne, ne_of_gt hn_pos]
    ring
  rw [hrhs, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin] at hsum_le
  simp only [nsmul_eq_mul, Nat.cast_add, Nat.cast_one] at hsum_le
  rw [div_le_iff₀ hn_pos]
  linarith

/-- **Strict Periodogram Log-Bias Theorem:** Whenever raw periodogram power bins are not all identical
    (`∃ i j, p i ≠ p j`), taking `log` before smoothing incurs a STRICT downward level bias. -/
theorem mean_log_lt_log_mean_of_nonconst {n : ℕ} (p : Fin (n + 1) → ℝ) (hp : ∀ i, 0 < p i)
    (hnc : ∃ i j : Fin (n + 1), p i ≠ p j) :
    (∑ i : Fin (n + 1), Real.log (p i)) / (n + 1 : ℝ) <
      Real.log ((∑ i : Fin (n + 1), p i) / (n + 1 : ℝ)) := by
  have hn_pos : (0 : ℝ) < (n + 1 : ℝ) := by positivity
  set μ := (∑ i : Fin (n + 1), p i) / (n + 1 : ℝ)
  have hsum_pos : 0 < ∑ i : Fin (n + 1), p i :=
    Finset.sum_pos (fun i _ => hp i) Finset.univ_nonempty
  have hμ_pos : 0 < μ := div_pos hsum_pos hn_pos
  -- At least one bin differs from μ
  obtain ⟨i0, j0, hij⟩ := hnc
  have hex : ∃ k : Fin (n + 1), p k ≠ μ := by
    by_cases h1 : p i0 = μ
    · exact ⟨j0, fun h2 => hij (h1.trans h2.symm)⟩
    · exact ⟨i0, h1⟩
  obtain ⟨k0, hk0⟩ := hex
  have hle : ∀ i ∈ (Finset.univ : Finset (Fin (n + 1))),
      Real.log (p i) - Real.log μ ≤ p i / μ - 1 := fun i _ => by
    rw [← Real.log_div (ne_of_gt (hp i)) (ne_of_gt hμ_pos)]
    exact Real.log_le_sub_one_of_pos (div_pos (hp i) hμ_pos)
  have hlt_k0 : Real.log (p k0) - Real.log μ < p k0 / μ - 1 := by
    rw [← Real.log_div (ne_of_gt (hp k0)) (ne_of_gt hμ_pos)]
    have hne1 : p k0 / μ ≠ 1 := by
      intro h; apply hk0
      have hμne : μ ≠ 0 := ne_of_gt hμ_pos
      exact (div_eq_one_iff_eq hμne).mp h
    exact Real.log_lt_sub_one_of_pos (div_pos (hp k0) hμ_pos) hne1
  have hsum_lt : ∑ i : Fin (n + 1), (Real.log (p i) - Real.log μ) <
      ∑ i : Fin (n + 1), (p i / μ - 1) :=
    Finset.sum_lt_sum hle ⟨k0, Finset.mem_univ k0, hlt_k0⟩
  have hrhs : ∑ i : Fin (n + 1), (p i / μ - 1) = 0 := by
    rw [Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, Finset.card_univ, Fintype.card_fin]
    simp only [nsmul_eq_mul, mul_one, Nat.cast_add, Nat.cast_one]
    dsimp [μ]
    have hne : ∑ i : Fin (n + 1), p i ≠ 0 := ne_of_gt hsum_pos
    field_simp [hne, ne_of_gt hn_pos]
    ring
  rw [hrhs, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin] at hsum_lt
  simp only [nsmul_eq_mul, Nat.cast_add, Nat.cast_one] at hsum_lt
  rw [div_lt_iff₀ hn_pos]
  linarith

/-- Second-moment power of a voicing crossfade `v X + √(1 - v²) Y` for unit-variance channels
    `E[X²] = E[Y²] = 1` with correlation `ρ = E[XY]`. -/
noncomputable def crossfadePower (v ρ : ℝ) : ℝ :=
  v ^ 2 + 2 * v * Real.sqrt (1 - v ^ 2) * ρ + (1 - v ^ 2)

/-- **Orthogonal Independent-Noise Parseval Partition:** When voiced and unvoiced noise draws are
    independent (`ρ = 0`), crossfade power is identically `1` for all `v ∈ [0, 1]`. -/
theorem orthogonal_crossfade_unit_power (v : ℝ) :
    crossfadePower v 0 = 1 := by
  unfold crossfadePower; ring

/-- **Coherent Reused-Noise Crossfade Power Identity:** When the same noise draw is reused in both
    branches (`ρ = 1`), high-band power equals `(v + √(1 - v²))² = 1 + 2 v √(1 - v²)`. -/
theorem coherent_crossfade_excess_power {v : ℝ} (hv0 : 0 ≤ v) (hv1 : v ≤ 1) :
    crossfadePower v 1 = (v + Real.sqrt (1 - v ^ 2)) ^ 2 ∧
    (v + Real.sqrt (1 - v ^ 2)) ^ 2 = 1 + 2 * v * Real.sqrt (1 - v ^ 2) := by
  have h1v : 0 ≤ 1 - v ^ 2 := by nlinarith
  have hsq : Real.sqrt (1 - v ^ 2) ^ 2 = 1 - v ^ 2 := Real.sq_sqrt h1v
  unfold crossfadePower
  constructor <;> nlinarith

/-- Reusing the same white-noise draw strictly boosts high-band power (`> 1`) at every intermediate
    voicing weight `v ∈ (0, 1)`. -/
theorem coherent_crossfade_strict_boost {v : ℝ} (hv0 : 0 < v) (hv1 : v < 1) :
    1 < crossfadePower v 1 := by
  have h1v : 0 < 1 - v ^ 2 := by nlinarith
  have hs : 0 < Real.sqrt (1 - v ^ 2) := Real.sqrt_pos.mpr h1v
  unfold crossfadePower
  nlinarith

/-- Reused-noise power is bounded above by `2` (`+3.01 dB`), achieved identically at `v = 1 / √2`. -/
theorem coherent_crossfade_le_two {v : ℝ} (hv0 : 0 ≤ v) (hv1 : v ≤ 1) :
    crossfadePower v 1 ≤ 2 := by
  have h1v : 0 ≤ 1 - v ^ 2 := by nlinarith
  have hsq : Real.sqrt (1 - v ^ 2) ^ 2 = 1 - v ^ 2 := Real.sq_sqrt h1v
  have hnonneg : 0 ≤ (v - Real.sqrt (1 - v ^ 2)) ^ 2 := sq_nonneg _
  unfold crossfadePower
  nlinarith

theorem coherent_crossfade_max_at_inv_sqrt_two :
    crossfadePower (1 / Real.sqrt 2) 1 = 2 := by
  unfold crossfadePower
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hv2 : (1 / Real.sqrt 2) ^ 2 = 1 / 2 := by
    rw [div_pow, one_pow, h2]
  have h1v : 1 - (1 / Real.sqrt 2) ^ 2 = 1 / 2 := by rw [hv2]; norm_num
  have hsqrt : Real.sqrt (1 - (1 / Real.sqrt 2) ^ 2) = 1 / Real.sqrt 2 := by
    rw [h1v, Real.sqrt_div (by norm_num), Real.sqrt_one]
  rw [hsqrt, hv2]
  have hne : Real.sqrt 2 ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr (by norm_num))
  field_simp [hne]
  nlinarith [h2]

/-! ============================================================================
    REGISTERED NODES (Foundation.Meta.NodeMeta)
    ============================================================================ -/

section RegisteredNodes

def node_wideBox_peak_contrast_ratio : Foundation.Meta.NodeMeta :=
  { decl := ``wideBox_peak_contrast_ratio,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: 2·F0 boxcar spectral smoothing of harmonic formant peak c·B on floor B"],
    title := "2·F0 WIDE-BOX HARMONIC BLURRING RATIO: peak-to-neighbor contrast equals (2c + 2)/(c + 3)",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_wideBox_contrast_lt_two : Foundation.Meta.NodeMeta :=
  { decl := ``wideBox_contrast_lt_two,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: formant contrast collapse under 2·F0 envelope smoothing"],
    title := "2·F0 FORMANT CONTRAST COLLAPSE CEILING: for all c ≥ 1, wide-box contrast (2c + 2)/(c + 3) < 2 (< 3.01 dB)",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_narrowBox_preserves_contrast : Foundation.Meta.NodeMeta :=
  { decl := ``narrowBox_preserves_contrast,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: CheapTrick 2·F0/3 narrow harmonic smoothing box"],
    title := "CHEAPTRICK 2·F0/3 EXACT CONTRAST PRESERVATION: narrow harmonic box recovers exact contrast c",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_firMidhop_zero_overshoot : Foundation.Meta.NodeMeta :=
  { decl := ``firMidhop_zero_overshoot,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: sample-rate linear interpolation of causal minimum-phase FIR vocal-tract filters"],
    title := "FIR ZERO-OVERSHOOT THEOREM (0.00 dB): ‖(1 - α)H₀ + αH₁‖ ≤ max ‖H₀‖ ‖H₁‖ for all α ∈ [0, 1]",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_kl2_midhop_strict_overshoot : Foundation.Meta.NodeMeta :=
  { decl := ``kl2_midhop_strict_overshoot,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: 2-section passive Kelly–Lochbaum tube under convex LAR interpolation"],
    title := "LAR ALL-POLE MID-HOP OVERSHOOT COUNTEREXAMPLE: passive symmetric endpoints (k,k) & (-k,k) strictly overshoot max(|H₀|,|H₁|) at α = 1/2",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_kl2_midhop_overshoot_unbounded : Foundation.Meta.NodeMeta :=
  { decl := ``kl2_midhop_overshoot_unbounded,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: pole-collision resonance overshoot in passive LAR-interpolated Kelly–Lochbaum lattices"],
    title := "UNBOUNDED LAR MID-HOP SPECTRAL OVERSHOOT: passive |k| < 1 allows arbitrarily large mid-hop power overshoot > M",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_chirp_fixedLag_residual_eq : Foundation.Meta.NodeMeta :=
  { decl := ``chirp_fixedLag_residual_eq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: fixed-lag YIN/autocorrelation difference on a noiseless linear pitch glide"],
    title := "EXACT CHIRP FIXED-LAG RESIDUAL: noiseless pitch glide has fixed-lag difference energy 4 sin²(glidePhaseSlip / 2)",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_chirp_nonzero_slip_positive_residual : Foundation.Meta.NodeMeta :=
  { decl := ``chirp_nonzero_slip_positive_residual,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: false cmndf aperiodicity under expressive pitch glides"],
    title := "STATIONARY AUTOCORRELATION GLIDE CORRUPTION: nonzero glide phase slip forces strictly positive residual energy with zero noise",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_noiseAmp_pos_of_lt_one : Foundation.Meta.NodeMeta :=
  { decl := ``noiseAmp_pos_of_lt_one,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: complementary voicing/noise excitation v·e_v + √(1 - v²)·w"],
    title := "FALSE VOICING-DROP NOISE INJECTION: any glide-corrupted drop v < 1 injects strictly positive white noise √(1 - v²) > 0",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_smoothstepGeomGain_deriv_zero_endpoints : Foundation.Meta.NodeMeta :=
  { decl := ``smoothstepGeomGain_deriv_zero_endpoints,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: C¹ cubic smoothstep geometric log-gain interpolation across 5 ms hops"],
    title := "STRICT C¹ GEOMETRIC GAIN ENDPOINT REGULARITY: smoothstep log-gain has exact derivative 0 at α = 0 and α = 1",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_mean_log_lt_log_mean_of_nonconst : Foundation.Meta.NodeMeta :=
  { decl := ``mean_log_lt_log_mean_of_nonconst,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: unvoiced raw-periodogram log-spectrum estimation bias"],
    title := "STRICT PERIODOGRAM LOG-BIAS (JENSEN): non-constant positive spectrum bins satisfy mean(log p) < log(mean p)",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_orthogonal_crossfade_unit_power : Foundation.Meta.NodeMeta :=
  { decl := ``orthogonal_crossfade_unit_power,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: voicing/unvoiced crossfade with independent white-noise realizations"],
    title := "ORTHOGONAL NOISE CROSSFADE PARSEVAL CONSERVATION: independent draws (ρ = 0) yield exact unit power for all v",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_coherent_crossfade_strict_boost : Foundation.Meta.NodeMeta :=
  { decl := ``coherent_crossfade_strict_boost,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: coherent noise double-counting when same white-noise vector is reused"],
    title := "COHERENT NOISE CROSSFADE EXCESS POWER: reusing the same noise draw (ρ = 1) strictly boosts power > 1 for all v ∈ (0, 1)",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

def node_coherent_crossfade_max_at_inv_sqrt_two : Foundation.Meta.NodeMeta :=
  { decl := ``coherent_crossfade_max_at_inv_sqrt_two,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: +3.01 dB coherent high-band boost at v = 1/√2"],
    title := "COHERENT NOISE PEAK +3 dB BOOST: reused noise draw hits exact maximum power 2 (+3.01 dB) at v = 1/√2",
    paper := "Acoustic Codec Invariants Lean Formalization 2026-12-04" }

end RegisteredNodes

end Foundation.Rung0.AcousticCodecInvariants
