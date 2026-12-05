/-
Rung 0 (substrate) — First-Principles Low-Spectrum Speech Physics:
1. Exact Raised-Cosine Window Integer-Period Invariance (`N > 2K`), Continuous Multi-Harmonic
   Total Windowed Energy Phase-Invariance & Ripple Failure Witnesses (`N ≤ 2K` and Non-Integer `W`)
2. Pitch-Glide Rigid-Shift Dephasing (`1 / F₀²` Fixed-Relative & `1 / F₀³` Fixed-Absolute Laws),
   Uniform-Window (`α L = π`) vs. Hann²-Weighted (`1/3` at `α L = π`, `1` at `α L = 3π`) Chirp
   Mismatch, and Bijective Glottal-Phase Coordinate (`φ(t)`) Pullback Periodicity
3. Complex Harmonic Relative Phase Shift (RPS) Time-Shift Invariance & Constant-Phase All-Pass
   Rotation, Blaschke All-Pass Unit Modulus & Bilinear Frequency Warp (`dw̃/dω`, Strict
   Monotonicity), Factor-2 Causal Cepstral Fold Magnitude Preservation & Inversion, and
   Multi-Harmonic RMS / Quadrature Peak Reduction
4. Exact Causal All-Pole Formant Impulse-Response Truncation Energy Ratio, Duration Threshold &
   Resonance Peak Transfer-Function Error
5. Smooth `C¹` Clamped-Smoothstep Scalar Gate vs. Hard-Threshold Discontinuity, Seam-Jump
   First-Difference Energy Lower Bound & Spine-Rooted Cross-Frame `1:1` RPS Coherence Locking

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`):
1. **Raised-Cosine Window Integer-Period Invariance & Ripple Obstructions:**
   - `root_of_unity_exp_sum_eq_zero`, `root_of_unity_cos_sum_eq_zero`,
     `root_of_unity_sin_sum_eq_zero`:
     For any `N > 0`, integer `m` not divisible by `N`, and any shift `θ ∈ ℝ`,
     `∑_{r=0}^{N-1} cos(2π m (r + θ) / N) = 0` and `∑_{r=0}^{N-1} sin(2π m (r + θ) / N) = 0`.
   - `raisedCosine_sq_lattice_sum_invariant`, `hann_three_period_lattice_invariant`,
     `blackman_five_period_lattice_invariant`:
     For any `(K + 1)`-term raised-cosine window `w_K(a, W, t) = ∑_{j=0}^K a_j cos(2π j t / W)`,
     any integer `N > 2K`, `T₀ > 0`, and any pulse-phase offset `t₀ ∈ ℝ`,
     `∑_{r=0}^{N-1} w_K(a, N T₀, t₀ + r T₀)² = N (a₀² + (1/2) ∑_{j=1}^K a_j²)`,
     strictly independent of `t₀` (specializing to `9/8` for 3-period Hann and `1523/1000` for
     5-period Blackman).
   - `integral_cos_symm_eq`, `raisedCosine_continuous_harmonic_orthogonality`,
     `raisedCosine_sq_integral_eq`, & `multiHarmonic_windowed_energy_phase_invariant`:
     For `N > 2K`, `T₀ > 0`, nonzero integer `k`, and `0 ≤ m ≤ 2K`, the symmetric window integral
     of `cos(2π m t / (N T₀)) * cos(2π k t / T₀)` (and `cos * sin`) vanishes identically; hence for
     any finite distinct-positive-harmonic periodic signal `x(t)`, the continuous *total* windowed
     energy `∫_{-N T₀/2}^{N T₀/2} w_K(a, N T₀, t)² x(t)² dt` equals `((1/2) ∫ w_K²) ∑ c_h²`,
     strictly independent of `t₀` and all phases `φ_h`.
   - `hann_period2_ripple_witness`, `blackman_period4_ripple_witness`, &
     `hann_noninteger_period_ripple_witness`:
     Explicit failure witnesses proving necessity of both `N > 2K` (Hann at `N = 2` has
     `E(0) - E(T₀/2) = 1/2 ≠ 0`; Blackman at `N = 4` has `E(0) - E(T₀/2) = 16/625 ≠ 0`) and
     integer period length (Hann at `W = (7/2) T₀` has `∫_{-W/2}^{W/2} hannWin² cos(2πt/T₀) dt =
     -8 T₀ / (495 π) ≠ 0`).
2. **Pitch-Glide Rigid-Shift Dephasing (`1 / F₀²` & `1 / F₀³` Laws), Uniform vs. Hann² Chirp
   Mismatch, and Bijective Glottal-Phase Coordinate Periodicity:**
   - `linearChirp_phase_diff_eq`, `linearChirp_harmonic_peak_dephasing`,
     `rigidShift_dephasing_octave_fourfold`, & `rigidShift_dephasing_abs_slope_eightfold`:
     For linear chirp phase `Φ(t) = 2π f₀ (t + (r/2) t²)`, the one-period shift `Δ = 1 / f₀`
     induces linear drift rate `2π f_k (r / f₀)` at harmonic `f_k = k f₀` and peak phase error
     `2π f_k |r| / f₀²` on `[-1/f₀, 1/f₀]`, which quadruples (`4×`) under `f₀ ↦ f₀ / 2` at fixed
     relative glide `r = Ḟ₀ / f₀`, and equals `2π f_k |a| / f₀³` — octupling (`8×`) under
     `f₀ ↦ f₀ / 2` — at fixed absolute pitch slope `a = Ḟ₀ = r f₀` (Hz/s).
   - `rigidShift_chirp_mismatch_eq`, `rigidShift_chirp_mismatch_lower_bound`, &
     `rigidShift_chirp_complete_destruction`:
     For the uniform-window average on `[-L, L]`,
     `(1 / (2L)) ∫_{-L}^L (1 - cos(α t + γ)) dt = 1 - cos γ · sin(α L) / (α L) ≥ 1 - |sinc(α L)|`,
     reaching `1` identically for ALL constant phase alignments `γ ∈ ℝ` when `α L = π`.
   - `rigidShift_hannSq_mismatch_at_pi` & `rigidShift_hannSq_complete_destruction_at_three_pi`:
     For the Hann²-weighted average with `w(t) = (1 + cos(π t / L)) / 2` on `[-L, L]`, the
     normalized mismatch equals `1 - (2/3) cos γ ≥ 1/3` (attaining `1/3`, i.e. root-mismatch
     `1/√3 ≈ 0.577`, at optimal `γ = 0`) when `α L = π`, and reaches complete destruction `1`
     identically for ALL `γ ∈ ℝ` when `α L = 3π`.
   - `glottalPhase_bijective_of_pos_bound` & `phaseWarped_glottal_exact_periodic`:
     Any continuous pitch curve `F₀` with uniform positive floor `f_min ≤ F₀(t)` generates a
     bijective cumulative phase `glottalPhase φ₀ F₀ : ℝ → ℝ`; pulling back any constant-amplitude
     integer-harmonic glottal source along its inverse `tOfPhase` yields an exact `2π`-periodic
     function `ỹ(θ + 2π) = ỹ(θ)`.
3. **Complex Harmonic RPS, Blaschke All-Pass & Bilinear Frequency Warp, Factor-2 Causal Cepstral
   Fold & Crest-Factor Bounds:**
   - `harmonicRPS_timeShift_invariant`, `harmonicRPS_conj_timeShift_invariant`,
     `hilbertAllPass_unitModulus`, & `harmonicRPS_const_phase_rotation`:
     Both inverse (`u_k (u₁^k)⁻¹`) and conjugate (`u_k (u₁*)^k`) complex RPS are strictly invariant
     under rigid time shifts `τ ∈ ℝ`; under a frequency-independent constant-phase all-pass
     rotation `v k = e^{i ψ₀} u k`, both complex RPS operators scale by `e^{i (1 - k) ψ₀}`.
   - `blaschkeAllPass_denom_ne_zero`, `blaschkeAllPass_unitModulus`, `one_sub_a_cos_pos`,
     `bilinearWarp_hasDerivAt`, `bilinearWarp_strictMono`, &
     `blaschkeAllPass_eq_exp_neg_bilinearWarp`:
     For real `|a| < 1`, the first-order Blaschke all-pass `(e^{-iω} - a) / (1 - a e^{-iω})` has
     nonzero denominator, unit modulus `1`, and equals `e^{-i w̃(ω)}` where the bilinear frequency
     warp `w̃(ω) = ω + 2 arctan(a sin ω / (1 - a cos ω))` has exact strictly positive Jacobian
     `dw̃/dω = (1 - a²) / (1 + a² - 2 a cos ω)` and is strictly increasing on `ℝ`.
   - `causalFoldSpec_re_eq_realCosineSpec`, `causalFoldSpec_exp_norm_eq`,
     `evenCepstrum_twoSidedDFT_eq_realCosineSpec`, `causalFoldSpec_preserves_evenDFT_magnitude`, &
     `causalFoldSpec_neg_inverse`:
     For an even-length (`2M`, `M > 0`) real cepstrum `c`, the discrete factor-2 causal lifter
     (`c₀ + ∑_{m=1}^{M-1} 2 c_m e^{-imω} + c_M e^{-iMω}`) preserves the real cosine log-magnitude
     spectrum identically for all `ω ∈ ℝ`, matches the exact `2M`-point two-sided DFT magnitude
     of any even-symmetric cepstrum (`c_{2M-m} = c_m`) at every DFT bin `ω_k = π k / M`, and
     inverts multiplicatively under cepstral negation `c ↦ -c`.
   - `harmonicSum_meanSquare_phase_invariant`, `harmonicSum_abs_le_sum_amps`,
     `zeroPhase_attains_peak_sum`, & `twoHarmonic_quadrature_strict_peak_reduction`:
     Distinct positive integer harmonics have phase-invariant mean-square `(1/2) ∑ a_h²` and
     amplitude bound `≤ ∑ a_h` attained at `θ = 0` for zero phase; for `a₁, a₂ > 0`, quadrature
     second-harmonic phasing `a₁ cos θ + a₂ cos(2θ + π/2)` satisfies `|·| < a₁ + a₂` strictly for
     all `θ ∈ ℝ`.
4. **Causal All-Pole Formant Impulse-Response Truncation Energy & Resonance Error:**
   - `pole_tail_energy_ratio` & `pole_truncation_duration_iff`:
     For pole radius `r ∈ (0, 1)`, tail-to-total geometric energy ratio equals `r^{2L}`; for
     `r = exp(-π B / fs)` and `ε ∈ (0, 1)`, `r^{2L} ≤ ε ↔ L / fs ≥ log(1 / ε) / (2π B)`.
   - `pole_truncation_remainder_eq`, `pole_truncation_transfer_error_bound`, &
     `pole_truncation_resonance_peak_error`:
     Truncation error satisfies `‖H(ω) - H_L(ω)‖ ≤ r^L / (1 - r)` for all `ω ∈ ℝ`, with exact
     equality `r^L / (1 - r)` and relative peak error `r^L` at resonance `ω = ω₀`.
5. **Smooth `C¹` Scalar Gate, Seam-Jump Energy Bound & Spine-Rooted Cross-Frame `1:1` RPS Bridge:**
   - `hardThreshold_not_continuousAt`: hard step `if c < τ then 1 else 0` is discontinuous at `τ`.
   - `clampedSmoothstep_hasDerivAt`, `clampedSmoothstepDeriv_bounds`,
     `clampedSmoothstep_contDiff_one`, & `clampedSmoothstep_lipschitz`:
     Clamped cubic smoothstep is `C¹` everywhere with exact derivative `6 u (1 - u)` on `(0, 1)`
     and `0` outside, bounded in `[0, 3/2]`, and globally `(3/2)`-Lipschitz.
   - `seam_jump_firstDiff_energy_identity`, `seam_jump_firstDiff_energy_lower_bound`, &
     `seam_jump_linear_ramp_attains_bound`:
     Any `M`-step discrete transition from `a` to `b` has first-difference energy `≥ (b - a)² / M`,
     attained identically by the uniform linear ramp (so an abrupt `M = 1` seam incurs `M×` the
     minimal `M`-frame transition energy).
   - `harmonic_phase_lock_minimizes_spine_energy` & `harmonic_phase_lock_zero_spine_phaseDrift`
     (`root := .rooted`):
     For any nonnegative `K : Coupling (Fin n)` and unit-amplitude spine state `s : Spine.State n`,
     `Spine.energy K s ≥ - ∑ i, ∑ j, (K i j : ℝ)`, attaining exact equality and vanishing spine
     phase drift `Spine.phaseDrift K s k = 0` whenever all oscillators are `1:1` phase-locked
     (modeling cross-frame alignment of shift-invariant RPS phasors at a fixed harmonic `k`).

HARD BOUNDARY (do not round up):
- Proves exact deterministic Fourier, complex-analytic, calculus, geometric-series, and Rung-0
  spine-energy identities of the idealized continuous-time and discrete-time operators stated above.
- Family 1 proves exact phase-invariance of *total* windowed energy (and cross-harmonic
  orthogonality) for exact constant period `T₀`, exact support `W = N T₀`, and constant harmonic
  amplitudes. It does NOT prove identically-zero per-band MCEP log-envelope ripple (which is
  empirically small, `~0.0002–0.004 dB` for `3·T₀` Hann, but nonzero) and omits discrete sampling /
  FFT-bin leakage effects and intra-window pitch glide (analyzed separately in Family 2).
- Family 2 proves uniform-window complete cancellation breakdown at `α L = π`, whereas the
  Hann²-weighted mismatch reaches `1/3` (root-mismatch `1/√3`) at `α L = π` and complete breakdown
  `1` at `α L = 3π`. The `1 / F₀²` (`4×`/octave) scaling holds at fixed harmonic frequency `f_k`
  and fixed *relative* glide `r = Ḟ₀ / f₀`; at fixed *absolute* pitch slope `a = Ḟ₀` (Hz/s) it is
  `1 / F₀³` (`8×`/octave). `phaseWarped_glottal_exact_periodic` applies strictly to a
  constant-amplitude glottal source; fixed-Hz vocal-tract formants modulate harmonic amplitudes as
  harmonics sweep across formant bands during a pitch glide, and discrete resampling interpolation
  error is outside theorem scope.
- Family 3:
  - RPS invariance is proved for idealized harmonic phasors `u_k`, without modelling windowed-FFT
    bin estimation or inter-harmonic leakage.
  - "Constant-phase all-pass rotation" `e^{i ψ₀}` models a constant phase shift on positive
    frequencies (`sgn(ω)` Hilbert phase shifter) and is distinct from the discrete real-cepstrum
    Hilbert minimum-phase transform.
  - The factor-2 causal cepstral fold theorems prove exact real-part / log-magnitude preservation
    and multiplicative negation-inversion on the unit circle (`|z| = 1`); analyticity and
    zero-freeness inside the open unit disk (strict minimum-phase property) are NOT formalized here.
  - Perceptual loudness, roughness, or MOS are NOT claimed.
- Family 4 analyzes a single isolated causal complex pole `(1 - r e^{i(ω₀ - ω)})⁻¹` as an idealized
  model of a narrow vocal-tract formant; conjugate-pair cross-interference, multi-formant cascades,
  and cepstral-FIR approximation error are outside theorem scope (for example, a narrow `45 Hz`
  bandwidth pole requires `≈ 24.4 ms` for `-30 dB` tail energy; `20 ms` leaves `-24.6 dB` and `8 ms`
  leaves `-9.8 dB`).
- Family 5 proves `C¹` regularity and `(3/2)`-Lipschitz continuity of the scalar smoothstep gate in
  its coherence argument `u` (time-domain smoothness also depends on the trajectory `u(t)`), exact
  discrete first-difference seam energy bounds, and exact Rung-0 `Spine.energy` minimization /
  zero `Spine.phaseDrift` at `1:1` in-phase locking. `Spine.energy` models `1:1` cross-frame
  coherence of shift-invariant RPS phasors for a fixed harmonic `k`, NOT `k:1` cross-harmonic
  glottal-pulse locking. Empirical voicing-detection accuracy and perceptual naturalness are NOT
  claimed.
- Every registered `NodeMeta` node whose title invokes an acoustic/physical model carries an explicit
  `modelling-correspondence: ...` tag in `NodeMeta.imports` (only purely mathematical lemmas with
  purely mathematical titles carry `imports := []`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AcousticOscillatorSynthesis
import Foundation.Rung0_Substrate.Spine

namespace Foundation.Rung0.AcousticLowSpectrumPhysics

open Foundation.Meta Finset Foundation.Rung0 Foundation.Rung0.AcousticOscillatorSynthesis

/-! ## 1. Raised-Cosine Window Integer-Period Invariance & Ripple Obstructions -/

section RaisedCosineWindows

/-- General `(K + 1)`-term raised-cosine window on support `W`:
`raisedCosineWin K a W t = ∑_{j=0}^{K} a_j cos(2π j t / W)`. -/
noncomputable def raisedCosineWin (K : ℕ) (a : Fin (K + 1) → ℝ) (W t : ℝ) : ℝ :=
  ∑ j : Fin (K + 1), a j * Real.cos (2 * Real.pi * (j : ℝ) * t / W)

/-- Standard 2-term Hann window (`K = 1`, `a = [1/2, 1/2]`). -/
noncomputable def hannWin (W t : ℝ) : ℝ :=
  raisedCosineWin 1 ![1 / 2, 1 / 2] W t

/-- Exact 3-term Blackman window (`K = 2`, `a = [21/50, 1/2, 2/25] = [0.42, 0.5, 0.08]`). -/
noncomputable def blackmanWin (W t : ℝ) : ℝ :=
  raisedCosineWin 2 ![21 / 50, 1 / 2, 2 / 25] W t

/-- Helper product-to-sum identity `cos x * cos y = (cos (x + y) + cos (x - y)) / 2`. -/
private lemma cos_mul_cos_eq (x y : ℝ) :
    Real.cos x * Real.cos y = (Real.cos (x + y) + Real.cos (x - y)) / 2 := by
  rw [Real.cos_add, Real.cos_sub]
  ring

/-- **Complex Root-of-Unity Shifted Exponential Sum Vanishes.**
For any `N > 0`, integer `m` not divisible by `N`, and arbitrary phase shift `θ ∈ ℝ`:
  `∑_{r : Fin N} exp(i · 2π m (r + θ) / N) = 0`. -/
theorem root_of_unity_exp_sum_eq_zero {N : ℕ} (hN : 0 < N) {m : ℤ} (hm : ¬ ((N : ℤ) ∣ m))
    (θ : ℝ) :
    ∑ r : Fin N, Complex.exp (Complex.I * (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ))) = 0 := by
  have hN_ne : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hN)
  let ζ : ℂ := Complex.exp (Complex.I * ((2 * Real.pi * (m : ℝ) / (N : ℝ) : ℝ) : ℂ))
  let c : ℂ := Complex.exp (Complex.I * ((2 * Real.pi * (m : ℝ) * θ / (N : ℝ) : ℝ) : ℂ))
  have hterm : ∀ r : Fin N,
      Complex.exp (Complex.I * (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ))) =
        c * ζ ^ (r : ℕ) := by
    intro r
    dsimp only [c, ζ]
    rw [← Complex.exp_nat_mul, ← Complex.exp_add]
    congr 1
    push_cast
    field_simp [hN_ne]
    ring
  simp_rw [hterm, ← Finset.mul_sum, Fin.sum_univ_eq_sum_range (fun r => ζ ^ r)]
  have hζ_ne_one : ζ ≠ 1 := by
    intro h1
    dsimp only [ζ] at h1
    rw [Complex.exp_eq_one_iff] at h1
    obtain ⟨k, hk⟩ := h1
    have hpi_ne : (2 * Real.pi : ℂ) ≠ 0 := by
      have : (2 * Real.pi : ℝ) ≠ 0 := ne_of_gt (mul_pos two_pos Real.pi_pos)
      exact_mod_cast this
    have him : 2 * Real.pi * (m : ℝ) / (N : ℝ) = (k : ℝ) * (2 * Real.pi) := by
      have hk' : Complex.I * ((2 * Real.pi * (m : ℝ) / (N : ℝ) : ℝ) : ℂ) =
          (((k : ℝ) * (2 * Real.pi) : ℝ) : ℂ) * Complex.I := by
        rw [hk]; push_cast; ring
      have h' := congrArg Complex.im hk'
      simp only [Complex.mul_im, Complex.I_re, Complex.I_im, Complex.ofReal_re, Complex.ofReal_im] at h'
      linarith
    have h2pi_ne : (2 * Real.pi : ℝ) ≠ 0 := ne_of_gt (mul_pos two_pos Real.pi_pos)
    have hdiv : (m : ℝ) / (N : ℝ) = (k : ℝ) := by
      have hmul : (2 * Real.pi) * ((m : ℝ) / (N : ℝ)) = (2 * Real.pi) * (k : ℝ) := by
        have h1' : (2 * Real.pi) * ((m : ℝ) / (N : ℝ)) = 2 * Real.pi * (m : ℝ) / (N : ℝ) := by ring
        rw [h1', him]; ring
      exact mul_left_cancel₀ h2pi_ne hmul
    have hreal : (m : ℝ) = ((N : ℤ) * k : ℤ) := by
      have h1' : (m : ℝ) = (k : ℝ) * (N : ℝ) := (div_eq_iff hN_ne).mp hdiv
      push_cast
      linarith
    have hint : m = (N : ℤ) * k := by exact_mod_cast hreal
    exact hm ⟨k, hint⟩
  have hζ_pow : ζ ^ N = 1 := by
    dsimp only [ζ]
    rw [← Complex.exp_nat_mul]
    have hN_c : (N : ℂ) ≠ 0 := by exact_mod_cast hN_ne
    have harg : (N : ℂ) * (Complex.I * ((2 * Real.pi * (m : ℝ) / (N : ℝ) : ℝ) : ℂ)) =
        (m : ℂ) * (2 * Real.pi * Complex.I) := by
      push_cast
      field_simp [hN_c]
    rw [harg, Complex.exp_int_mul_two_pi_mul_I]
  have hgeom : (∑ r ∈ Finset.range N, ζ ^ r) * (ζ - 1) = 0 := by
    rw [geom_sum_mul, hζ_pow, sub_self]
  have hsum0 : ∑ r ∈ Finset.range N, ζ ^ r = 0 :=
    (mul_eq_zero.mp hgeom).resolve_right (sub_ne_zero.mpr hζ_ne_one)
  rw [hsum0, mul_zero]

/-- **Root-of-Unity Shifted Cosine Sum Vanishes.**
For `N > 0`, integer `m` not divisible by `N`, and any `θ ∈ ℝ`:
  `∑_{r : Fin N} cos(2π m (r + θ) / N) = 0`. -/
theorem root_of_unity_cos_sum_eq_zero {N : ℕ} (hN : 0 < N) {m : ℤ} (hm : ¬ ((N : ℤ) ∣ m))
    (θ : ℝ) :
    ∑ r : Fin N, Real.cos (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) = 0 := by
  have h := congrArg Complex.re (root_of_unity_exp_sum_eq_zero hN hm θ)
  rw [Complex.zero_re, Complex.re_sum] at h
  have hre : ∀ r : Fin N,
      (Complex.exp (Complex.I * (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ)))).re =
        Real.cos (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) := by
    intro r
    have harg : Complex.I * (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) =
        ((2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ) : ℝ) : ℂ) * Complex.I := by
      push_cast; ring
    rw [harg, Complex.exp_mul_I]
    simp only [Complex.add_re, Complex.mul_re, Complex.I_re, Complex.I_im,
      ← Complex.ofReal_cos, ← Complex.ofReal_sin, Complex.ofReal_re, Complex.ofReal_im]
    ring
  simp_rw [hre] at h
  exact h

/-- **Root-of-Unity Shifted Sine Sum Vanishes.**
For `N > 0`, integer `m` not divisible by `N`, and any `θ ∈ ℝ`:
  `∑_{r : Fin N} sin(2π m (r + θ) / N) = 0`. -/
theorem root_of_unity_sin_sum_eq_zero {N : ℕ} (hN : 0 < N) {m : ℤ} (hm : ¬ ((N : ℤ) ∣ m))
    (θ : ℝ) :
    ∑ r : Fin N, Real.sin (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) = 0 := by
  have h := congrArg Complex.im (root_of_unity_exp_sum_eq_zero hN hm θ)
  rw [Complex.zero_im, Complex.im_sum] at h
  have him : ∀ r : Fin N,
      (Complex.exp (Complex.I * (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ)))).im =
        Real.sin (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) := by
    intro r
    have harg : Complex.I * (2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) =
        ((2 * Real.pi * (m : ℝ) * ((r : ℝ) + θ) / (N : ℝ) : ℝ) : ℂ) * Complex.I := by
      push_cast; ring
    rw [harg, Complex.exp_mul_I]
    simp only [Complex.add_im, Complex.mul_im, Complex.I_re, Complex.I_im,
      ← Complex.ofReal_cos, ← Complex.ofReal_sin, Complex.ofReal_re, Complex.ofReal_im]
    ring
  simp_rw [him] at h
  exact h

/-- Helper: integer `m` with `0 < |m|` and `|m| < N` is not divisible by `N`. -/
private lemma not_dvd_of_abs_lt {N : ℕ} {m : ℤ} (hm0 : m ≠ 0) (hmN : |m| < (N : ℤ)) :
    ¬ ((N : ℤ) ∣ m) := by
  intro ⟨q, hq⟩
  have hq0 : q ≠ 0 := by
    intro h0; rw [h0, mul_zero] at hq; exact hm0 hq
  have hq1 : (1 : ℤ) ≤ |q| := Int.one_le_abs hq0
  have habs : |m| = (N : ℤ) * |q| := by
    rw [hq, abs_mul, abs_of_nonneg (Int.natCast_nonneg N)]
  have hge : (N : ℤ) ≤ |m| := by nlinarith
  omega

/-- **Exact Raised-Cosine Window Squared Lattice-Sum Invariance (`N > 2K`).**
For ANY `(K + 1)`-term raised-cosine window, ANY integer number of pitch periods `N > 2K`,
`T₀ > 0`, and ANY pulse-phase offset `t₀ ∈ ℝ`:
  `∑_{r : Fin N} w_K(a, N T₀, t₀ + r T₀)² = N * (a₀² + (1/2) ∑_{j : Fin K} a_{j+1}²)`,
strictly independent of `t₀` (exact zero pulse-phase ripple). -/
theorem raisedCosine_sq_lattice_sum_invariant
    (K : ℕ) (a : Fin (K + 1) → ℝ) {N : ℕ} (hN : 2 * K < N)
    {T₀ : ℝ} (hT₀ : 0 < T₀) (t₀ : ℝ) :
    ∑ r : Fin N, (raisedCosineWin K a ((N : ℝ) * T₀) (t₀ + (r : ℝ) * T₀)) ^ 2 =
      (N : ℝ) * ((a 0) ^ 2 + (1 / 2 : ℝ) * ∑ j : Fin K, (a j.succ) ^ 2) := by
  have hN_pos : 0 < N := by omega
  have hT₀_ne : T₀ ≠ 0 := ne_of_gt hT₀
  have hN_ne : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hN_pos)
  set θ : ℝ := t₀ / T₀
  have harg_eq : ∀ (j : Fin (K + 1)) (r : Fin N),
      2 * Real.pi * (j : ℝ) * (t₀ + (r : ℝ) * T₀) / ((N : ℝ) * T₀) =
        2 * Real.pi * ((j : ℕ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ) := by
    intro j r
    dsimp only [θ]
    field_simp [hT₀_ne, hN_ne]
    ring
  have hexp : ∀ r : Fin N,
      (raisedCosineWin K a ((N : ℝ) * T₀) (t₀ + (r : ℝ) * T₀)) ^ 2 =
        ∑ i : Fin (K + 1), ∑ j : Fin (K + 1),
          a i * a j *
            ((Real.cos (2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) +
              Real.cos (2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ))) / 2) := by
    intro r
    unfold raisedCosineWin
    rw [sq, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [harg_eq i r, harg_eq j r]
    have hmul : a i * Real.cos (2 * Real.pi * (i : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) *
        (a j * Real.cos (2 * Real.pi * (j : ℝ) * ((r : ℝ) + θ) / (N : ℝ))) =
        a i * a j *
          (Real.cos (2 * Real.pi * (i : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) *
           Real.cos (2 * Real.pi * (j : ℝ) * ((r : ℝ) + θ) / (N : ℝ))) := by ring
    rw [hmul, cos_mul_cos_eq]
    congr 1
    have hplus : 2 * Real.pi * (i : ℝ) * ((r : ℝ) + θ) / (N : ℝ) +
        2 * Real.pi * (j : ℝ) * ((r : ℝ) + θ) / (N : ℝ) =
        2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ) := by
      push_cast; ring
    have hminus : 2 * Real.pi * (i : ℝ) * ((r : ℝ) + θ) / (N : ℝ) -
        2 * Real.pi * (j : ℝ) * ((r : ℝ) + θ) / (N : ℝ) =
        2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ) := by
      push_cast; ring
    rw [hplus, hminus]
  simp_rw [hexp]
  rw [Finset.sum_comm]
  have hswap :
      (∑ i : Fin (K + 1), ∑ r : Fin N, ∑ j : Fin (K + 1),
        a i * a j *
          ((Real.cos (2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) +
            Real.cos (2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ))) / 2)) =
      ∑ i : Fin (K + 1), ∑ j : Fin (K + 1),
        a i * a j *
          (((∑ r : Fin N,
              Real.cos (2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ))) +
            (∑ r : Fin N,
              Real.cos (2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ)))) / 2) := by
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [← Finset.mul_sum, ← Finset.sum_div, Finset.sum_add_distrib]
  rw [hswap]
  have hpair : ∀ i j : Fin (K + 1),
      a i * a j *
        (((∑ r : Fin N,
            Real.cos (2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ))) +
          (∑ r : Fin N,
            Real.cos (2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ)))) / 2) =
      if i = j then (if i = 0 then (N : ℝ) * (a 0) ^ 2 else ((N : ℝ) / 2) * (a i) ^ 2) else 0 := by
    intro i j
    have hi_le : (i : ℕ) ≤ K := Nat.lt_succ_iff.mp i.isLt
    have hj_le : (j : ℕ) ≤ K := Nat.lt_succ_iff.mp j.isLt
    by_cases hij : i = j
    · subst hij
      have hsub_sum :
          ∑ r : Fin N,
            Real.cos (2 * Real.pi * (((i : ℕ) - (i : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) =
          (N : ℝ) := by
        simp [Finset.sum_const]
      by_cases hi0 : i = 0
      · subst hi0
        have hadd_sum :
            ∑ r : Fin N,
              Real.cos (2 * Real.pi * ((((0 : Fin (K + 1)) : ℕ) + ((0 : Fin (K + 1)) : ℕ) : ℤ) : ℝ) *
                ((r : ℝ) + θ) / (N : ℝ)) = (N : ℝ) := by
          simp [Finset.sum_const]
        simp only [↓reduceIte, hadd_sum, hsub_sum]
        ring
      · have hi_pos : 0 < (i : ℕ) := Nat.pos_of_ne_zero (fun h => hi0 (Fin.ext h))
        have hadd_ndvd : ¬ ((N : ℤ) ∣ (((i : ℕ) : ℤ) + ((i : ℕ) : ℤ))) :=
          not_dvd_of_abs_lt (by omega) (by rw [abs_of_nonneg (by omega)]; omega)
        have hadd_sum :
            ∑ r : Fin N,
              Real.cos (2 * Real.pi * (((i : ℕ) + (i : ℕ) : ℤ) : ℝ) * ((r : ℝ) + θ) / (N : ℝ)) = 0 :=
          root_of_unity_cos_sum_eq_zero hN_pos hadd_ndvd θ
        simp only [↓reduceIte, hi0, hadd_sum, hsub_sum]
        ring
    · have hne_val : (i : ℕ) ≠ (j : ℕ) := fun h => hij (Fin.ext h)
      have hadd_ndvd : ¬ ((N : ℤ) ∣ (((i : ℕ) : ℤ) + ((j : ℕ) : ℤ))) :=
        not_dvd_of_abs_lt (by omega) (by rw [abs_of_nonneg (by omega)]; omega)
      have hsub_ndvd : ¬ ((N : ℤ) ∣ (((i : ℕ) : ℤ) - ((j : ℕ) : ℤ))) := by
        refine not_dvd_of_abs_lt (by omega) ?_
        rw [abs_lt]
        omega
      have hadd_sum := root_of_unity_cos_sum_eq_zero hN_pos hadd_ndvd θ
      have hsub_sum := root_of_unity_cos_sum_eq_zero hN_pos hsub_ndvd θ
      simp only [hij, ↓reduceIte, hadd_sum, hsub_sum]
      ring
  simp_rw [hpair]
  simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
  rw [Fin.sum_univ_succ]
  simp only [↓reduceIte, Fin.succ_ne_zero]
  rw [← Finset.mul_sum]
  ring

/-- **Exact 3-Period Hann Lattice-Sum Invariance (`9/8` for all `t₀`).** -/
theorem hann_three_period_lattice_invariant {T₀ : ℝ} (hT₀ : 0 < T₀) (t₀ : ℝ) :
    ∑ r : Fin 3, (hannWin (3 * T₀) (t₀ + (r : ℝ) * T₀)) ^ 2 = 9 / 8 := by
  have h := raisedCosine_sq_lattice_sum_invariant 1 ![1 / 2, 1 / 2] (by norm_num : 2 * 1 < 3) hT₀ t₀
  unfold hannWin
  simpa only [Nat.cast_ofNat] using h.trans (by
    rw [Fin.sum_univ_one]
    norm_num)

/-- **Exact 5-Period Blackman Lattice-Sum Invariance (`1523/1000` for all `t₀`).** -/
theorem blackman_five_period_lattice_invariant {T₀ : ℝ} (hT₀ : 0 < T₀) (t₀ : ℝ) :
    ∑ r : Fin 5, (blackmanWin (5 * T₀) (t₀ + (r : ℝ) * T₀)) ^ 2 = 1523 / 1000 := by
  have h := raisedCosine_sq_lattice_sum_invariant 2 ![21 / 50, 1 / 2, 2 / 25]
    (by norm_num : 2 * 2 < 5) hT₀ t₀
  unfold blackmanWin
  simpa only [Nat.cast_ofNat] using h.trans (by
    simp [Fin.sum_univ_two]
    norm_num)

/-- **Exact Symmetric Cosine Integral Formula.**
For any `ω ≠ 0`, `L ∈ ℝ`, and phase `ψ ∈ ℝ`:
  `∫ t in (-L)..L, cos(ω t + ψ) = 2 cos ψ · sin(ω L) / ω`. -/
theorem integral_cos_symm_eq {ω : ℝ} (hω : ω ≠ 0) (L ψ : ℝ) :
    ∫ t in (-L)..L, Real.cos (ω * t + ψ) = 2 * Real.cos ψ * Real.sin (ω * L) / ω := by
  let F : ℝ → ℝ := fun t => Real.sin (ω * t + ψ) / ω
  have hderiv : ∀ t ∈ Set.uIcc (-L) L, HasDerivAt F (Real.cos (ω * t + ψ)) t := by
    intro t _
    have hlin : HasDerivAt (fun x => ω * x + ψ) ω t := by
      simpa using ((hasDerivAt_id t).const_mul ω).add_const ψ
    have hsin : HasDerivAt (fun x => Real.sin (ω * x + ψ)) (Real.cos (ω * t + ψ) * ω) t := by
      simpa only [Function.comp_def] using (Real.hasDerivAt_sin (ω * t + ψ)).comp t hlin
    have hdiv := hsin.div_const ω
    have hval : Real.cos (ω * t + ψ) * ω / ω = Real.cos (ω * t + ψ) :=
      mul_div_cancel_right₀ _ hω
    rwa [hval] at hdiv
  have hcont : IntervalIntegrable (fun t => Real.cos (ω * t + ψ)) MeasureTheory.volume (-L) L :=
    (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).intervalIntegrable _ _
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hcont]
  dsimp only [F]
  have htrig : Real.sin (ω * L + ψ) - Real.sin (ω * -L + ψ) = 2 * Real.cos ψ * Real.sin (ω * L) := by
    have h1 : ω * -L + ψ = -(ω * L) + ψ := by ring
    rw [h1, Real.sin_add, Real.sin_add, Real.sin_neg, Real.cos_neg]
    ring
  rw [← sub_div, htrig]

/-- Corollary: when `ω * L = n * π` for a nonzero integer `n`, the symmetric cosine integral
vanishes identically for every phase offset `ψ ∈ ℝ`. -/
theorem integral_cos_symm_eq_zero_of_int_pi {ω L : ℝ} {n : ℤ}
    (hω : ω ≠ 0) (hn : ω * L = (n : ℝ) * Real.pi) (ψ : ℝ) :
    ∫ t in (-L)..L, Real.cos (ω * t + ψ) = 0 := by
  rw [integral_cos_symm_eq hω L ψ, hn, Real.sin_int_mul_pi, mul_zero, zero_div]

/-- **Continuous Raised-Cosine Window-Harmonic Orthogonality (`N > 2K`).**
For any `N > 2K`, `T₀ > 0`, nonzero integer harmonic `k ≠ 0`, window term `0 ≤ m ≤ 2K`, and
arbitrary phase shift `ψ ∈ ℝ`:
  `∫_{-N T₀/2}^{N T₀/2} cos(2π m t / (N T₀)) * cos(2π k t / T₀ + ψ) dt = 0`
  (and identically for `cos * sin`, setting `ψ ↦ ψ - π/2`). -/
theorem raisedCosine_continuous_harmonic_orthogonality {K N m : ℕ} {k : ℤ}
    (hN : 2 * K < N) (hm : m ≤ 2 * K) (hk : k ≠ 0) {T₀ : ℝ} (hT₀ : 0 < T₀) (ψ : ℝ) :
    (∫ t in (-((N : ℝ) * T₀) / 2)..(((N : ℝ) * T₀) / 2),
      Real.cos (2 * Real.pi * (m : ℝ) * t / ((N : ℝ) * T₀)) *
        Real.cos (2 * Real.pi * (k : ℝ) * t / T₀ + ψ)) = 0 ∧
    (∫ t in (-((N : ℝ) * T₀) / 2)..(((N : ℝ) * T₀) / 2),
      Real.cos (2 * Real.pi * (m : ℝ) * t / ((N : ℝ) * T₀)) *
        Real.sin (2 * Real.pi * (k : ℝ) * t / T₀ + ψ)) = 0 := by
  have hN_pos : 0 < N := by omega
  have hNT₀_pos : 0 < (N : ℝ) * T₀ := mul_pos (Nat.cast_pos.mpr hN_pos) hT₀
  have hNT₀_ne : (N : ℝ) * T₀ ≠ 0 := ne_of_gt hNT₀_pos
  have hT₀_ne : T₀ ≠ 0 := ne_of_gt hT₀
  have hN_ne : (N : ℝ) ≠ 0 := ne_of_gt (Nat.cast_pos.mpr hN_pos)
  have hcos_gen : ∀ ψ' : ℝ,
      ∫ t in (-(((N : ℝ) * T₀) / 2))..(((N : ℝ) * T₀) / 2),
        Real.cos (2 * Real.pi * (m : ℝ) * t / ((N : ℝ) * T₀)) *
          Real.cos (2 * Real.pi * (k : ℝ) * t / T₀ + ψ') = 0 := by
    intro ψ'
    let n₁ : ℤ := (m : ℤ) + (N : ℤ) * k
    let n₂ : ℤ := (m : ℤ) - (N : ℤ) * k
    have hn₁_ne : n₁ ≠ 0 := by
      dsimp only [n₁]
      have hk1 : (1 : ℤ) ≤ |k| := Int.one_le_abs hk
      rcases lt_or_gt_of_ne hk with hkn | hkp <;> nlinarith
    have hn₂_ne : n₂ ≠ 0 := by
      dsimp only [n₂]
      rcases lt_or_gt_of_ne hk with hkn | hkp <;> nlinarith
    let ω₁ : ℝ := 2 * Real.pi * (n₁ : ℝ) / ((N : ℝ) * T₀)
    let ω₂ : ℝ := 2 * Real.pi * (n₂ : ℝ) / ((N : ℝ) * T₀)
    have hω₁_ne : ω₁ ≠ 0 := by
      dsimp only [ω₁]
      have h1 : (n₁ : ℝ) ≠ 0 := Int.cast_ne_zero.mpr hn₁_ne
      exact div_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero Real.pi_ne_zero) h1) hNT₀_ne
    have hω₂_ne : ω₂ ≠ 0 := by
      dsimp only [ω₂]
      have h2 : (n₂ : ℝ) ≠ 0 := Int.cast_ne_zero.mpr hn₂_ne
      exact div_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero Real.pi_ne_zero) h2) hNT₀_ne
    have hpt : ∀ t : ℝ,
        Real.cos (2 * Real.pi * (m : ℝ) * t / ((N : ℝ) * T₀)) *
          Real.cos (2 * Real.pi * (k : ℝ) * t / T₀ + ψ') =
          (Real.cos (ω₁ * t + ψ') + Real.cos (ω₂ * t + (-ψ'))) / 2 := by
      intro t
      rw [cos_mul_cos_eq]
      have ha : 2 * Real.pi * (m : ℝ) * t / ((N : ℝ) * T₀) +
          (2 * Real.pi * (k : ℝ) * t / T₀ + ψ') = ω₁ * t + ψ' := by
        dsimp only [ω₁, n₁]; push_cast; field_simp [hN_ne, hT₀_ne]; ring
      have hb : 2 * Real.pi * (m : ℝ) * t / ((N : ℝ) * T₀) -
          (2 * Real.pi * (k : ℝ) * t / T₀ + ψ') = ω₂ * t + (-ψ') := by
        dsimp only [ω₂, n₂]; push_cast; field_simp [hN_ne, hT₀_ne]; ring
      rw [ha, hb]
    simp_rw [hpt, intervalIntegral.integral_div]
    have hi1 : IntervalIntegrable (fun t => Real.cos (ω₁ * t + ψ'))
        MeasureTheory.volume (-(((N : ℝ) * T₀) / 2)) (((N : ℝ) * T₀) / 2) :=
      (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).intervalIntegrable _ _
    have hi2 : IntervalIntegrable (fun t => Real.cos (ω₂ * t + (-ψ')))
        MeasureTheory.volume (-(((N : ℝ) * T₀) / 2)) (((N : ℝ) * T₀) / 2) :=
      (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).intervalIntegrable _ _
    rw [intervalIntegral.integral_add hi1 hi2]
    have hz1 : ∫ t in (-(((N : ℝ) * T₀) / 2))..(((N : ℝ) * T₀) / 2), Real.cos (ω₁ * t + ψ') = 0 :=
      integral_cos_symm_eq_zero_of_int_pi hω₁_ne (by dsimp only [ω₁]; field_simp [hNT₀_ne]) ψ'
    have hz2 : ∫ t in (-(((N : ℝ) * T₀) / 2))..(((N : ℝ) * T₀) / 2), Real.cos (ω₂ * t + (-ψ')) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi hω₂_ne (by dsimp only [ω₂]; field_simp [hNT₀_ne]) (-ψ')
    rw [hz1, hz2]
    norm_num
  have hneg : -((N : ℝ) * T₀) / 2 = -(((N : ℝ) * T₀) / 2) := by ring
  rw [hneg]
  refine ⟨hcos_gen ψ, ?_⟩
  have hsin_eq : ∀ t : ℝ,
      Real.sin (2 * Real.pi * (k : ℝ) * t / T₀ + ψ) =
        Real.cos (2 * Real.pi * (k : ℝ) * t / T₀ + (ψ - Real.pi / 2)) := by
    intro t
    have h1 : 2 * Real.pi * (k : ℝ) * t / T₀ + (ψ - Real.pi / 2) =
        (2 * Real.pi * (k : ℝ) * t / T₀ + ψ) - Real.pi / 2 := by ring
    rw [h1, Real.cos_sub_pi_div_two]
  simp_rw [hsin_eq]
  exact hcos_gen (ψ - Real.pi / 2)

/-- Exact squared-window integral `∫_{-W/2}^{W/2} w_K(a, W, t)² dt = W * (a₀² + (1/2) ∑_{j=1}^K a_j²)`. -/
theorem raisedCosine_sq_integral_eq (K : ℕ) (a : Fin (K + 1) → ℝ) {W : ℝ} (hW : 0 < W) :
    ∫ t in (-(W / 2))..(W / 2), (raisedCosineWin K a W t) ^ 2 =
      W * ((a 0) ^ 2 + (1 / 2 : ℝ) * ∑ j : Fin K, (a j.succ) ^ 2) := by
  have hW_ne : W ≠ 0 := ne_of_gt hW
  have hexp : ∀ t : ℝ,
      (raisedCosineWin K a W t) ^ 2 =
        ∑ i : Fin (K + 1), ∑ j : Fin (K + 1),
          a i * a j *
            ((Real.cos ((2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) / W) * t + 0) +
              Real.cos ((2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) / W) * t + 0)) / 2) := by
    intro t
    unfold raisedCosineWin
    rw [sq, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hmul : a i * Real.cos (2 * Real.pi * (i : ℝ) * t / W) *
        (a j * Real.cos (2 * Real.pi * (j : ℝ) * t / W)) =
        a i * a j *
          (Real.cos (2 * Real.pi * (i : ℝ) * t / W) *
           Real.cos (2 * Real.pi * (j : ℝ) * t / W)) := by ring
    rw [hmul, cos_mul_cos_eq]
    congr 1
    have hplus : 2 * Real.pi * (i : ℝ) * t / W + 2 * Real.pi * (j : ℝ) * t / W =
        (2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) / W) * t + 0 := by push_cast; ring
    have hminus : 2 * Real.pi * (i : ℝ) * t / W - 2 * Real.pi * (j : ℝ) * t / W =
        (2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) / W) * t + 0 := by push_cast; ring
    rw [hplus, hminus]
  simp_rw [hexp]
  have hcont_term : ∀ i j : Fin (K + 1),
      Continuous (fun t : ℝ => a i * a j *
        ((Real.cos ((2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) / W) * t + 0) +
          Real.cos ((2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) / W) * t + 0)) / 2)) :=
    fun i j =>
      continuous_const.mul (((Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).add
        (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const))).div_const 2)
  have hint_term : ∀ i j : Fin (K + 1),
      IntervalIntegrable
        (fun t => a i * a j *
          ((Real.cos ((2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) / W) * t + 0) +
            Real.cos ((2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) / W) * t + 0)) / 2))
        MeasureTheory.volume (-(W / 2)) (W / 2) := fun i j =>
    (hcont_term i j).intervalIntegrable _ _
  rw [intervalIntegral.integral_finsetSum fun i _ =>
    (continuous_finsetSum Finset.univ fun j _ => hcont_term i j).intervalIntegrable _ _]
  have hinner : ∀ i : Fin (K + 1),
      ∫ t in (-(W / 2))..(W / 2),
        ∑ j : Fin (K + 1),
          a i * a j *
            ((Real.cos ((2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) / W) * t + 0) +
              Real.cos ((2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) / W) * t + 0)) / 2) =
      if i = 0 then W * (a 0) ^ 2 else (W / 2) * (a i) ^ 2 := by
    intro i
    rw [intervalIntegral.integral_finsetSum fun j _ => hint_term i j]
    have hpair : ∀ j : Fin (K + 1),
        ∫ t in (-(W / 2))..(W / 2),
          a i * a j *
            ((Real.cos ((2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) / W) * t + 0) +
              Real.cos ((2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) / W) * t + 0)) / 2) =
        if i = j then (if i = 0 then W * (a 0) ^ 2 else (W / 2) * (a i) ^ 2) else 0 := by
      intro j
      rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_div]
      have hi1 : IntervalIntegrable
          (fun t => Real.cos ((2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℤ) : ℝ) / W) * t + 0))
          MeasureTheory.volume (-(W / 2)) (W / 2) :=
        (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).intervalIntegrable _ _
      have hi2 : IntervalIntegrable
          (fun t => Real.cos ((2 * Real.pi * (((i : ℕ) - (j : ℕ) : ℤ) : ℝ) / W) * t + 0))
          MeasureTheory.volume (-(W / 2)) (W / 2) :=
        (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).intervalIntegrable _ _
      rw [intervalIntegral.integral_add hi1 hi2]
      have hint_nz : ∀ n : ℤ, n ≠ 0 →
          ∫ t in (-(W / 2))..(W / 2), Real.cos ((2 * Real.pi * (n : ℝ) / W) * t + 0) = 0 := by
        intro n hn
        have hω : 2 * Real.pi * (n : ℝ) / W ≠ 0 :=
          div_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero Real.pi_ne_zero) (Int.cast_ne_zero.mpr hn)) hW_ne
        exact integral_cos_symm_eq_zero_of_int_pi hω (by field_simp [hW_ne]) 0
      by_cases hij : i = j
      · subst hij
        have hsub : ∫ t in (-(W / 2))..(W / 2),
            Real.cos ((2 * Real.pi * (((i : ℕ) - (i : ℕ) : ℤ) : ℝ) / W) * t + 0) = W := by
          simp only [sub_self, Int.cast_zero, mul_zero, zero_div, zero_mul, add_zero, Real.cos_zero,
            intervalIntegral.integral_const, smul_eq_mul]
          ring
        by_cases hi0 : i = 0
        · subst hi0
          have hadd : ∫ t in (-(W / 2))..(W / 2),
              Real.cos ((2 * Real.pi * ((((0 : Fin (K + 1)) : ℕ) + ((0 : Fin (K + 1)) : ℕ) : ℤ) : ℝ) / W) * t + 0) = W := by
            simp only [Fin.val_zero, Nat.cast_zero, add_zero, Int.cast_zero, mul_zero, zero_div,
              zero_mul, Real.cos_zero, intervalIntegral.integral_const, smul_eq_mul]
            ring
          simp only [↓reduceIte, hadd, hsub]
          ring
        · have hi_pos : 0 < (i : ℕ) := Nat.pos_of_ne_zero (fun h => hi0 (Fin.ext h))
          have hadd := hint_nz ((i : ℕ) + (i : ℕ)) (by omega)
          simp only [↓reduceIte, hi0, hadd, hsub]
          ring
      · have hne : (i : ℕ) ≠ (j : ℕ) := fun h => hij (Fin.ext h)
        have hadd := hint_nz ((i : ℕ) + (j : ℕ)) (by omega)
        have hsub := hint_nz ((i : ℕ) - (j : ℕ)) (by omega)
        simp only [hij, ↓reduceIte, hadd, hsub]
        ring
    simp_rw [hpair]
    simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
  simp_rw [hinner]
  rw [Fin.sum_univ_succ]
  simp only [↓reduceIte, Fin.succ_ne_zero, ← Finset.mul_sum]
  ring

/-- **Continuous Multi-Harmonic Windowed Energy Phase-Invariance (`N > 2K`).**
For any `(K + 1)`-term raised-cosine window on `N > 2K` pitch periods (`W = N T₀`, `T₀ > 0`) and
any finite periodic harmonic sum `x(t) = ∑_h c_h cos(2π k_h (t - t₀) / T₀ + φ_h)` with distinct
positive integer harmonics (`1 ≤ k_h`, `Function.Injective k`):
  `∫_{-W/2}^{W/2} w_K(a, W, t)² x(t)² dt = ((1/2) * ∫_{-W/2}^{W/2} w_K(a, W, t)² dt) * ∑_h c_h²`,
strictly independent of pulse-phase offset `t₀` and every harmonic phase `φ_h`. -/
theorem multiHarmonic_windowed_energy_phase_invariant
    {K N H : ℕ} (a : Fin (K + 1) → ℝ) (hN : 2 * K < N) {T₀ : ℝ} (hT₀ : 0 < T₀)
    (c φ : Fin H → ℝ) (k : Fin H → ℕ)
    (hk_pos : ∀ h : Fin H, 1 ≤ k h) (hk_inj : Function.Injective k) (t₀ : ℝ) :
    let W : ℝ := (N : ℝ) * T₀
    let x : ℝ → ℝ := fun t => ∑ h : Fin H, c h * Real.cos (2 * Real.pi * (k h : ℝ) * (t - t₀) / T₀ + φ h)
    ∫ t in (-(W / 2))..(W / 2), (raisedCosineWin K a W t) ^ 2 * (x t) ^ 2 =
      ((1 / 2 : ℝ) * ∫ t in (-(W / 2))..(W / 2), (raisedCosineWin K a W t) ^ 2) *
        ∑ h : Fin H, (c h) ^ 2 := by
  intro W x
  have hN_pos : 0 < N := by omega
  have hW_pos : 0 < W := mul_pos (Nat.cast_pos.mpr hN_pos) hT₀
  have hT₀_ne : T₀ ≠ 0 := ne_of_gt hT₀
  have hN_ne : (N : ℝ) ≠ 0 := ne_of_gt (Nat.cast_pos.mpr hN_pos)
  -- First show `∫ w_K² * cos(2π κ t / T₀ + ψ) = 0` for every nonzero integer `κ` and phase `ψ`.
  have horth_w2 : ∀ (κ : ℤ), κ ≠ 0 → ∀ (ψ : ℝ),
      ∫ t in (-(W / 2))..(W / 2),
        (raisedCosineWin K a W t) ^ 2 * Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ) = 0 := by
    intro κ hκ ψ
    have hdecomp : ∀ t : ℝ,
        (raisedCosineWin K a W t) ^ 2 * Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ) =
          ∑ i : Fin (K + 1), ∑ j : Fin (K + 1),
            (a i * a j / 2) *
              (Real.cos (2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℕ) : ℝ) * t / W) *
                  Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ) +
               Real.cos (2 * Real.pi * ((Int.natAbs ((i : ℤ) - (j : ℤ)) : ℕ) : ℝ) * t / W) *
                  Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ)) := by
      intro t
      unfold raisedCosineWin
      rw [sq, Finset.sum_mul, Finset.sum_mul]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum, Finset.sum_mul]
      refine Finset.sum_congr rfl fun j _ => ?_
      have h1 : a i * Real.cos (2 * Real.pi * (i : ℝ) * t / W) *
          (a j * Real.cos (2 * Real.pi * (j : ℝ) * t / W)) =
          a i * a j * (Real.cos (2 * Real.pi * (i : ℝ) * t / W) *
            Real.cos (2 * Real.pi * (j : ℝ) * t / W)) := by ring
      rw [h1, cos_mul_cos_eq]
      have hsum_arg : 2 * Real.pi * (i : ℝ) * t / W + 2 * Real.pi * (j : ℝ) * t / W =
          2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℕ) : ℝ) * t / W := by push_cast; ring
      have hdif_arg :
          Real.cos (2 * Real.pi * (i : ℝ) * t / W - 2 * Real.pi * (j : ℝ) * t / W) =
          Real.cos (2 * Real.pi * ((Int.natAbs ((i : ℤ) - (j : ℤ)) : ℕ) : ℝ) * t / W) := by
        rcases le_or_gt (j : ℕ) (i : ℕ) with hji | hij
        · have habs : (Int.natAbs ((i : ℤ) - (j : ℤ)) : ℝ) = (i : ℝ) - (j : ℝ) := by
            have hnn : (0 : ℤ) ≤ (i : ℤ) - (j : ℤ) := by omega
            have hcast : ((Int.natAbs ((i : ℤ) - (j : ℤ)) : ℤ) : ℝ) = ((i : ℤ) - (j : ℤ) : ℝ) := by
              rw [Int.natAbs_of_nonneg hnn]
              push_cast
              rfl
            simpa using hcast
          rw [habs]; congr 1; ring
        · have habs : (Int.natAbs ((i : ℤ) - (j : ℤ)) : ℝ) = (j : ℝ) - (i : ℝ) := by
            have hnn : (0 : ℤ) ≤ (j : ℤ) - (i : ℤ) := by omega
            have hneg : Int.natAbs ((i : ℤ) - (j : ℤ)) = Int.natAbs ((j : ℤ) - (i : ℤ)) := by
              rw [← Int.natAbs_neg]; congr 1; ring
            have hcast : ((Int.natAbs ((j : ℤ) - (i : ℤ)) : ℤ) : ℝ) = ((j : ℤ) - (i : ℤ) : ℝ) := by
              rw [Int.natAbs_of_nonneg hnn]
              push_cast
              rfl
            rw [hneg]; simpa using hcast
          rw [habs, ← Real.cos_neg]; congr 1; ring
      rw [hsum_arg, hdif_arg]
      ring
    simp_rw [hdecomp]
    have hcont_ij : ∀ i j : Fin (K + 1),
        Continuous
          (fun t : ℝ => (a i * a j / 2) *
            (Real.cos (2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℕ) : ℝ) * t / W) *
                Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ) +
             Real.cos (2 * Real.pi * ((Int.natAbs ((i : ℤ) - (j : ℤ)) : ℕ) : ℝ) * t / W) *
                Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ))) := fun i j => by
      refine continuous_const.mul ?_
      exact ((Real.continuous_cos.comp ((continuous_const.mul continuous_id).div_const W)).mul
          (Real.continuous_cos.comp (((continuous_const.mul continuous_id).div_const T₀).add continuous_const))).add
        ((Real.continuous_cos.comp ((continuous_const.mul continuous_id).div_const W)).mul
          (Real.continuous_cos.comp (((continuous_const.mul continuous_id).div_const T₀).add continuous_const)))
    have hint_ij : ∀ i j : Fin (K + 1),
        IntervalIntegrable
          (fun t => (a i * a j / 2) *
            (Real.cos (2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℕ) : ℝ) * t / W) *
                Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ) +
             Real.cos (2 * Real.pi * ((Int.natAbs ((i : ℤ) - (j : ℤ)) : ℕ) : ℝ) * t / W) *
                Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ)))
          MeasureTheory.volume (-(W / 2)) (W / 2) := fun i j =>
      (hcont_ij i j).intervalIntegrable _ _
    rw [intervalIntegral.integral_finsetSum fun i _ =>
      (continuous_finsetSum Finset.univ fun j _ => hcont_ij i j).intervalIntegrable _ _]
    refine Finset.sum_eq_zero fun i _ => ?_
    rw [intervalIntegral.integral_finsetSum fun j _ => hint_ij i j]
    refine Finset.sum_eq_zero fun j _ => ?_
    rw [intervalIntegral.integral_const_mul]
    have hi1 : IntervalIntegrable
        (fun t => Real.cos (2 * Real.pi * (((i : ℕ) + (j : ℕ) : ℕ) : ℝ) * t / W) *
          Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ))
        MeasureTheory.volume (-(W / 2)) (W / 2) :=
      ((Real.continuous_cos.comp ((continuous_const.mul continuous_id).div_const W)).mul
        (Real.continuous_cos.comp (((continuous_const.mul continuous_id).div_const T₀).add continuous_const))).intervalIntegrable _ _
    have hi2 : IntervalIntegrable
        (fun t => Real.cos (2 * Real.pi * ((Int.natAbs ((i : ℤ) - (j : ℤ)) : ℕ) : ℝ) * t / W) *
          Real.cos (2 * Real.pi * (κ : ℝ) * t / T₀ + ψ))
        MeasureTheory.volume (-(W / 2)) (W / 2) :=
      ((Real.continuous_cos.comp ((continuous_const.mul continuous_id).div_const W)).mul
        (Real.continuous_cos.comp (((continuous_const.mul continuous_id).div_const T₀).add continuous_const))).intervalIntegrable _ _
    rw [intervalIntegral.integral_add hi1 hi2]
    have hm1 : (i : ℕ) + (j : ℕ) ≤ 2 * K := by omega
    have hm2 : Int.natAbs ((i : ℤ) - (j : ℤ)) ≤ 2 * K := by omega
    have hneg : -(W / 2) = -((N : ℝ) * T₀) / 2 := by dsimp only [W]; ring
    have hz1 := (raisedCosine_continuous_harmonic_orthogonality hN hm1 hκ hT₀ ψ).1
    have hz2 := (raisedCosine_continuous_harmonic_orthogonality hN hm2 hκ hT₀ ψ).1
    rw [hneg]
    dsimp only [W]
    rw [hz1, hz2, add_zero, mul_zero]
  -- Now expand `x(t)²` and integrate term by term.
  have hx_sq : ∀ t : ℝ,
      (raisedCosineWin K a W t) ^ 2 * (x t) ^ 2 =
        ∑ h₁ : Fin H, ∑ h₂ : Fin H,
          (c h₁ * c h₂ / 2) *
            ((raisedCosineWin K a W t) ^ 2 *
              Real.cos (2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t / T₀ +
                (φ h₁ + φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t₀ / T₀)) +
             (raisedCosineWin K a W t) ^ 2 *
              Real.cos (2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t / T₀ +
                (φ h₁ - φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t₀ / T₀))) := by
    intro t
    dsimp only [x]
    have hxsq_only :
        (∑ h : Fin H, c h * Real.cos (2 * Real.pi * (k h : ℝ) * (t - t₀) / T₀ + φ h)) ^ 2 =
        ∑ h₁ : Fin H, ∑ h₂ : Fin H,
          (c h₁ * Real.cos (2 * Real.pi * (k h₁ : ℝ) * (t - t₀) / T₀ + φ h₁)) *
          (c h₂ * Real.cos (2 * Real.pi * (k h₂ : ℝ) * (t - t₀) / T₀ + φ h₂)) := by
      rw [sq, Finset.sum_mul]
      refine Finset.sum_congr rfl fun h₁ _ => Finset.mul_sum _ _ _
    rw [hxsq_only, Finset.mul_sum]
    refine Finset.sum_congr rfl fun h₁ _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun h₂ _ => ?_
    have h1 : (raisedCosineWin K a W t) ^ 2 *
        (c h₁ * Real.cos (2 * Real.pi * (k h₁ : ℝ) * (t - t₀) / T₀ + φ h₁) *
          (c h₂ * Real.cos (2 * Real.pi * (k h₂ : ℝ) * (t - t₀) / T₀ + φ h₂))) =
        (c h₁ * c h₂) * ((raisedCosineWin K a W t) ^ 2 *
          (Real.cos (2 * Real.pi * (k h₁ : ℝ) * (t - t₀) / T₀ + φ h₁) *
           Real.cos (2 * Real.pi * (k h₂ : ℝ) * (t - t₀) / T₀ + φ h₂))) := by ring
    rw [h1, cos_mul_cos_eq]
    have ha : (2 * Real.pi * (k h₁ : ℝ) * (t - t₀) / T₀ + φ h₁) +
        (2 * Real.pi * (k h₂ : ℝ) * (t - t₀) / T₀ + φ h₂) =
        2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t / T₀ +
          (φ h₁ + φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t₀ / T₀) := by
      push_cast; ring
    have hb : (2 * Real.pi * (k h₁ : ℝ) * (t - t₀) / T₀ + φ h₁) -
        (2 * Real.pi * (k h₂ : ℝ) * (t - t₀) / T₀ + φ h₂) =
        2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t / T₀ +
          (φ h₁ - φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t₀ / T₀) := by
      push_cast; ring
    rw [ha, hb]
    ring
  have hcont_w : Continuous (raisedCosineWin K a W) := by
    unfold raisedCosineWin
    exact continuous_finsetSum Finset.univ fun j _ =>
      continuous_const.mul (Real.continuous_cos.comp ((continuous_const.mul continuous_id).div_const W))
  have hcont_hh : ∀ h₁ h₂ : Fin H,
      Continuous
        (fun t : ℝ => (c h₁ * c h₂ / 2) *
          ((raisedCosineWin K a W t) ^ 2 *
            Real.cos (2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t / T₀ +
              (φ h₁ + φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t₀ / T₀)) +
           (raisedCosineWin K a W t) ^ 2 *
            Real.cos (2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t / T₀ +
              (φ h₁ - φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t₀ / T₀)))) :=
    fun h₁ h₂ =>
      continuous_const.mul
        (((hcont_w.pow 2).mul (Real.continuous_cos.comp (((continuous_const.mul continuous_id).div_const T₀).add continuous_const))).add
         ((hcont_w.pow 2).mul (Real.continuous_cos.comp (((continuous_const.mul continuous_id).div_const T₀).add continuous_const))))
  have hint_hh : ∀ h₁ h₂ : Fin H,
      IntervalIntegrable
        (fun t => (c h₁ * c h₂ / 2) *
          ((raisedCosineWin K a W t) ^ 2 *
            Real.cos (2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t / T₀ +
              (φ h₁ + φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t₀ / T₀)) +
           (raisedCosineWin K a W t) ^ 2 *
            Real.cos (2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t / T₀ +
              (φ h₁ - φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t₀ / T₀))))
        MeasureTheory.volume (-(W / 2)) (W / 2) := fun h₁ h₂ =>
    (hcont_hh h₁ h₂).intervalIntegrable _ _
  simp_rw [hx_sq]
  rw [intervalIntegral.integral_finsetSum fun h₁ _ =>
    (continuous_finsetSum Finset.univ fun h₂ _ => hcont_hh h₁ h₂).intervalIntegrable _ _]
  have heval : ∀ h₁ : Fin H,
      (∫ t in (-(W / 2))..(W / 2), ∑ h₂ : Fin H,
        (c h₁ * c h₂ / 2) *
          ((raisedCosineWin K a W t) ^ 2 *
            Real.cos (2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t / T₀ +
              (φ h₁ + φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t₀ / T₀)) +
           (raisedCosineWin K a W t) ^ 2 *
            Real.cos (2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t / T₀ +
              (φ h₁ - φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t₀ / T₀)))) =
      ((1 / 2 : ℝ) * ∫ t in (-(W / 2))..(W / 2), (raisedCosineWin K a W t) ^ 2) * (c h₁) ^ 2 := by
    intro h₁
    rw [intervalIntegral.integral_finsetSum fun h₂ _ => hint_hh h₁ h₂]
    have hpair : ∀ h₂ : Fin H,
        (∫ t in (-(W / 2))..(W / 2),
          (c h₁ * c h₂ / 2) *
            ((raisedCosineWin K a W t) ^ 2 *
              Real.cos (2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t / T₀ +
                (φ h₁ + φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t₀ / T₀)) +
             (raisedCosineWin K a W t) ^ 2 *
              Real.cos (2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t / T₀ +
                (φ h₁ - φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t₀ / T₀)))) =
        if h₁ = h₂ then
          ((1 / 2 : ℝ) * ∫ t in (-(W / 2))..(W / 2), (raisedCosineWin K a W t) ^ 2) * (c h₁) ^ 2
        else 0 := by
      intro h₂
      rw [intervalIntegral.integral_const_mul]
      have hi1 : IntervalIntegrable
          (fun t => (raisedCosineWin K a W t) ^ 2 *
            Real.cos (2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t / T₀ +
              (φ h₁ + φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t₀ / T₀)))
          MeasureTheory.volume (-(W / 2)) (W / 2) :=
        ((hcont_w.pow 2).mul (Real.continuous_cos.comp (((continuous_const.mul continuous_id).div_const T₀).add continuous_const))).intervalIntegrable _ _
      have hi2 : IntervalIntegrable
          (fun t => (raisedCosineWin K a W t) ^ 2 *
            Real.cos (2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t / T₀ +
              (φ h₁ - φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t₀ / T₀)))
          MeasureTheory.volume (-(W / 2)) (W / 2) :=
        ((hcont_w.pow 2).mul (Real.continuous_cos.comp (((continuous_const.mul continuous_id).div_const T₀).add continuous_const))).intervalIntegrable _ _
      rw [intervalIntegral.integral_add hi1 hi2]
      have hsum_nz : ((k h₁ : ℤ) + (k h₂ : ℤ)) ≠ 0 := by
        have := hk_pos h₁; have := hk_pos h₂; omega
      have h1_zero :
          ∫ x in (-(W / 2))..(W / 2), (raisedCosineWin K a W x) ^ 2 *
            Real.cos (2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * x / T₀ +
              (φ h₁ + φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * t₀ / T₀)) = 0 := by
        rw [← Int.cast_add]
        exact horth_w2 ((k h₁ : ℤ) + (k h₂ : ℤ)) hsum_nz _
      rw [h1_zero, zero_add]
      by_cases h12 : h₁ = h₂
      · subst h12
        simp only [sub_self, mul_zero, zero_mul, zero_div, add_zero,
          Real.cos_zero, mul_one, ↓reduceIte]
        ring
      · have hdif_nz : ((k h₁ : ℤ) - (k h₂ : ℤ)) ≠ 0 := by
          intro heq
          have hk_eq : k h₁ = k h₂ := by omega
          exact h12 (hk_inj hk_eq)
        have h2_zero :
            ∫ x in (-(W / 2))..(W / 2), (raisedCosineWin K a W x) ^ 2 *
              Real.cos (2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * x / T₀ +
                (φ h₁ - φ h₂ - 2 * Real.pi * (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * t₀ / T₀)) = 0 := by
          rw [← Int.cast_sub]
          exact horth_w2 ((k h₁ : ℤ) - (k h₂ : ℤ)) hdif_nz _
        rw [h2_zero, mul_zero]
        simp [h12]
    simp_rw [hpair]
    simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
  simp_rw [heval, ← Finset.mul_sum]

/-- **Necessity of `N > 2K`: Hann Period-2 Ripple Witness (`K = 1, N = 2`).**
At `N = 2 = 2K`, the Hann squared lattice sum shifts by `1/2 ≠ 0` between `t₀ = 0` and `t₀ = T₀/2`. -/
theorem hann_period2_ripple_witness {T₀ : ℝ} (hT₀ : 0 < T₀) :
    (∑ r : Fin 2, (hannWin (2 * T₀) (0 + (r : ℝ) * T₀)) ^ 2) = 1 ∧
    (∑ r : Fin 2, (hannWin (2 * T₀) (T₀ / 2 + (r : ℝ) * T₀)) ^ 2) = 1 / 2 ∧
    (∑ r : Fin 2, (hannWin (2 * T₀) (0 + (r : ℝ) * T₀)) ^ 2) ≠
      (∑ r : Fin 2, (hannWin (2 * T₀) (T₀ / 2 + (r : ℝ) * T₀)) ^ 2) := by
  have hT₀_ne : T₀ ≠ 0 := ne_of_gt hT₀
  have hhw : ∀ t : ℝ, hannWin (2 * T₀) t = (1 / 2 : ℝ) + (1 / 2 : ℝ) * Real.cos (2 * Real.pi * t / (2 * T₀)) := by
    intro t
    unfold hannWin raisedCosineWin
    rw [Fin.sum_univ_two]
    simp
  have h0 : ∑ r : Fin 2, (hannWin (2 * T₀) (0 + (r : ℝ) * T₀)) ^ 2 = 1 := by
    rw [Fin.sum_univ_two, hhw, hhw]
    simp only [Fin.isValue, Fin.val_zero, Fin.val_one, Nat.cast_zero, Nat.cast_one,
      zero_mul, add_zero, zero_add, one_mul, mul_zero, zero_div, Real.cos_zero]
    have hpi : 2 * Real.pi * T₀ / (2 * T₀) = Real.pi := by field_simp [hT₀_ne]
    rw [hpi, Real.cos_pi]
    norm_num
  have hhalf : ∑ r : Fin 2, (hannWin (2 * T₀) (T₀ / 2 + (r : ℝ) * T₀)) ^ 2 = 1 / 2 := by
    rw [Fin.sum_univ_two, hhw, hhw]
    simp only [Fin.isValue, Fin.val_zero, Fin.val_one, Nat.cast_zero, Nat.cast_one,
      zero_mul, add_zero, one_mul]
    have h1 : 2 * Real.pi * (T₀ / 2) / (2 * T₀) = Real.pi / 2 := by field_simp [hT₀_ne]
    have h2 : 2 * Real.pi * (T₀ / 2 + T₀) / (2 * T₀) = 3 * Real.pi / 2 := by field_simp [hT₀_ne]; ring
    have hcos3 : Real.cos (3 * Real.pi / 2) = 0 := by
      have : 3 * Real.pi / 2 = Real.pi / 2 + Real.pi := by ring
      rw [this, Real.cos_add_pi, Real.cos_pi_div_two, neg_zero]
    rw [h1, h2, Real.cos_pi_div_two, hcos3]
    norm_num
  exact ⟨h0, hhalf, by rw [h0, hhalf]; norm_num⟩

/-- **Necessity of `N > 2K`: Blackman Period-4 Ripple Witness (`K = 2, N = 4`).**
At `N = 4 = 2K`, the 3-term Blackman squared lattice sum equals `1539 / 1250` at `t₀ = 0` versus
`1507 / 1250` at `t₀ = T₀ / 2`, producing exact pulse-phase ripple `16 / 625 ≠ 0`. -/
theorem blackman_period4_ripple_witness {T₀ : ℝ} (hT₀ : 0 < T₀) :
    (∑ r : Fin 4, (blackmanWin (4 * T₀) (0 + (r : ℝ) * T₀)) ^ 2) = 1539 / 1250 ∧
    (∑ r : Fin 4, (blackmanWin (4 * T₀) (T₀ / 2 + (r : ℝ) * T₀)) ^ 2) = 1507 / 1250 ∧
    (∑ r : Fin 4, (blackmanWin (4 * T₀) (0 + (r : ℝ) * T₀)) ^ 2) -
      (∑ r : Fin 4, (blackmanWin (4 * T₀) (T₀ / 2 + (r : ℝ) * T₀)) ^ 2) = 16 / 625 ∧
    (∑ r : Fin 4, (blackmanWin (4 * T₀) (0 + (r : ℝ) * T₀)) ^ 2) ≠
      (∑ r : Fin 4, (blackmanWin (4 * T₀) (T₀ / 2 + (r : ℝ) * T₀)) ^ 2) := by
  have hT₀_ne : T₀ ≠ 0 := ne_of_gt hT₀
  have hbw : ∀ t : ℝ, blackmanWin (4 * T₀) t =
      (21 / 50 : ℝ) + (1 / 2 : ℝ) * Real.cos (2 * Real.pi * t / (4 * T₀)) +
        (2 / 25 : ℝ) * Real.cos (4 * Real.pi * t / (4 * T₀)) := by
    intro t
    unfold blackmanWin raisedCosineWin
    rw [Fin.sum_univ_three]
    simp only [Fin.isValue, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Fin.val_zero, Fin.val_one, Fin.val_two, Nat.cast_zero, Nat.cast_one, Nat.cast_ofNat,
      mul_zero, zero_mul, zero_div, Real.cos_zero, mul_one]
    have harg : 2 * Real.pi * 2 * t / (4 * T₀) = 4 * Real.pi * t / (4 * T₀) := by ring
    rw [harg]
    rfl
  have hcos3 : Real.cos (3 * Real.pi / 2) = 0 := by
    have : 3 * Real.pi / 2 = Real.pi / 2 + Real.pi := by ring
    rw [this, Real.cos_add_pi, Real.cos_pi_div_two, neg_zero]
  have hcos3pi : Real.cos (3 * Real.pi) = -1 := by
    have : 3 * Real.pi = Real.pi + 2 * Real.pi := by ring
    rw [this, Real.cos_add_two_pi, Real.cos_pi]
  have hval3 : ((3 : Fin 4) : ℕ) = 3 := rfl
  have h0 : ∑ r : Fin 4, (blackmanWin (4 * T₀) (0 + (r : ℝ) * T₀)) ^ 2 = 1539 / 1250 := by
    rw [Fin.sum_univ_four, hbw, hbw, hbw, hbw]
    simp only [Fin.isValue, Fin.val_zero, Fin.val_one, Fin.val_two, hval3,
      Nat.cast_zero, Nat.cast_one, Nat.cast_ofNat, zero_mul, add_zero, zero_add, one_mul,
      mul_zero, zero_div, Real.cos_zero]
    have ha1 : 2 * Real.pi * T₀ / (4 * T₀) = Real.pi / 2 := by field_simp [hT₀_ne]; ring
    have ha2 : 4 * Real.pi * T₀ / (4 * T₀) = Real.pi := by field_simp [hT₀_ne]
    have ha3 : 2 * Real.pi * (2 * T₀) / (4 * T₀) = Real.pi := by field_simp [hT₀_ne]; ring
    have ha4 : 4 * Real.pi * (2 * T₀) / (4 * T₀) = 2 * Real.pi := by field_simp [hT₀_ne]
    have ha5 : 2 * Real.pi * (3 * T₀) / (4 * T₀) = 3 * Real.pi / 2 := by field_simp [hT₀_ne]; ring
    have ha6 : 4 * Real.pi * (3 * T₀) / (4 * T₀) = 3 * Real.pi := by field_simp [hT₀_ne]
    rw [ha1, ha2, ha3, ha4, ha5, ha6, Real.cos_pi_div_two, Real.cos_pi, Real.cos_two_pi,
        hcos3, hcos3pi]
    norm_num
  have hhalf : ∑ r : Fin 4, (blackmanWin (4 * T₀) (T₀ / 2 + (r : ℝ) * T₀)) ^ 2 = 1507 / 1250 := by
    rw [Fin.sum_univ_four, hbw, hbw, hbw, hbw]
    simp only [Fin.isValue, Fin.val_zero, Fin.val_one, Fin.val_two, hval3,
      Nat.cast_zero, Nat.cast_one, Nat.cast_ofNat, zero_mul, add_zero, one_mul]
    have hb01 : 2 * Real.pi * (T₀ / 2) / (4 * T₀) = Real.pi / 4 := by field_simp [hT₀_ne]
    have hb02 : 4 * Real.pi * (T₀ / 2) / (4 * T₀) = Real.pi / 2 := by field_simp [hT₀_ne]
    have hb11 : 2 * Real.pi * (T₀ / 2 + T₀) / (4 * T₀) = 3 * Real.pi / 4 := by field_simp [hT₀_ne]; ring
    have hb12 : 4 * Real.pi * (T₀ / 2 + T₀) / (4 * T₀) = 3 * Real.pi / 2 := by field_simp [hT₀_ne]; ring
    have hb21 : 2 * Real.pi * (T₀ / 2 + 2 * T₀) / (4 * T₀) = 5 * Real.pi / 4 := by field_simp [hT₀_ne]; ring
    have hb22 : 4 * Real.pi * (T₀ / 2 + 2 * T₀) / (4 * T₀) = 5 * Real.pi / 2 := by field_simp [hT₀_ne]; ring
    have hb31 : 2 * Real.pi * (T₀ / 2 + 3 * T₀) / (4 * T₀) = 7 * Real.pi / 4 := by field_simp [hT₀_ne]; ring
    have hb32 : 4 * Real.pi * (T₀ / 2 + 3 * T₀) / (4 * T₀) = 7 * Real.pi / 2 := by field_simp [hT₀_ne]; ring
    have hc34 : Real.cos (3 * Real.pi / 4) = -(Real.sqrt 2 / 2) := by
      have : 3 * Real.pi / 4 = Real.pi - Real.pi / 4 := by ring
      rw [this, Real.cos_pi_sub, Real.cos_pi_div_four]
    have hc54 : Real.cos (5 * Real.pi / 4) = -(Real.sqrt 2 / 2) := by
      have : 5 * Real.pi / 4 = Real.pi / 4 + Real.pi := by ring
      rw [this, Real.cos_add_pi, Real.cos_pi_div_four]
    have hc74 : Real.cos (7 * Real.pi / 4) = Real.sqrt 2 / 2 := by
      have : 7 * Real.pi / 4 = 2 * Real.pi - Real.pi / 4 := by ring
      rw [this, Real.cos_two_pi_sub, Real.cos_pi_div_four]
    have hc52 : Real.cos (5 * Real.pi / 2) = 0 := by
      have : 5 * Real.pi / 2 = Real.pi / 2 + 2 * Real.pi := by ring
      rw [this, Real.cos_add_two_pi, Real.cos_pi_div_two]
    have hc72 : Real.cos (7 * Real.pi / 2) = 0 := by
      have : 7 * Real.pi / 2 = 3 * Real.pi / 2 + 2 * Real.pi := by ring
      rw [this, Real.cos_add_two_pi, hcos3]
    rw [hb01, hb02, hb11, hb12, hb21, hb22, hb31, hb32,
        Real.cos_pi_div_four, Real.cos_pi_div_two, hc34, hcos3, hc54, hc52, hc74, hc72]
    have hsq2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    nlinarith [hsq2]
  exact ⟨h0, hhalf, by rw [h0, hhalf]; norm_num, by rw [h0, hhalf]; norm_num⟩

/-- **Necessity of Integer Period Length: Non-Integer Hann `W = (7/2) T₀` Ripple Witness.**
At half-integer support `W = (7/2) T₀`, the fundamental harmonic does NOT integrate to zero against
`hannWin W t ^ 2`:
  `∫_{-W/2}^{W/2} hannWin W t ^ 2 * cos(2π t / T₀) dt = -8 T₀ / (495 π) ≠ 0`. -/
theorem hann_noninteger_period_ripple_witness {T₀ : ℝ} (hT₀ : 0 < T₀) :
    let W : ℝ := (7 / 2 : ℝ) * T₀
    (∫ t in (-(W / 2))..(W / 2), (hannWin W t) ^ 2 * Real.cos (2 * Real.pi * t / T₀)) =
      -(8 * T₀ / (495 * Real.pi)) ∧
    (∫ t in (-(W / 2))..(W / 2), (hannWin W t) ^ 2 * Real.cos (2 * Real.pi * t / T₀)) ≠ 0 := by
  intro W
  have hT₀_ne : T₀ ≠ 0 := ne_of_gt hT₀
  have hpi_ne : Real.pi ≠ 0 := Real.pi_ne_zero
  let ω₁ : ℝ := 2 * Real.pi / T₀
  let ω₂ : ℝ := 18 * Real.pi / (7 * T₀)
  let ω₃ : ℝ := 10 * Real.pi / (7 * T₀)
  let ω₄ : ℝ := 22 * Real.pi / (7 * T₀)
  let ω₅ : ℝ := 6 * Real.pi / (7 * T₀)
  have hpt : ∀ t : ℝ,
      (hannWin W t) ^ 2 * Real.cos (2 * Real.pi * t / T₀) =
        (3 / 8 : ℝ) * Real.cos (ω₁ * t + 0) +
        (1 / 4 : ℝ) * Real.cos (ω₂ * t + 0) +
        (1 / 4 : ℝ) * Real.cos (ω₃ * t + 0) +
        (1 / 16 : ℝ) * Real.cos (ω₄ * t + 0) +
        (1 / 16 : ℝ) * Real.cos (ω₅ * t + 0) := by
    intro t
    have hhann : hannWin W t = (1 / 2 : ℝ) + (1 / 2 : ℝ) * Real.cos (4 * Real.pi * t / (7 * T₀)) := by
      unfold hannWin raisedCosineWin
      rw [Fin.sum_univ_two]
      simp only [Fin.isValue, Matrix.cons_val_zero, Matrix.cons_val_one,
        Fin.val_zero, Fin.val_one, Nat.cast_zero, Nat.cast_one, mul_zero, zero_mul, zero_div,
        Real.cos_zero, mul_one]
      have harg : 2 * Real.pi * t / W = 4 * Real.pi * t / (7 * T₀) := by
        dsimp only [W]
        field_simp [hT₀_ne]
        ring
      rw [harg]
    rw [hhann]
    have hcos2 : Real.cos (4 * Real.pi * t / (7 * T₀)) ^ 2 =
        (1 + Real.cos (8 * Real.pi * t / (7 * T₀))) / 2 := by
      have h := Real.cos_two_mul (4 * Real.pi * t / (7 * T₀))
      have harg : 2 * (4 * Real.pi * t / (7 * T₀)) = 8 * Real.pi * t / (7 * T₀) := by ring
      rw [harg] at h
      linarith
    have hsq : ((1 / 2 : ℝ) + (1 / 2 : ℝ) * Real.cos (4 * Real.pi * t / (7 * T₀))) ^ 2 =
        (3 / 8 : ℝ) + (1 / 2 : ℝ) * Real.cos (4 * Real.pi * t / (7 * T₀)) +
          (1 / 8 : ℝ) * Real.cos (8 * Real.pi * t / (7 * T₀)) := by
      nlinarith [hcos2]
    rw [hsq]
    have hp1 : Real.cos (2 * Real.pi * t / T₀) * Real.cos (4 * Real.pi * t / (7 * T₀)) =
        (Real.cos (ω₂ * t + 0) + Real.cos (ω₃ * t + 0)) / 2 := by
      rw [cos_mul_cos_eq]
      have ha : 2 * Real.pi * t / T₀ + 4 * Real.pi * t / (7 * T₀) = ω₂ * t + 0 := by
        dsimp only [ω₂]; field_simp [hT₀_ne]; ring
      have hb : 2 * Real.pi * t / T₀ - 4 * Real.pi * t / (7 * T₀) = ω₃ * t + 0 := by
        dsimp only [ω₃]; field_simp [hT₀_ne]; ring
      rw [ha, hb]
    have hp2 : Real.cos (2 * Real.pi * t / T₀) * Real.cos (8 * Real.pi * t / (7 * T₀)) =
        (Real.cos (ω₄ * t + 0) + Real.cos (ω₅ * t + 0)) / 2 := by
      rw [cos_mul_cos_eq]
      have ha : 2 * Real.pi * t / T₀ + 8 * Real.pi * t / (7 * T₀) = ω₄ * t + 0 := by
        dsimp only [ω₄]; field_simp [hT₀_ne]; ring
      have hb : 2 * Real.pi * t / T₀ - 8 * Real.pi * t / (7 * T₀) = ω₅ * t + 0 := by
        dsimp only [ω₅]; field_simp [hT₀_ne]; ring
      rw [ha, hb]
    have h0 : 2 * Real.pi * t / T₀ = ω₁ * t + 0 := by dsimp only [ω₁]; ring
    calc ((3 / 8 : ℝ) + (1 / 2 : ℝ) * Real.cos (4 * Real.pi * t / (7 * T₀)) +
            (1 / 8 : ℝ) * Real.cos (8 * Real.pi * t / (7 * T₀))) * Real.cos (2 * Real.pi * t / T₀)
        = (3 / 8 : ℝ) * Real.cos (2 * Real.pi * t / T₀) +
          (1 / 2 : ℝ) * (Real.cos (2 * Real.pi * t / T₀) * Real.cos (4 * Real.pi * t / (7 * T₀))) +
          (1 / 8 : ℝ) * (Real.cos (2 * Real.pi * t / T₀) * Real.cos (8 * Real.pi * t / (7 * T₀))) := by ring
      _ = (3 / 8 : ℝ) * Real.cos (ω₁ * t + 0) +
          (1 / 4 : ℝ) * Real.cos (ω₂ * t + 0) +
          (1 / 4 : ℝ) * Real.cos (ω₃ * t + 0) +
          (1 / 16 : ℝ) * Real.cos (ω₄ * t + 0) +
          (1 / 16 : ℝ) * Real.cos (ω₅ * t + 0) := by rw [hp1, hp2, h0]; ring
  have hint_c : ∀ (c ω : ℝ), IntervalIntegrable (fun t => c * Real.cos (ω * t + 0))
      MeasureTheory.volume (-(W / 2)) (W / 2) := fun c ω =>
    (continuous_const.mul (Real.continuous_cos.comp
      ((continuous_const.mul continuous_id).add continuous_const))).intervalIntegrable _ _
  simp_rw [hpt]
  rw [intervalIntegral.integral_add
        (((hint_c _ _).add (hint_c _ _)).add (hint_c _ _) |>.add (hint_c _ _)) (hint_c _ _),
      intervalIntegral.integral_add
        (((hint_c _ _).add (hint_c _ _)).add (hint_c _ _)) (hint_c _ _),
      intervalIntegral.integral_add
        ((hint_c _ _).add (hint_c _ _)) (hint_c _ _),
      intervalIntegral.integral_add (hint_c _ _) (hint_c _ _)]
  simp_rw [intervalIntegral.integral_const_mul]
  have hω₁ : ω₁ ≠ 0 := div_ne_zero (mul_ne_zero two_ne_zero hpi_ne) hT₀_ne
  have hω₂ : ω₂ ≠ 0 := div_ne_zero (mul_ne_zero (by norm_num) hpi_ne) (mul_ne_zero (by norm_num) hT₀_ne)
  have hω₃ : ω₃ ≠ 0 := div_ne_zero (mul_ne_zero (by norm_num) hpi_ne) (mul_ne_zero (by norm_num) hT₀_ne)
  have hω₄ : ω₄ ≠ 0 := div_ne_zero (mul_ne_zero (by norm_num) hpi_ne) (mul_ne_zero (by norm_num) hT₀_ne)
  have hω₅ : ω₅ ≠ 0 := div_ne_zero (mul_ne_zero (by norm_num) hpi_ne) (mul_ne_zero (by norm_num) hT₀_ne)
  rw [integral_cos_symm_eq hω₁, integral_cos_symm_eq hω₂, integral_cos_symm_eq hω₃,
      integral_cos_symm_eq hω₄, integral_cos_symm_eq hω₅, Real.cos_zero]
  have hs3 : Real.sin (3 * Real.pi / 2) = -1 := by
    have : 3 * Real.pi / 2 = Real.pi / 2 + Real.pi := by ring
    rw [this, Real.sin_add_pi, Real.sin_pi_div_two]
  have hs5 : Real.sin (5 * Real.pi / 2) = 1 := by
    have : 5 * Real.pi / 2 = Real.pi / 2 + 2 * Real.pi := by ring
    rw [this, Real.sin_add_two_pi, Real.sin_pi_div_two]
  have hs7 : Real.sin (7 * Real.pi / 2) = -1 := by
    have : 7 * Real.pi / 2 = 3 * Real.pi / 2 + 2 * Real.pi := by ring
    rw [this, Real.sin_add_two_pi, hs3]
  have hs9 : Real.sin (9 * Real.pi / 2) = 1 := by
    have : 9 * Real.pi / 2 = 5 * Real.pi / 2 + 2 * Real.pi := by ring
    rw [this, Real.sin_add_two_pi, hs5]
  have hs11 : Real.sin (11 * Real.pi / 2) = -1 := by
    have : 11 * Real.pi / 2 = 7 * Real.pi / 2 + 2 * Real.pi := by ring
    rw [this, Real.sin_add_two_pi, hs7]
  have ha1 : ω₁ * (W / 2) = 7 * Real.pi / 2 := by dsimp only [ω₁, W]; field_simp [hT₀_ne]
  have ha2 : ω₂ * (W / 2) = 9 * Real.pi / 2 := by dsimp only [ω₂, W]; field_simp [hT₀_ne]; ring
  have ha3 : ω₃ * (W / 2) = 5 * Real.pi / 2 := by dsimp only [ω₃, W]; field_simp [hT₀_ne]; ring
  have ha4 : ω₄ * (W / 2) = 11 * Real.pi / 2 := by dsimp only [ω₄, W]; field_simp [hT₀_ne]; ring
  have ha5 : ω₅ * (W / 2) = 3 * Real.pi / 2 := by dsimp only [ω₅, W]; field_simp [hT₀_ne]; ring
  rw [ha1, ha2, ha3, ha4, ha5, hs7, hs9, hs5, hs11, hs3]
  have hval :
      (3 / 8 : ℝ) * (2 * 1 * -1 / ω₁) + (1 / 4 : ℝ) * (2 * 1 * 1 / ω₂) +
      (1 / 4 : ℝ) * (2 * 1 * 1 / ω₃) + (1 / 16 : ℝ) * (2 * 1 * -1 / ω₄) +
      (1 / 16 : ℝ) * (2 * 1 * -1 / ω₅) = -(8 * T₀ / (495 * Real.pi)) := by
    dsimp only [ω₁, ω₂, ω₃, ω₄, ω₅]
    field_simp [hT₀_ne, hpi_ne]
    ring
  refine ⟨hval, ?_⟩
  rw [hval]
  exact neg_ne_zero.mpr (div_ne_zero (mul_ne_zero (by norm_num) hT₀_ne) (mul_ne_zero (by norm_num) hpi_ne))

end RaisedCosineWindows

/-! ## 2. Pitch-Glide Rigid-Shift Dephasing (`1 / F₀²` Law) vs. Glottal-Phase Periodicity -/

section PitchGlideDephasing

/-- Linear pitch-glide cumulative phase `Φ(t) = 2π f₀ (t + (r/2) t²)` with instantaneous pitch
`F₀(t) = f₀ (1 + r t)`. -/
noncomputable def chirpPhase (f₀ r t : ℝ) : ℝ :=
  2 * Real.pi * f₀ * (t + r / 2 * t ^ 2)

/-- Peak rigid-shift phase error on `[-1/f₀, 1/f₀]` for harmonic frequency `f_k`, relative glide
rate `r`, and fundamental `f₀`: `2π f_k |r| / f₀²`. -/
noncomputable def peakRigidDephasing (f_k r f₀ : ℝ) : ℝ :=
  2 * Real.pi * f_k * |r| / f₀ ^ 2

/-- **Exact Linear-Chirp Rigid-Shift Phase-Difference Identity.**
Shifting a linear chirp by `Δ` produces a constant phase offset plus a linear time-varying phase
drift `(2π f₀ r Δ) * t`:
  `Φ(t + Δ) - Φ(t) = 2π f₀ Δ + π f₀ r Δ² + (2π f₀ r Δ) * t`. -/
theorem linearChirp_phase_diff_eq (f₀ r Δ t : ℝ) :
    chirpPhase f₀ r (t + Δ) - chirpPhase f₀ r t =
      2 * Real.pi * f₀ * Δ + Real.pi * f₀ * r * Δ ^ 2 + (2 * Real.pi * f₀ * r * Δ) * t := by
  unfold chirpPhase
  ring

/-- **Harmonic One-Period Drift Rate and Peak Dephasing on `[-1/f₀, 1/f₀]`.**
At `Δ = 1 / f₀` (`f₀ > 0`) and harmonic `k` (`f_k = k * f₀ ≥ 0`), the linear phase drift rate of
`k (Φ(t + 1/f₀) - Φ(t))` is `2π f_k (r / f₀)`, and its peak magnitude on `[-1/f₀, 1/f₀]` equals
`2π f_k |r| / f₀²` (attained at `t = ±1 / f₀`). -/
theorem linearChirp_harmonic_peak_dephasing {f₀ k : ℝ} (hf₀ : 0 < f₀) (hk : 0 ≤ k) (r : ℝ) :
    let f_k := k * f₀
    (∀ t : ℝ, k * (chirpPhase f₀ r (t + 1 / f₀) - chirpPhase f₀ r t) =
      2 * Real.pi * k + Real.pi * k * r / f₀ + (2 * Real.pi * f_k * (r / f₀)) * t) ∧
    (∀ t ∈ Set.Icc (-(1 / f₀)) (1 / f₀),
      |(2 * Real.pi * f_k * (r / f₀)) * t| ≤ peakRigidDephasing f_k r f₀) ∧
    |(2 * Real.pi * f_k * (r / f₀)) * (1 / f₀)| = peakRigidDephasing f_k r f₀ := by
  intro f_k
  have hf₀_ne : f₀ ≠ 0 := ne_of_gt hf₀
  have hfk_nn : 0 ≤ f_k := mul_nonneg hk (le_of_lt hf₀)
  have hdiff : ∀ t : ℝ, k * (chirpPhase f₀ r (t + 1 / f₀) - chirpPhase f₀ r t) =
      2 * Real.pi * k + Real.pi * k * r / f₀ + (2 * Real.pi * f_k * (r / f₀)) * t := by
    intro t
    rw [linearChirp_phase_diff_eq]
    dsimp only [f_k]
    field_simp [hf₀_ne]
  have hpeak : |(2 * Real.pi * f_k * (r / f₀)) * (1 / f₀)| = peakRigidDephasing f_k r f₀ := by
    unfold peakRigidDephasing
    have hrearr : (2 * Real.pi * f_k * (r / f₀)) * (1 / f₀) = (2 * Real.pi * f_k / f₀ ^ 2) * r := by
      field_simp [hf₀_ne]
    rw [hrearr, abs_mul, abs_of_nonneg (by positivity)]
    ring
  have hbound : ∀ t ∈ Set.Icc (-(1 / f₀)) (1 / f₀),
      |(2 * Real.pi * f_k * (r / f₀)) * t| ≤ peakRigidDephasing f_k r f₀ := by
    intro t ht
    rw [← hpeak, abs_mul (2 * Real.pi * f_k * (r / f₀)) t,
        abs_mul (2 * Real.pi * f_k * (r / f₀)) (1 / f₀)]
    have ht_abs : |t| ≤ |1 / f₀| := by
      rw [abs_of_pos (div_pos one_pos hf₀), abs_le]
      exact ht
    exact mul_le_mul_of_nonneg_left ht_abs (abs_nonneg _)
  exact ⟨hdiff, hbound, hpeak⟩

/-- **Octave Fourfold Rigid-Shift Dephasing Law (`1 / F₀²` Scaling at Fixed Relative Glide).**
Halving fundamental pitch `f₀ ↦ f₀ / 2` at fixed harmonic frequency `f_k` and fixed relative glide
rate `r = Ḟ₀ / f₀` multiplies peak rigid-shift dephasing by EXACTLY `4`. -/
theorem rigidShift_dephasing_octave_fourfold {f₀ : ℝ} (hf₀ : f₀ ≠ 0) (f_k r : ℝ) :
    peakRigidDephasing f_k r (f₀ / 2) = 4 * peakRigidDephasing f_k r f₀ := by
  unfold peakRigidDephasing
  field_simp [hf₀]
  ring

/-- **Octave Eightfold Rigid-Shift Dephasing Law (`1 / F₀³` Scaling at Fixed Absolute Hz/s Glide).**
At fixed harmonic frequency `f_k` and fixed absolute pitch slope `a = Ḟ₀ = r * f₀` (Hz/s, so
`r = a / f₀`), peak one-period rigid-shift dephasing on `[-1/f₀, 1/f₀]` equals
`2π f_k |a| / f₀³` and **octuples (`8×`)** when fundamental pitch is halved (`f₀ ↦ f₀ / 2`). -/
theorem rigidShift_dephasing_abs_slope_eightfold {f₀ : ℝ} (hf₀ : 0 < f₀) (f_k a : ℝ) :
    peakRigidDephasing f_k (a / f₀) f₀ = 2 * Real.pi * f_k * |a| / f₀ ^ 3 ∧
    peakRigidDephasing f_k (a / (f₀ / 2)) (f₀ / 2) = 8 * peakRigidDephasing f_k (a / f₀) f₀ := by
  have hf₀_ne : f₀ ≠ 0 := ne_of_gt hf₀
  have hf₂_pos : 0 < f₀ / 2 := half_pos hf₀
  unfold peakRigidDephasing
  rw [abs_div, abs_of_pos hf₀, abs_div, abs_of_pos hf₂_pos]
  constructor
  · field_simp [hf₀_ne]
  · field_simp [hf₀_ne]
    ring

/-- **Exact Uniform-Window Rigid-Shift Chirp Mismatch Energy.**
For any half-window `L > 0`, nonzero drift rate `α ≠ 0`, and constant phase alignment `γ ∈ ℝ`:
  `(1 / (2L)) ∫_{-L}^L (1 - cos(α t + γ)) dt = 1 - cos γ · (sin(α L) / (α L))`. -/
theorem rigidShift_chirp_mismatch_eq {L α : ℝ} (hL : 0 < L) (hα : α ≠ 0) (γ : ℝ) :
    (1 / (2 * L)) * ∫ t in (-L)..L, (1 - Real.cos (α * t + γ)) =
      1 - Real.cos γ * (Real.sin (α * L) / (α * L)) := by
  have hL_ne : L ≠ 0 := ne_of_gt hL
  have hcont : IntervalIntegrable (fun t => Real.cos (α * t + γ)) MeasureTheory.volume (-L) L :=
    (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).intervalIntegrable _ _
  rw [intervalIntegral.integral_sub intervalIntegrable_const hcont,
      intervalIntegral.integral_const, smul_eq_mul, integral_cos_symm_eq hα L γ]
  field_simp [hL_ne, hα]
  ring

/-- **Universal Lower Bound on Uniform-Window Rigid-Shift Chirp Mismatch Over All Constant Alignments `γ`.** -/
theorem rigidShift_chirp_mismatch_lower_bound {L α : ℝ} (hL : 0 < L) (hα : α ≠ 0) (γ : ℝ) :
    1 - |Real.sin (α * L) / (α * L)| ≤
      (1 / (2 * L)) * ∫ t in (-L)..L, (1 - Real.cos (α * t + γ)) := by
  rw [rigidShift_chirp_mismatch_eq hL hα γ]
  have h1 : Real.cos γ * (Real.sin (α * L) / (α * L)) ≤ |Real.sin (α * L) / (α * L)| := by
    calc Real.cos γ * (Real.sin (α * L) / (α * L))
        ≤ |Real.cos γ * (Real.sin (α * L) / (α * L))| := le_abs_self _
      _ = |Real.cos γ| * |Real.sin (α * L) / (α * L)| := abs_mul _ _
      _ ≤ 1 * |Real.sin (α * L) / (α * L)| :=
          mul_le_mul_of_nonneg_right (Real.abs_cos_le_one γ) (abs_nonneg _)
      _ = |Real.sin (α * L) / (α * L)| := one_mul _
  linarith

/-- **Complete Uniform-Window Rigid-Shift Cancellation Breakdown at `α L = π`.**
For the uniform average on `[-L, L]`, when linear phase drift reaches `α L = π`, the mismatch
equals `1` for EVERY constant phase alignment `γ ∈ ℝ`. (Compare `rigidShift_hannSq_mismatch_at_pi`
and `rigidShift_hannSq_complete_destruction_at_three_pi` for the Hann²-weighted BAP estimator,
which reaches `1/3` at `α L = π` and `1` at `α L = 3π`.) -/
theorem rigidShift_chirp_complete_destruction {L α : ℝ} (hL : 0 < L) (hαL : α * L = Real.pi)
    (γ : ℝ) :
    (1 / (2 * L)) * ∫ t in (-L)..L, (1 - Real.cos (α * t + γ)) = 1 := by
  have hα : α ≠ 0 := by
    intro h0; rw [h0, zero_mul] at hαL; exact Real.pi_ne_zero hαL.symm
  rw [rigidShift_chirp_mismatch_eq hL hα γ, hαL, Real.sin_pi, zero_div, mul_zero, sub_zero]

/-- Helper: exact integral of squared Hann window `((1 + cos(π t / L)) / 2)²` on `[-L, L]`. -/
private lemma hannSq_symm_integral_eq {L : ℝ} (hL : 0 < L) :
    ∫ t in (-L)..L, ((1 + Real.cos (Real.pi * t / L)) / 2) ^ 2 = (3 / 4 : ℝ) * L := by
  have hL_ne : L ≠ 0 := ne_of_gt hL
  have hpt : ∀ t : ℝ,
      ((1 + Real.cos (Real.pi * t / L)) / 2) ^ 2 =
        (3 / 8 : ℝ) + (1 / 2 : ℝ) * Real.cos ((Real.pi / L) * t + 0) +
          (1 / 8 : ℝ) * Real.cos ((2 * Real.pi / L) * t + 0) := by
    intro t
    have hcos2 : Real.cos (Real.pi * t / L) ^ 2 = (1 + Real.cos (2 * Real.pi * t / L)) / 2 := by
      have h := Real.cos_two_mul (Real.pi * t / L)
      have harg : 2 * (Real.pi * t / L) = 2 * Real.pi * t / L := by ring
      rw [harg] at h
      linarith
    have ha1 : (Real.pi / L) * t + 0 = Real.pi * t / L := by ring
    have ha2 : (2 * Real.pi / L) * t + 0 = 2 * Real.pi * t / L := by ring
    rw [ha1, ha2]
    nlinarith [hcos2]
  simp_rw [hpt]
  have hi_c : IntervalIntegrable (fun _ : ℝ => (3 / 8 : ℝ)) MeasureTheory.volume (-L) L :=
    intervalIntegrable_const
  have hi1 : IntervalIntegrable (fun t : ℝ => (1 / 2 : ℝ) * Real.cos ((Real.pi / L) * t + 0))
      MeasureTheory.volume (-L) L :=
    (continuous_const.mul (Real.continuous_cos.comp
      ((continuous_const.mul continuous_id).add continuous_const))).intervalIntegrable _ _
  have hi2 : IntervalIntegrable (fun t : ℝ => (1 / 8 : ℝ) * Real.cos ((2 * Real.pi / L) * t + 0))
      MeasureTheory.volume (-L) L :=
    (continuous_const.mul (Real.continuous_cos.comp
      ((continuous_const.mul continuous_id).add continuous_const))).intervalIntegrable _ _
  rw [intervalIntegral.integral_add (hi_c.add hi1) hi2,
      intervalIntegral.integral_add hi_c hi1,
      intervalIntegral.integral_const, smul_eq_mul,
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
  have hω1 : Real.pi / L ≠ 0 := div_ne_zero Real.pi_ne_zero hL_ne
  have hω2 : 2 * Real.pi / L ≠ 0 := div_ne_zero (mul_ne_zero two_ne_zero Real.pi_ne_zero) hL_ne
  have hz1 : ∫ t in (-L)..L, Real.cos ((Real.pi / L) * t + 0) = 0 :=
    integral_cos_symm_eq_zero_of_int_pi hω1 (n := 1) (by push_cast; field_simp [hL_ne]) 0
  have hz2 : ∫ t in (-L)..L, Real.cos ((2 * Real.pi / L) * t + 0) = 0 :=
    integral_cos_symm_eq_zero_of_int_pi hω2 (n := 2) (by push_cast; field_simp [hL_ne]) 0
  rw [hz1, hz2]
  ring

/-- Helper: Fourier expansion of `((1 + cos(π t / L)) / 2)² * cos(α t + γ)`. -/
private lemma hannSq_mul_cos_decomp (L α γ t : ℝ) :
    ((1 + Real.cos (Real.pi * t / L)) / 2) ^ 2 * Real.cos (α * t + γ) =
      (3 / 8 : ℝ) * Real.cos (α * t + γ) +
      (1 / 4 : ℝ) * Real.cos ((α + Real.pi / L) * t + γ) +
      (1 / 4 : ℝ) * Real.cos ((α - Real.pi / L) * t + γ) +
      (1 / 16 : ℝ) * Real.cos ((α + 2 * Real.pi / L) * t + γ) +
      (1 / 16 : ℝ) * Real.cos ((α - 2 * Real.pi / L) * t + γ) := by
  have hcos2 : Real.cos (Real.pi * t / L) ^ 2 = (1 + Real.cos (2 * Real.pi * t / L)) / 2 := by
    have h := Real.cos_two_mul (Real.pi * t / L)
    have harg : 2 * (Real.pi * t / L) = 2 * Real.pi * t / L := by ring
    rw [harg] at h
    linarith
  have hsq : ((1 + Real.cos (Real.pi * t / L)) / 2) ^ 2 =
      (3 / 8 : ℝ) + (1 / 2 : ℝ) * Real.cos (Real.pi * t / L) +
        (1 / 8 : ℝ) * Real.cos (2 * Real.pi * t / L) := by
    nlinarith [hcos2]
  rw [hsq]
  have hp1 : Real.cos (α * t + γ) * Real.cos (Real.pi * t / L) =
      (Real.cos ((α + Real.pi / L) * t + γ) + Real.cos ((α - Real.pi / L) * t + γ)) / 2 := by
    rw [cos_mul_cos_eq]
    have ha : α * t + γ + Real.pi * t / L = (α + Real.pi / L) * t + γ := by ring
    have hb : α * t + γ - Real.pi * t / L = (α - Real.pi / L) * t + γ := by ring
    rw [ha, hb]
  have hp2 : Real.cos (α * t + γ) * Real.cos (2 * Real.pi * t / L) =
      (Real.cos ((α + 2 * Real.pi / L) * t + γ) + Real.cos ((α - 2 * Real.pi / L) * t + γ)) / 2 := by
    rw [cos_mul_cos_eq]
    have ha : α * t + γ + 2 * Real.pi * t / L = (α + 2 * Real.pi / L) * t + γ := by ring
    have hb : α * t + γ - 2 * Real.pi * t / L = (α - 2 * Real.pi / L) * t + γ := by ring
    rw [ha, hb]
  calc ((3 / 8 : ℝ) + (1 / 2 : ℝ) * Real.cos (Real.pi * t / L) +
          (1 / 8 : ℝ) * Real.cos (2 * Real.pi * t / L)) * Real.cos (α * t + γ)
      = (3 / 8 : ℝ) * Real.cos (α * t + γ) +
        (1 / 2 : ℝ) * (Real.cos (α * t + γ) * Real.cos (Real.pi * t / L)) +
        (1 / 8 : ℝ) * (Real.cos (α * t + γ) * Real.cos (2 * Real.pi * t / L)) := by ring
    _ = (3 / 8 : ℝ) * Real.cos (α * t + γ) +
        (1 / 4 : ℝ) * Real.cos ((α + Real.pi / L) * t + γ) +
        (1 / 4 : ℝ) * Real.cos ((α - Real.pi / L) * t + γ) +
        (1 / 16 : ℝ) * Real.cos ((α + 2 * Real.pi / L) * t + γ) +
        (1 / 16 : ℝ) * Real.cos ((α - 2 * Real.pi / L) * t + γ) := by
          rw [hp1, hp2]; ring

/-- **Hann²-Weighted Rigid-Shift Chirp Mismatch at `α L = π` (`≥ 1/3`, Attaining `1/3` at `γ = 0`).**
Unlike the uniform average (which reaches `1` at `α L = π`), the Hann²-weighted average with
`w(t) = (1 + cos(π t / L)) / 2` on `[-L, L]` (matching a Hann-windowed BAP estimator) has exact
normalized mismatch `1 - (2/3) cos γ ≥ 1/3` at `α L = π`, attaining `1/3` (root-mismatch
`1 / √3 ≈ 0.577`) at optimal constant alignment `γ = 0`. -/
theorem rigidShift_hannSq_mismatch_at_pi {L α : ℝ} (hL : 0 < L) (hαL : α * L = Real.pi)
    (γ : ℝ) :
    let w : ℝ → ℝ := fun t => (1 + Real.cos (Real.pi * t / L)) / 2
    ((∫ t in (-L)..L, w t ^ 2 * (1 - Real.cos (α * t + γ))) /
      (∫ t in (-L)..L, w t ^ 2)) = 1 - (2 / 3 : ℝ) * Real.cos γ ∧
    (1 / 3 : ℝ) ≤ ((∫ t in (-L)..L, w t ^ 2 * (1 - Real.cos (α * t + γ))) /
      (∫ t in (-L)..L, w t ^ 2)) := by
  intro w
  have hL_ne : L ≠ 0 := ne_of_gt hL
  have hden : ∫ t in (-L)..L, w t ^ 2 = (3 / 4 : ℝ) * L := hannSq_symm_integral_eq hL
  have hα_eq : α = Real.pi / L := by
    rw [eq_div_iff hL_ne]; exact hαL
  have hw_cont : Continuous w :=
    (continuous_const.add (Real.continuous_cos.comp ((continuous_const.mul continuous_id).div_const L))).div_const 2
  have hsplit : ∀ t : ℝ, w t ^ 2 * (1 - Real.cos (α * t + γ)) =
      w t ^ 2 - w t ^ 2 * Real.cos (α * t + γ) := fun t => by ring
  have hcos_int : ∫ t in (-L)..L, w t ^ 2 * Real.cos (α * t + γ) =
      (1 / 2 : ℝ) * L * Real.cos γ := by
    have hpt : ∀ t : ℝ, w t ^ 2 * Real.cos (α * t + γ) =
        (3 / 8 : ℝ) * Real.cos (α * t + γ) +
        (1 / 4 : ℝ) * Real.cos ((α + Real.pi / L) * t + γ) +
        (1 / 4 : ℝ) * Real.cos ((α - Real.pi / L) * t + γ) +
        (1 / 16 : ℝ) * Real.cos ((α + 2 * Real.pi / L) * t + γ) +
        (1 / 16 : ℝ) * Real.cos ((α - 2 * Real.pi / L) * t + γ) :=
      fun t => hannSq_mul_cos_decomp L α γ t
    simp_rw [hpt]
    have hint_c : ∀ (c ω : ℝ), IntervalIntegrable (fun t : ℝ => c * Real.cos (ω * t + γ))
        MeasureTheory.volume (-L) L := fun c ω =>
      (continuous_const.mul (Real.continuous_cos.comp
        ((continuous_const.mul continuous_id).add continuous_const))).intervalIntegrable _ _
    rw [intervalIntegral.integral_add
          ((((hint_c _ _).add (hint_c _ _)).add (hint_c _ _)).add (hint_c _ _)) (hint_c _ _),
        intervalIntegral.integral_add
          (((hint_c _ _).add (hint_c _ _)).add (hint_c _ _)) (hint_c _ _),
        intervalIntegral.integral_add
          ((hint_c _ _).add (hint_c _ _)) (hint_c _ _),
        intervalIntegral.integral_add (hint_c _ _) (hint_c _ _)]
    simp_rw [intervalIntegral.integral_const_mul]
    have hz1 : ∫ t in (-L)..L, Real.cos (α * t + γ) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi
        (by rw [hα_eq]; exact div_ne_zero Real.pi_ne_zero hL_ne)
        (n := 1) (by rw [hαL]; simp) γ
    have hz2 : ∫ t in (-L)..L, Real.cos ((α + Real.pi / L) * t + γ) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi
        (by rw [hα_eq]; have : Real.pi / L + Real.pi / L = 2 * Real.pi / L := by ring
            rw [this]; exact div_ne_zero (mul_ne_zero two_ne_zero Real.pi_ne_zero) hL_ne)
        (n := 2) (by rw [hα_eq]; field_simp [hL_ne]; ring) γ
    have h3 : ∫ t in (-L)..L, Real.cos ((α - Real.pi / L) * t + γ) = 2 * L * Real.cos γ := by
      have h0 : α - Real.pi / L = 0 := by rw [hα_eq, sub_self]
      simp only [h0, zero_mul, zero_add, intervalIntegral.integral_const, smul_eq_mul]
      ring
    have hz4 : ∫ t in (-L)..L, Real.cos ((α + 2 * Real.pi / L) * t + γ) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi
        (by rw [hα_eq]; have : Real.pi / L + 2 * Real.pi / L = 3 * Real.pi / L := by ring
            rw [this]; exact div_ne_zero (mul_ne_zero (by norm_num) Real.pi_ne_zero) hL_ne)
        (n := 3) (by rw [hα_eq]; field_simp [hL_ne]; ring) γ
    have hz5 : ∫ t in (-L)..L, Real.cos ((α - 2 * Real.pi / L) * t + γ) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi
        (by rw [hα_eq]; have : Real.pi / L - 2 * Real.pi / L = -(Real.pi / L) := by ring
            rw [this]; exact neg_ne_zero.mpr (div_ne_zero Real.pi_ne_zero hL_ne))
        (n := -1) (by rw [hα_eq]; field_simp [hL_ne]; ring) γ
    rw [hz1, hz2, h3, hz4, hz5]
    ring
  have hnum : ∫ t in (-L)..L, w t ^ 2 * (1 - Real.cos (α * t + γ)) =
      (3 / 4 : ℝ) * L - (1 / 2 : ℝ) * L * Real.cos γ := by
    simp_rw [hsplit]
    have hi1 : IntervalIntegrable (fun t => w t ^ 2) MeasureTheory.volume (-L) L :=
      (hw_cont.pow 2).intervalIntegrable _ _
    have hi2 : IntervalIntegrable (fun t => w t ^ 2 * Real.cos (α * t + γ))
        MeasureTheory.volume (-L) L :=
      ((hw_cont.pow 2).mul (Real.continuous_cos.comp
        ((continuous_const.mul continuous_id).add continuous_const))).intervalIntegrable _ _
    rw [intervalIntegral.integral_sub hi1 hi2, hden, hcos_int]
  have heq : (∫ t in (-L)..L, w t ^ 2 * (1 - Real.cos (α * t + γ))) /
      (∫ t in (-L)..L, w t ^ 2) = 1 - (2 / 3 : ℝ) * Real.cos γ := by
    rw [hnum, hden]
    field_simp [hL_ne]
    ring
  refine ⟨heq, ?_⟩
  rw [heq]
  linarith [Real.cos_le_one γ]

/-- **Complete Hann²-Weighted Rigid-Shift Cancellation Breakdown at `α L = 3π`.**
For the Hann²-weighted average on `[-L, L]`, all five sideband integrals vanish simultaneously once
linear phase drift reaches `α L = 3π`, driving the normalized mismatch to `1` identically for EVERY
constant phase alignment `γ ∈ ℝ`. -/
theorem rigidShift_hannSq_complete_destruction_at_three_pi {L α : ℝ} (hL : 0 < L)
    (hαL : α * L = 3 * Real.pi) (γ : ℝ) :
    let w : ℝ → ℝ := fun t => (1 + Real.cos (Real.pi * t / L)) / 2
    ((∫ t in (-L)..L, w t ^ 2 * (1 - Real.cos (α * t + γ))) /
      (∫ t in (-L)..L, w t ^ 2)) = 1 := by
  intro w
  have hL_ne : L ≠ 0 := ne_of_gt hL
  have hden : ∫ t in (-L)..L, w t ^ 2 = (3 / 4 : ℝ) * L := hannSq_symm_integral_eq hL
  have hα_eq : α = 3 * Real.pi / L := by
    rw [eq_div_iff hL_ne]; exact hαL
  have hw_cont : Continuous w :=
    (continuous_const.add (Real.continuous_cos.comp ((continuous_const.mul continuous_id).div_const L))).div_const 2
  have hsplit : ∀ t : ℝ, w t ^ 2 * (1 - Real.cos (α * t + γ)) =
      w t ^ 2 - w t ^ 2 * Real.cos (α * t + γ) := fun t => by ring
  have hcos_int : ∫ t in (-L)..L, w t ^ 2 * Real.cos (α * t + γ) = 0 := by
    have hpt : ∀ t : ℝ, w t ^ 2 * Real.cos (α * t + γ) =
        (3 / 8 : ℝ) * Real.cos (α * t + γ) +
        (1 / 4 : ℝ) * Real.cos ((α + Real.pi / L) * t + γ) +
        (1 / 4 : ℝ) * Real.cos ((α - Real.pi / L) * t + γ) +
        (1 / 16 : ℝ) * Real.cos ((α + 2 * Real.pi / L) * t + γ) +
        (1 / 16 : ℝ) * Real.cos ((α - 2 * Real.pi / L) * t + γ) :=
      fun t => hannSq_mul_cos_decomp L α γ t
    simp_rw [hpt]
    have hint_c : ∀ (c ω : ℝ), IntervalIntegrable (fun t : ℝ => c * Real.cos (ω * t + γ))
        MeasureTheory.volume (-L) L := fun c ω =>
      (continuous_const.mul (Real.continuous_cos.comp
        ((continuous_const.mul continuous_id).add continuous_const))).intervalIntegrable _ _
    rw [intervalIntegral.integral_add
          ((((hint_c _ _).add (hint_c _ _)).add (hint_c _ _)).add (hint_c _ _)) (hint_c _ _),
        intervalIntegral.integral_add
          (((hint_c _ _).add (hint_c _ _)).add (hint_c _ _)) (hint_c _ _),
        intervalIntegral.integral_add
          ((hint_c _ _).add (hint_c _ _)) (hint_c _ _),
        intervalIntegral.integral_add (hint_c _ _) (hint_c _ _)]
    simp_rw [intervalIntegral.integral_const_mul]
    have hz1 : ∫ t in (-L)..L, Real.cos (α * t + γ) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi
        (by rw [hα_eq]; exact div_ne_zero (mul_ne_zero (by norm_num) Real.pi_ne_zero) hL_ne)
        (n := 3) (by rw [hαL]; push_cast; ring) γ
    have hz2 : ∫ t in (-L)..L, Real.cos ((α + Real.pi / L) * t + γ) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi
        (by rw [hα_eq]; have : 3 * Real.pi / L + Real.pi / L = 4 * Real.pi / L := by ring
            rw [this]; exact div_ne_zero (mul_ne_zero (by norm_num) Real.pi_ne_zero) hL_ne)
        (n := 4) (by rw [hα_eq]; field_simp [hL_ne]; ring) γ
    have hz3 : ∫ t in (-L)..L, Real.cos ((α - Real.pi / L) * t + γ) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi
        (by rw [hα_eq]; have : 3 * Real.pi / L - Real.pi / L = 2 * Real.pi / L := by ring
            rw [this]; exact div_ne_zero (mul_ne_zero two_ne_zero Real.pi_ne_zero) hL_ne)
        (n := 2) (by rw [hα_eq]; field_simp [hL_ne]; ring) γ
    have hz4 : ∫ t in (-L)..L, Real.cos ((α + 2 * Real.pi / L) * t + γ) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi
        (by rw [hα_eq]; have : 3 * Real.pi / L + 2 * Real.pi / L = 5 * Real.pi / L := by ring
            rw [this]; exact div_ne_zero (mul_ne_zero (by norm_num) Real.pi_ne_zero) hL_ne)
        (n := 5) (by rw [hα_eq]; field_simp [hL_ne]; ring) γ
    have hz5 : ∫ t in (-L)..L, Real.cos ((α - 2 * Real.pi / L) * t + γ) = 0 :=
      integral_cos_symm_eq_zero_of_int_pi
        (by rw [hα_eq]; have : 3 * Real.pi / L - 2 * Real.pi / L = Real.pi / L := by ring
            rw [this]; exact div_ne_zero Real.pi_ne_zero hL_ne)
        (n := 1) (by rw [hα_eq]; field_simp [hL_ne]; ring) γ
    rw [hz1, hz2, hz3, hz4, hz5]
    ring
  simp_rw [hsplit]
  have hi1 : IntervalIntegrable (fun t => w t ^ 2) MeasureTheory.volume (-L) L :=
    (hw_cont.pow 2).intervalIntegrable _ _
  have hi2 : IntervalIntegrable (fun t => w t ^ 2 * Real.cos (α * t + γ))
      MeasureTheory.volume (-L) L :=
    ((hw_cont.pow 2).mul (Real.continuous_cos.comp
      ((continuous_const.mul continuous_id).add continuous_const))).intervalIntegrable _ _
  rw [intervalIntegral.integral_sub hi1 hi2, hden, hcos_int, sub_zero,
      div_self (mul_ne_zero (by norm_num) hL_ne)]

/-- **Bijectivity of Cumulative Glottal Phase Under a Uniform Positive Pitch Floor.**
If `F₀ : ℝ → ℝ` is continuous and uniformly bounded below by `f_min > 0`, then
`glottalPhase φ₀ F₀ : ℝ → ℝ` is strictly increasing and surjective (hence bijective). -/
theorem glottalPhase_bijective_of_pos_bound (φ0 : ℝ) {F0 : ℝ → ℝ} (hF : Continuous F0)
    {f_min : ℝ} (hf_min : 0 < f_min) (hbound : ∀ t : ℝ, f_min ≤ F0 t) :
    Function.Bijective (glottalPhase φ0 F0) := by
  have hpos : ∀ t : ℝ, 0 < F0 t := fun t => lt_of_lt_of_le hf_min (hbound t)
  have hinj : Function.Injective (glottalPhase φ0 F0) :=
    (glottalPhase_strictMono φ0 hF hpos).injective
  have hcont : Continuous (glottalPhase φ0 F0) :=
    (glottalPhase_contDiff_one φ0 hF).continuous
  have h2pi_pos : 0 < 2 * Real.pi * f_min := mul_pos (mul_pos two_pos Real.pi_pos) hf_min
  have hsurj : Function.Surjective (glottalPhase φ0 F0) := by
    intro θ
    let s : ℝ := (θ - φ0) / (2 * Real.pi * f_min)
    let t_lo : ℝ := min 0 s
    let t_hi : ℝ := max 0 s
    have hle_ends : t_lo ≤ t_hi := le_trans (min_le_left 0 s) (le_max_left 0 s)
    have hhi_nn : 0 ≤ t_hi := le_max_left 0 s
    have hlo_np : t_lo ≤ 0 := min_le_left 0 s
    have hhi_ge : θ ≤ glottalPhase φ0 F0 t_hi := by
      unfold glottalPhase
      have hint : f_min * t_hi ≤ ∫ τ in (0 : ℝ)..t_hi, F0 τ := by
        have hmono := intervalIntegral.integral_mono_on hhi_nn
          (continuous_const.intervalIntegrable (μ := MeasureTheory.volume) 0 t_hi)
          (hF.intervalIntegrable (μ := MeasureTheory.volume) 0 t_hi)
          (fun τ _ => hbound τ)
        rw [intervalIntegral.integral_const, sub_zero, smul_eq_mul, mul_comm] at hmono
        exact hmono
      have hs_le : s ≤ t_hi := le_max_right 0 s
      have hmul : θ - φ0 ≤ 2 * Real.pi * f_min * t_hi := by
        have := (div_le_iff₀ h2pi_pos).mp hs_le
        linarith
      nlinarith [Real.pi_pos]
    have hlo_le : glottalPhase φ0 F0 t_lo ≤ θ := by
      unfold glottalPhase
      have hint : ∫ τ in (0 : ℝ)..t_lo, F0 τ ≤ f_min * t_lo := by
        rw [intervalIntegral.integral_symm]
        have hmono := intervalIntegral.integral_mono_on hlo_np
          (continuous_const.intervalIntegrable (μ := MeasureTheory.volume) t_lo 0)
          (hF.intervalIntegrable (μ := MeasureTheory.volume) t_lo 0)
          (fun τ _ => hbound τ)
        rw [intervalIntegral.integral_const, zero_sub, smul_eq_mul] at hmono
        linarith
      have hlo_s : t_lo ≤ s := min_le_right 0 s
      have hmul : 2 * Real.pi * f_min * t_lo ≤ θ - φ0 := by
        have := (le_div_iff₀ h2pi_pos).mp hlo_s
        linarith
      nlinarith [Real.pi_pos]
    have hmem : θ ∈ Set.Icc (glottalPhase φ0 F0 t_lo) (glottalPhase φ0 F0 t_hi) := ⟨hlo_le, hhi_ge⟩
    obtain ⟨t, _, ht⟩ := intermediate_value_Icc hle_ends hcont.continuousOn hmem
    exact ⟨t, ht⟩
  exact ⟨hinj, hsurj⟩

/-- **Exact `2π`-Periodicity of Any Multi-Harmonic Glottal Signal in Glottal-Phase Coordinates.**
Under any continuous pitch trajectory `F₀` with uniform positive floor `f_min > 0` (including
arbitrary pitch glides), warping time by the inverse `tOfPhase` of `glottalPhase φ₀ F₀` makes every
constant-amplitude integer-harmonic glottal source `y(t) = ∑_h a_h cos(k_h φ(t) + ψ_h)` **EXACTLY
`2π`-periodic**: `ỹ(θ + 2π) = ỹ(θ)` and `ỹ(θ + 2π) - ỹ(θ) = 0` identically for all `θ ∈ ℝ`. -/
theorem phaseWarped_glottal_exact_periodic {H : ℕ}
    (φ0 : ℝ) {F0 : ℝ → ℝ} (hF : Continuous F0)
    {f_min : ℝ} (hf_min : 0 < f_min) (hbound : ∀ t : ℝ, f_min ≤ F0 t)
    (a ψ : Fin H → ℝ) (k : Fin H → ℕ) :
    let e := Equiv.ofBijective (glottalPhase φ0 F0)
      (glottalPhase_bijective_of_pos_bound φ0 hF hf_min hbound)
    let tOfPhase : ℝ → ℝ := e.symm
    let y : ℝ → ℝ := fun t => ∑ h : Fin H, a h * Real.cos ((k h : ℝ) * glottalPhase φ0 F0 t + ψ h)
    let yTilde : ℝ → ℝ := fun θ => y (tOfPhase θ)
    (∀ θ : ℝ, yTilde (θ + 2 * Real.pi) = yTilde θ) ∧
    (∀ θ : ℝ, yTilde (θ + 2 * Real.pi) - yTilde θ = 0) := by
  intro e tOfPhase y yTilde
  have hper : ∀ θ : ℝ, yTilde (θ + 2 * Real.pi) = yTilde θ := by
    intro θ
    dsimp only [yTilde, y, tOfPhase]
    have hinv1 : glottalPhase φ0 F0 (e.symm (θ + 2 * Real.pi)) = θ + 2 * Real.pi :=
      e.apply_symm_apply (θ + 2 * Real.pi)
    have hinv2 : glottalPhase φ0 F0 (e.symm θ) = θ := e.apply_symm_apply θ
    rw [hinv1, hinv2]
    refine Finset.sum_congr rfl fun h _ => ?_
    congr 1
    have harg : (k h : ℝ) * (θ + 2 * Real.pi) + ψ h =
        ((k h : ℝ) * θ + ψ h) + (k h : ℕ) * (2 * Real.pi) := by ring
    rw [harg, Real.cos_add_nat_mul_two_pi]
  exact ⟨hper, fun θ => sub_eq_zero.mpr (hper θ)⟩

end PitchGlideDephasing

/-! ## 3. Complex Harmonic RPS, Blaschke All-Pass & Bilinear Warp, Factor-2 Causal Cepstral Fold & Crest Factor -/

section HarmonicPhaseAndCrestFactor

/-- Complex Harmonic Relative Phase Shift (inverse form): `u_k * (u_1^k)⁻¹`. -/
noncomputable def harmonicRPS (u : ℕ → ℂ) (k : ℕ) : ℂ :=
  u k * (u 1 ^ k)⁻¹

/-- Complex Harmonic Relative Phase Shift (conjugate form): `u_k * (starRingEnd ℂ (u_1))^k`. -/
noncomputable def harmonicRPSConj (u : ℕ → ℂ) (k : ℕ) : ℂ :=
  u k * (starRingEnd ℂ (u 1)) ^ k

/-- **Time-Shift Invariance of Harmonic Relative Phase Shift (Inverse Form).**
Rigidly delaying a harmonic spectrum by `τ ∈ ℝ` (`u_k ↦ u_k e^{-i k ω₀ τ}`) leaves the harmonic
relative phase ratio `u_k * (u₁^k)⁻¹` strictly invariant. -/
theorem harmonicRPS_timeShift_invariant (u_k u₁ : ℂ) (ω₀ τ : ℝ) (k : ℕ) :
    (u_k * Complex.exp (-Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ))) *
      ((u₁ * Complex.exp (-Complex.I * ((ω₀ * τ : ℝ) : ℂ))) ^ k)⁻¹ =
      u_k * (u₁ ^ k)⁻¹ := by
  rw [mul_pow, ← Complex.exp_nat_mul]
  have harg : (k : ℂ) * (-Complex.I * ((ω₀ * τ : ℝ) : ℂ)) =
      -Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ) := by
    push_cast; ring
  rw [harg, mul_inv]
  have hexp_ne : Complex.exp (-Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ)) ≠ 0 :=
    Complex.exp_ne_zero _
  calc u_k * Complex.exp (-Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ)) *
        ((u₁ ^ k)⁻¹ * (Complex.exp (-Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ)))⁻¹)
      = u_k * (Complex.exp (-Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ)) *
          (Complex.exp (-Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ)))⁻¹) * (u₁ ^ k)⁻¹ := by ring
    _ = u_k * 1 * (u₁ ^ k)⁻¹ := by rw [mul_inv_cancel₀ hexp_ne]
    _ = u_k * (u₁ ^ k)⁻¹ := by ring

/-- **Time-Shift Invariance of Harmonic Relative Phase Shift (Conjugate Form).**
Using `starRingEnd ℂ` avoids division and holds unconditionally even at `u₁ = 0`. -/
theorem harmonicRPS_conj_timeShift_invariant (u_k u₁ : ℂ) (ω₀ τ : ℝ) (k : ℕ) :
    (u_k * Complex.exp (-Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ))) *
      (starRingEnd ℂ (u₁ * Complex.exp (-Complex.I * ((ω₀ * τ : ℝ) : ℂ)))) ^ k =
      u_k * (starRingEnd ℂ u₁) ^ k := by
  rw [map_mul, mul_pow, ← Complex.exp_conj, ← Complex.exp_nat_mul]
  have hconj : (k : ℂ) * (starRingEnd ℂ) (-Complex.I * ((ω₀ * τ : ℝ) : ℂ)) =
      Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ) := by
    simp only [map_mul, map_neg, Complex.conj_I, Complex.conj_ofReal]
    push_cast; ring
  rw [hconj]
  calc u_k * Complex.exp (-Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ)) *
        ((starRingEnd ℂ u₁) ^ k * Complex.exp (Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ)))
      = u_k * (starRingEnd ℂ u₁) ^ k *
          (Complex.exp (-Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ)) *
           Complex.exp (Complex.I * (((k : ℝ) * ω₀ * τ : ℝ) : ℂ))) := by ring
    _ = u_k * (starRingEnd ℂ u₁) ^ k * Complex.exp 0 := by
          rw [← Complex.exp_add]; congr 2; ring
    _ = u_k * (starRingEnd ℂ u₁) ^ k := by rw [Complex.exp_zero, mul_one]

/-- Constant-phase all-pass rotation `exp(i ψ₀)` (positive-frequency Hilbert phase shifter) has
exact unit modulus. -/
theorem hilbertAllPass_unitModulus (ψ₀ : ℝ) :
    ‖Complex.exp (Complex.I * (ψ₀ : ℂ))‖ = 1 := by
  rw [mul_comm, Complex.norm_exp_ofReal_mul_I]

/-- **Constant-Phase All-Pass Rotation Action on Complex Harmonic RPS.**
Applying a frequency-independent constant phase rotation `v n = exp(i ψ₀) * u n` (positive-frequency
all-pass Hilbert phase shifter) scales both the inverse complex RPS `harmonicRPS` and the conjugate
complex RPS `harmonicRPSConj` at harmonic `k` by `exp(i (1 - k) ψ₀)`. -/
theorem harmonicRPS_const_phase_rotation (u : ℕ → ℂ) (ψ₀ : ℝ) (k : ℕ) :
    let v : ℕ → ℂ := fun n => Complex.exp (Complex.I * (ψ₀ : ℂ)) * u n
    harmonicRPS v k =
      Complex.exp (Complex.I * (((1 - (k : ℝ)) * ψ₀ : ℝ) : ℂ)) * harmonicRPS u k ∧
    harmonicRPSConj v k =
      Complex.exp (Complex.I * (((1 - (k : ℝ)) * ψ₀ : ℝ) : ℂ)) * harmonicRPSConj u k := by
  intro v
  have hexp_comb :
      Complex.exp (Complex.I * (ψ₀ : ℂ)) *
        Complex.exp (-((k : ℂ) * (Complex.I * (ψ₀ : ℂ)))) =
      Complex.exp (Complex.I * (((1 - (k : ℝ)) * ψ₀ : ℝ) : ℂ)) := by
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  constructor
  · unfold harmonicRPS
    dsimp only [v]
    rw [mul_pow, mul_inv, ← Complex.exp_nat_mul, ← Complex.exp_neg]
    calc Complex.exp (Complex.I * (ψ₀ : ℂ)) * u k *
          (Complex.exp (-((k : ℂ) * (Complex.I * (ψ₀ : ℂ)))) * (u 1 ^ k)⁻¹)
        = (Complex.exp (Complex.I * (ψ₀ : ℂ)) *
            Complex.exp (-((k : ℂ) * (Complex.I * (ψ₀ : ℂ))))) * (u k * (u 1 ^ k)⁻¹) := by ring
      _ = Complex.exp (Complex.I * (((1 - (k : ℝ)) * ψ₀ : ℝ) : ℂ)) * (u k * (u 1 ^ k)⁻¹) := by
            rw [hexp_comb]
  · unfold harmonicRPSConj
    dsimp only [v]
    rw [map_mul, mul_pow, ← Complex.exp_conj, ← Complex.exp_nat_mul]
    have hconj : (k : ℂ) * (starRingEnd ℂ) (Complex.I * (ψ₀ : ℂ)) =
        -((k : ℂ) * (Complex.I * (ψ₀ : ℂ))) := by
      simp only [map_mul, Complex.conj_I, Complex.conj_ofReal]
      ring
    rw [hconj]
    calc Complex.exp (Complex.I * (ψ₀ : ℂ)) * u k *
          (Complex.exp (-((k : ℂ) * (Complex.I * (ψ₀ : ℂ)))) * (starRingEnd ℂ (u 1)) ^ k)
        = (Complex.exp (Complex.I * (ψ₀ : ℂ)) *
            Complex.exp (-((k : ℂ) * (Complex.I * (ψ₀ : ℂ))))) *
          (u k * (starRingEnd ℂ (u 1)) ^ k) := by ring
      _ = Complex.exp (Complex.I * (((1 - (k : ℝ)) * ψ₀ : ℝ) : ℂ)) *
          (u k * (starRingEnd ℂ (u 1)) ^ k) := by
            rw [hexp_comb]

/-- First-order real Blaschke all-pass denominator `1 - a e^{-iω}` is nonzero for all `|a| < 1`. -/
theorem blaschkeAllPass_denom_ne_zero {a : ℝ} (ha : |a| < 1) (ω : ℝ) :
    1 - (a : ℂ) * Complex.exp (-Complex.I * (ω : ℂ)) ≠ 0 := by
  intro h0
  have heq : (a : ℂ) * Complex.exp (-Complex.I * (ω : ℂ)) = 1 := (sub_eq_zero.mp h0).symm
  have hnorm := congrArg (fun z : ℂ => ‖z‖) heq
  have hexp_norm : ‖Complex.exp (-Complex.I * (ω : ℂ))‖ = 1 := by
    have harg : -Complex.I * (ω : ℂ) = ((-ω : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [harg, Complex.norm_exp_ofReal_mul_I]
  rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, hexp_norm, mul_one, norm_one] at hnorm
  linarith

/-- **Exact All-Pass Unit Modulus of the First-Order Real Blaschke Factor (`|a| < 1`).**
For any real pole `a` inside the unit disk (`|a| < 1`) and EVERY frequency `ω ∈ ℝ`:
  `‖(e^{-iω} - a) / (1 - a e^{-iω})‖ = 1`. -/
theorem blaschkeAllPass_unitModulus {a : ℝ} (ha : |a| < 1) (ω : ℝ) :
    ‖(Complex.exp (-Complex.I * (ω : ℂ)) - (a : ℂ)) /
      (1 - (a : ℂ) * Complex.exp (-Complex.I * (ω : ℂ)))‖ = 1 := by
  set z : ℂ := Complex.exp (-Complex.I * (ω : ℂ))
  have hz_norm : ‖z‖ = 1 := by
    dsimp only [z]
    have harg : -Complex.I * (ω : ℂ) = ((-ω : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [harg, Complex.norm_exp_ofReal_mul_I]
  have hz_conj : z * starRingEnd ℂ z = 1 := by
    dsimp only [z]
    rw [← Complex.exp_conj, ← Complex.exp_add]
    have harg : -Complex.I * (ω : ℂ) + (starRingEnd ℂ) (-Complex.I * (ω : ℂ)) = 0 := by
      simp only [map_mul, map_neg, Complex.conj_I, Complex.conj_ofReal]
      ring
    rw [harg, Complex.exp_zero]
  have hnum_eq : z - (a : ℂ) = z * starRingEnd ℂ (1 - (a : ℂ) * z) := by
    simp only [map_sub, map_one, map_mul, Complex.conj_ofReal]
    calc z - (a : ℂ) = z - (a : ℂ) * 1 := by ring
      _ = z - (a : ℂ) * (z * starRingEnd ℂ z) := by rw [hz_conj]
      _ = z * (1 - (a : ℂ) * starRingEnd ℂ z) := by ring
  have hden_ne : ‖1 - (a : ℂ) * z‖ ≠ 0 :=
    norm_ne_zero_iff.mpr (blaschkeAllPass_denom_ne_zero ha ω)
  rw [norm_div, hnum_eq, norm_mul, hz_norm, one_mul, Complex.norm_conj, div_self hden_ne]

/-- First-order real all-pass bilinear frequency warp `w̃(ω) = ω + 2 arctan(a sin ω / (1 - a cos ω))`
used for Mel-cepstral (MCEP) frequency warping and Blaschke phase dispersion. -/
noncomputable def bilinearWarp (a ω : ℝ) : ℝ :=
  ω + 2 * Real.arctan (a * Real.sin ω / (1 - a * Real.cos ω))

/-- Strict positivity of both `1 - a cos ω` and `1 + a² - 2 a cos ω` for `|a| < 1`. -/
theorem one_sub_a_cos_pos {a : ℝ} (ha : |a| < 1) (ω : ℝ) :
    0 < 1 - a * Real.cos ω ∧ 0 < 1 + a ^ 2 - 2 * a * Real.cos ω := by
  have habs : |a * Real.cos ω| < 1 := by
    rw [abs_mul]
    calc |a| * |Real.cos ω| ≤ |a| * 1 :=
          mul_le_mul_of_nonneg_left (Real.abs_cos_le_one ω) (abs_nonneg a)
      _ = |a| := mul_one _
      _ < 1 := ha
  have h1 : 0 < 1 - a * Real.cos ω := by linarith [(abs_lt.mp habs).2]
  have hsq : 1 + a ^ 2 - 2 * a * Real.cos ω =
      (1 - a * Real.cos ω) ^ 2 + (a * Real.sin ω) ^ 2 := by
    have hcs := Real.sin_sq_add_cos_sq ω
    nlinarith
  have h2 : 0 < 1 + a ^ 2 - 2 * a * Real.cos ω := by
    rw [hsq]
    nlinarith [sq_nonneg (a * Real.sin ω)]
  exact ⟨h1, h2⟩

/-- **Exact Jacobian `dw̃/dω` of the Bilinear All-Pass Frequency Warp.**
For any real warp parameter `|a| < 1` and every `ω ∈ ℝ`:
  `HasDerivAt (bilinearWarp a) ((1 - a²) / (1 + a² - 2 a cos ω)) ω`. -/
theorem bilinearWarp_hasDerivAt {a : ℝ} (ha : |a| < 1) (ω : ℝ) :
    HasDerivAt (bilinearWarp a) ((1 - a ^ 2) / (1 + a ^ 2 - 2 * a * Real.cos ω)) ω := by
  obtain ⟨hden_pos, hquad_pos⟩ := one_sub_a_cos_pos ha ω
  have hden_ne : 1 - a * Real.cos ω ≠ 0 := ne_of_gt hden_pos
  have hquad_ne : 1 + a ^ 2 - 2 * a * Real.cos ω ≠ 0 := ne_of_gt hquad_pos
  have hnum : HasDerivAt (fun x => a * Real.sin x) (a * Real.cos ω) ω :=
    (Real.hasDerivAt_sin ω).const_mul a
  have hden : HasDerivAt (fun x => 1 - a * Real.cos x) (a * Real.sin ω) ω := by
    have hc : HasDerivAt (fun x => a * Real.cos x) (a * (-Real.sin ω)) ω :=
      (Real.hasDerivAt_cos ω).const_mul a
    have hsub := (hasDerivAt_const ω (1 : ℝ)).sub hc
    have hval0 : (0 : ℝ) - a * (-Real.sin ω) = a * Real.sin ω := by ring
    rwa [hval0] at hsub
  have hquot := hnum.div hden hden_ne
  have harctan : HasDerivAt (fun x => Real.arctan (a * Real.sin x / (1 - a * Real.cos x)))
      ((1 / (1 + (a * Real.sin ω / (1 - a * Real.cos ω)) ^ 2)) *
        (((a * Real.cos ω) * (1 - a * Real.cos ω) - (a * Real.sin ω) * (a * Real.sin ω)) /
          (1 - a * Real.cos ω) ^ 2)) ω := by
    simpa only [Function.comp_def, Pi.div_apply] using
      (Real.hasDerivAt_arctan (a * Real.sin ω / (1 - a * Real.cos ω))).comp ω hquot
  have hfull : HasDerivAt (bilinearWarp a)
      (1 + 2 * ((1 / (1 + (a * Real.sin ω / (1 - a * Real.cos ω)) ^ 2)) *
        (((a * Real.cos ω) * (1 - a * Real.cos ω) - (a * Real.sin ω) * (a * Real.sin ω)) /
          (1 - a * Real.cos ω) ^ 2))) ω :=
    (hasDerivAt_id ω).add (harctan.const_mul 2)
  have hcs : Real.sin ω ^ 2 + Real.cos ω ^ 2 = 1 := Real.sin_sq_add_cos_sq ω
  have h1u : 1 + (a * Real.sin ω / (1 - a * Real.cos ω)) ^ 2 =
      (1 + a ^ 2 - 2 * a * Real.cos ω) / (1 - a * Real.cos ω) ^ 2 := by
    field_simp [hden_ne]
    nlinarith [hcs]
  have hval : 1 + 2 * ((1 / (1 + (a * Real.sin ω / (1 - a * Real.cos ω)) ^ 2)) *
      (((a * Real.cos ω) * (1 - a * Real.cos ω) - (a * Real.sin ω) * (a * Real.sin ω)) /
        (1 - a * Real.cos ω) ^ 2)) =
      (1 - a ^ 2) / (1 + a ^ 2 - 2 * a * Real.cos ω) := by
    rw [h1u]
    field_simp [hden_ne, hquad_ne]
    nlinarith [hcs]
  rwa [hval] at hfull

/-- **Strict Monotonicity of the Bilinear All-Pass Frequency Warp (`|a| < 1`).** -/
theorem bilinearWarp_strictMono {a : ℝ} (ha : |a| < 1) : StrictMono (bilinearWarp a) := by
  refine strictMono_of_deriv_pos fun ω => ?_
  rw [(bilinearWarp_hasDerivAt ha ω).deriv]
  have hnum : 0 < 1 - a ^ 2 := by
    have hlt := abs_lt.mp ha
    nlinarith [hlt.1, hlt.2]
  exact div_pos hnum (one_sub_a_cos_pos ha ω).2

/-- **Exact Blaschke Phase Representation `e^{-i w̃(ω)} = (e^{-iω} - a) / (1 - a e^{-iω})`.**
Connects the first-order real Blaschke all-pass transfer function directly to the bilinear
frequency warp `bilinearWarp a ω` for all `|a| < 1` and `ω ∈ ℝ`. -/
theorem blaschkeAllPass_eq_exp_neg_bilinearWarp {a : ℝ} (ha : |a| < 1) (ω : ℝ) :
    Complex.exp (-Complex.I * (bilinearWarp a ω : ℂ)) =
      (Complex.exp (-Complex.I * (ω : ℂ)) - (a : ℂ)) /
      (1 - (a : ℂ) * Complex.exp (-Complex.I * (ω : ℂ))) := by
  obtain ⟨hden_pos, hquad_pos⟩ := one_sub_a_cos_pos ha ω
  have hden_ne : 1 - a * Real.cos ω ≠ 0 := ne_of_gt hden_pos
  have hquad_ne : 1 + a ^ 2 - 2 * a * Real.cos ω ≠ 0 := ne_of_gt hquad_pos
  set u : ℝ := a * Real.sin ω / (1 - a * Real.cos ω)
  set φ : ℝ := Real.arctan u
  set R : ℝ := Real.sqrt (1 + a ^ 2 - 2 * a * Real.cos ω)
  have hR_pos : 0 < R := Real.sqrt_pos.mpr hquad_pos
  have hR_ne : (R : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (ne_of_gt hR_pos)
  have h1u : 1 + u ^ 2 = (1 + a ^ 2 - 2 * a * Real.cos ω) / (1 - a * Real.cos ω) ^ 2 := by
    dsimp only [u]
    have hcs := Real.sin_sq_add_cos_sq ω
    field_simp [hden_ne]
    nlinarith [hcs]
  have hsqrt_1u : Real.sqrt (1 + u ^ 2) = R / (1 - a * Real.cos ω) := by
    rw [h1u, Real.sqrt_div (le_of_lt hquad_pos), Real.sqrt_sq (le_of_lt hden_pos)]
  have hcos_φ : Real.cos φ = (1 - a * Real.cos ω) / R := by
    dsimp only [φ]
    rw [Real.cos_arctan, hsqrt_1u]
    field_simp [hden_ne, ne_of_gt hR_pos]
  have hsin_φ : Real.sin φ = (a * Real.sin ω) / R := by
    dsimp only [φ]
    rw [Real.sin_arctan, hsqrt_1u]
    dsimp only [u]
    field_simp [hden_ne, ne_of_gt hR_pos]
  have hexp_pos : Complex.exp (Complex.I * (ω : ℂ)) =
      (Real.cos ω : ℂ) + (Real.sin ω : ℂ) * Complex.I := by
    rw [mul_comm, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin]
  have hexp_neg : Complex.exp (-Complex.I * (ω : ℂ)) =
      (Real.cos ω : ℂ) - (Real.sin ω : ℂ) * Complex.I := by
    have harg : -Complex.I * (ω : ℂ) = ((-ω : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [harg, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin,
        Real.cos_neg, Real.sin_neg]
    push_cast
    ring
  have hexp_neg_φ : Complex.exp (-Complex.I * (φ : ℂ)) =
      (1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ))) / (R : ℂ) := by
    have harg : -Complex.I * (φ : ℂ) = ((-φ : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [harg, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin,
        Real.cos_neg, Real.sin_neg, hcos_φ, hsin_φ, hexp_pos]
    push_cast
    field_simp [hR_ne]
    ring
  have hR_sq : (R : ℂ) ^ 2 =
      (1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ))) *
      (1 - (a : ℂ) * Complex.exp (-Complex.I * (ω : ℂ))) := by
    have hr2 : R ^ 2 = 1 + a ^ 2 - 2 * a * Real.cos ω := Real.sq_sqrt (le_of_lt hquad_pos)
    have hr2c : (R : ℂ) ^ 2 = ((1 + a ^ 2 - 2 * a * Real.cos ω : ℝ) : ℂ) := by
      exact_mod_cast hr2
    rw [hr2c, hexp_pos, hexp_neg]
    have hcs : ((Real.sin ω : ℂ) ^ 2 + (Real.cos ω : ℂ) ^ 2) = 1 := by
      exact_mod_cast Real.sin_sq_add_cos_sq ω
    have hi2 : Complex.I ^ 2 = -1 := Complex.I_sq
    simp only [Complex.ofReal_add, Complex.ofReal_sub, Complex.ofReal_mul, Complex.ofReal_pow,
      Complex.ofReal_one, Complex.ofReal_ofNat]
    linear_combination -(a : ℂ) ^ 2 * hcs + (a : ℂ) ^ 2 * (Real.sin ω : ℂ) ^ 2 * hi2
  have hfac_ne : 1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ)) ≠ 0 := by
    have := blaschkeAllPass_denom_ne_zero ha (-ω)
    have harg : -Complex.I * ((-ω : ℝ) : ℂ) = Complex.I * (ω : ℂ) := by push_cast; ring
    rwa [harg] at this
  have hden_c_ne : 1 - (a : ℂ) * Complex.exp (-Complex.I * (ω : ℂ)) ≠ 0 :=
    blaschkeAllPass_denom_ne_zero ha ω
  have hsplit : -Complex.I * (bilinearWarp a ω : ℂ) =
      -Complex.I * (ω : ℂ) + (-Complex.I * (φ : ℂ) + -Complex.I * (φ : ℂ)) := by
    unfold bilinearWarp
    change -Complex.I * (((ω + 2 * φ : ℝ) : ℂ)) = _
    push_cast
    ring
  rw [hsplit, Complex.exp_add, Complex.exp_add, hexp_neg_φ]
  have hprod_exp : Complex.exp (-Complex.I * (ω : ℂ)) * Complex.exp (Complex.I * (ω : ℂ)) = 1 := by
    rw [← Complex.exp_add]
    have : -Complex.I * (ω : ℂ) + Complex.I * (ω : ℂ) = 0 := by ring
    rw [this, Complex.exp_zero]
  have hnum_id :
      Complex.exp (-Complex.I * (ω : ℂ)) * (1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ))) =
        Complex.exp (-Complex.I * (ω : ℂ)) - (a : ℂ) := by
    calc Complex.exp (-Complex.I * (ω : ℂ)) * (1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ)))
        = Complex.exp (-Complex.I * (ω : ℂ)) -
            (a : ℂ) * (Complex.exp (-Complex.I * (ω : ℂ)) * Complex.exp (Complex.I * (ω : ℂ))) := by ring
      _ = Complex.exp (-Complex.I * (ω : ℂ)) - (a : ℂ) := by rw [hprod_exp, mul_one]
  calc Complex.exp (-Complex.I * (ω : ℂ)) *
        ((1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ))) / (R : ℂ) *
         ((1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ))) / (R : ℂ)))
      = (Complex.exp (-Complex.I * (ω : ℂ)) * (1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ)))) *
          (1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ))) / (R : ℂ) ^ 2 := by ring
    _ = (Complex.exp (-Complex.I * (ω : ℂ)) - (a : ℂ)) *
          (1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ))) /
          ((1 - (a : ℂ) * Complex.exp (Complex.I * (ω : ℂ))) *
           (1 - (a : ℂ) * Complex.exp (-Complex.I * (ω : ℂ)))) := by
          rw [hnum_id, hR_sq]
    _ = (Complex.exp (-Complex.I * (ω : ℂ)) - (a : ℂ)) /
          (1 - (a : ℂ) * Complex.exp (-Complex.I * (ω : ℂ))) := by
          field_simp [hfac_ne, hden_c_ne]

/-- Zero-extended lookup into a `2M`-point real cepstral buffer. -/
def cepAt {M : ℕ} (c : Fin (2 * M) → ℝ) (m : ℕ) : ℝ :=
  if h : m < 2 * M then c ⟨m, h⟩ else 0

/-- Real cosine log-magnitude spectrum associated with a `2M`-point real cepstrum `c`:
`c₀ + ∑_{m=1}^{M-1} 2 c_m cos(m ω) + c_M cos(M ω)`. -/
noncomputable def realCosineSpec (M : ℕ) (c : Fin (2 * M) → ℝ) (ω : ℝ) : ℝ :=
  cepAt c 0 + (∑ m ∈ Finset.Ico 1 M, 2 * cepAt c m * Real.cos ((m : ℝ) * ω)) +
    cepAt c M * Real.cos ((M : ℝ) * ω)

/-- Discrete factor-2 causal cepstral lifter spectrum (matching `oscillator_vocoder.py`):
weights quefrency `0` and Nyquist `M` by `1`, strictly causal quefrencies `1 ≤ m < M` by `2`,
and anticausal quefrencies `M < m < 2M` by `0`. -/
noncomputable def causalFoldSpec (M : ℕ) (c : Fin (2 * M) → ℝ) (ω : ℝ) : ℂ :=
  (cepAt c 0 : ℂ) +
    (∑ m ∈ Finset.Ico 1 M,
      2 * (cepAt c m : ℂ) * Complex.exp (-Complex.I * (((m : ℝ) * ω : ℝ) : ℂ))) +
    (cepAt c M : ℂ) * Complex.exp (-Complex.I * (((M : ℝ) * ω : ℝ) : ℂ))

/-- Full two-sided `2M`-point discrete Fourier transform of a real cepstrum `c : Fin (2 * M) → ℝ`
at DFT bin `k` (`ω_k = 2π k / (2M) = π k / M`). -/
noncomputable def twoSidedCepstrumDFT (M : ℕ) (c : Fin (2 * M) → ℝ) (k : ℤ) : ℂ :=
  ∑ n : Fin (2 * M),
    (c n : ℂ) * Complex.exp (-Complex.I * (((n : ℕ) : ℝ) * (Real.pi * (k : ℝ) / (M : ℝ)) : ℝ))

/-- **Exact Real-Part (Log-Magnitude) Preservation of the Factor-2 Causal Cepstral Lifter.**
For any `2M`-point real cepstrum `c` and every continuous frequency `ω ∈ ℝ`, the real part of the
factor-2 causal folded complex spectrum equals the symmetric real cosine log-magnitude spectrum
`realCosineSpec M c ω` identically. -/
theorem causalFoldSpec_re_eq_realCosineSpec (M : ℕ) (c : Fin (2 * M) → ℝ) (ω : ℝ) :
    (causalFoldSpec M c ω).re = realCosineSpec M c ω := by
  have hexp_re : ∀ x : ℝ, (Complex.exp (-Complex.I * (x : ℂ))).re = Real.cos x := by
    intro x
    rw [Complex.exp_re]
    simp [Real.cos_neg]
  unfold causalFoldSpec realCosineSpec
  simp only [Complex.add_re, Complex.ofReal_re, Complex.re_sum, Complex.mul_re,
    Complex.ofReal_im, zero_mul, sub_zero, hexp_re]
  congr 1
  congr 1
  refine Finset.sum_congr rfl fun m _ => ?_
  simp only [Complex.re_ofNat, Complex.im_ofNat, Complex.mul_im, Complex.ofReal_re,
    Complex.ofReal_im, mul_zero, zero_mul, add_zero, sub_zero]

/-- **Exact Transfer Magnitude Identity of the Factor-2 Causal Cepstral Filter.**
Exponentiating `causalFoldSpec M c ω` yields exact modulus `Real.exp (realCosineSpec M c ω)`
at every continuous frequency `ω ∈ ℝ`. -/
theorem causalFoldSpec_exp_norm_eq (M : ℕ) (c : Fin (2 * M) → ℝ) (ω : ℝ) :
    ‖Complex.exp (causalFoldSpec M c ω)‖ = Real.exp (realCosineSpec M c ω) := by
  rw [Complex.norm_exp, causalFoldSpec_re_eq_realCosineSpec]

/-- **Exact Equivalence Between Two-Sided Even-Symmetric Cepstral DFT and `realCosineSpec`.**
For any `M > 0` and any even-symmetric real cepstrum `c : Fin (2 * M) → ℝ`
(`∀ m, 1 ≤ m → m < M → c ⟨2*M - m, _⟩ = c ⟨m, _⟩`), the full two-sided `2M`-point DFT at EVERY
bin `k : ℤ` is purely real and equals `(realCosineSpec M c (π k / M) : ℂ)` identically. -/
theorem evenCepstrum_twoSidedDFT_eq_realCosineSpec {M : ℕ} (hM : 0 < M)
    (c : Fin (2 * M) → ℝ)
    (hsymm : ∀ (m : ℕ) (hm1 : 1 ≤ m) (hm2 : m < M),
      c ⟨2 * M - m, by omega⟩ = c ⟨m, by omega⟩)
    (k : ℤ) :
    twoSidedCepstrumDFT M c k = (realCosineSpec M c (Real.pi * (k : ℝ) / (M : ℝ)) : ℂ) := by
  have hM_ne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hM)
  set ω : ℝ := Real.pi * (k : ℝ) / (M : ℝ)
  let term : ℕ → ℂ := fun n =>
    (cepAt c n : ℂ) * Complex.exp (-Complex.I * (((n : ℝ) * ω : ℝ) : ℂ))
  have hsum_range : twoSidedCepstrumDFT M c k = ∑ n ∈ Finset.range (2 * M), term n := by
    unfold twoSidedCepstrumDFT
    rw [← Fin.sum_univ_eq_sum_range (fun n => term n)]
    refine Finset.sum_congr rfl fun n _ => ?_
    dsimp only [term, cepAt, ω]
    simp only [n.isLt, ↓reduceDIte]
  rw [hsum_range, ← Nat.Ico_zero_eq_range]
  have hsplit :
      ∑ n ∈ Finset.Ico 0 (2 * M), term n =
      (∑ n ∈ Finset.Ico 0 M, term n) + ∑ n ∈ Finset.Ico M (2 * M), term n :=
    (Finset.sum_Ico_consecutive term (Nat.zero_le M) (by omega)).symm
  rw [hsplit, Finset.sum_eq_sum_Ico_succ_bot hM,
      Finset.sum_eq_sum_Ico_succ_bot (by omega : M < 2 * M)]
  have hrev :
      ∑ n ∈ Finset.Ico (M + 1) (2 * M), term n =
      ∑ m ∈ Finset.Ico 1 M, term (2 * M - m) := by
    refine Finset.sum_nbij' (fun n => 2 * M - n) (fun m => 2 * M - m)
      (fun n hn => by simp only [Finset.mem_Ico] at hn ⊢; omega)
      (fun m hm => by simp only [Finset.mem_Ico] at hm ⊢; omega)
      (fun n hn => by simp only [Finset.mem_Ico] at hn; omega)
      (fun m hm => by simp only [Finset.mem_Ico] at hm; omega)
      (fun n hn => by
        simp only [Finset.mem_Ico] at hn
        have hinv : 2 * M - (2 * M - n) = n := by omega
        rw [hinv])
  rw [hrev]
  have hpair_comb :
      (∑ m ∈ Finset.Ico 1 M, term m) + (∑ m ∈ Finset.Ico 1 M, term (2 * M - m)) =
      ∑ m ∈ Finset.Ico 1 M, ((2 * cepAt c m * Real.cos ((m : ℝ) * ω) : ℝ) : ℂ) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun m hm => ?_
    simp only [Finset.mem_Ico] at hm
    have hcm : cepAt c (2 * M - m) = cepAt c m := by
      unfold cepAt
      have h1 : 2 * M - m < 2 * M := by omega
      have h2 : m < 2 * M := by omega
      simp only [h1, h2, ↓reduceDIte]
      exact hsymm m hm.1 hm.2
    have h2pi : Complex.exp (-Complex.I * (((2 * M : ℕ) : ℝ) * ω : ℝ)) = 1 := by
      have harg : -Complex.I * (((2 * M : ℕ) : ℝ) * ω : ℝ) =
          ((-k : ℤ) : ℂ) * (2 * Real.pi * Complex.I) := by
        dsimp only [ω]
        push_cast
        have hMc : (M : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hM)
        field_simp [hMc]
      rw [harg]
      exact Complex.exp_int_mul_two_pi_mul_I (-k)
    have hexp_mirror :
        Complex.exp (-Complex.I * ((((2 * M - m : ℕ) : ℝ) * ω : ℝ) : ℂ)) =
        Complex.exp (Complex.I * (((m : ℝ) * ω : ℝ) : ℂ)) := by
      have hsub_cast : ((2 * M - m : ℕ) : ℝ) = ((2 * M : ℕ) : ℝ) - (m : ℝ) := by
        rw [Nat.cast_sub (by omega : m ≤ 2 * M)]
      have harg : -Complex.I * ((((2 * M - m : ℕ) : ℝ) * ω : ℝ) : ℂ) =
          -Complex.I * (((2 * M : ℕ) : ℝ) * ω : ℝ) + Complex.I * (((m : ℝ) * ω : ℝ) : ℂ) := by
        rw [hsub_cast]; push_cast; ring
      rw [harg, Complex.exp_add, h2pi, one_mul]
    have hcos_sum :
        Complex.exp (-Complex.I * (((m : ℝ) * ω : ℝ) : ℂ)) +
          Complex.exp (Complex.I * (((m : ℝ) * ω : ℝ) : ℂ)) =
        2 * (Real.cos ((m : ℝ) * ω) : ℂ) := by
      have h1 : -Complex.I * (((m : ℝ) * ω : ℝ) : ℂ) =
          ((-((m : ℝ) * ω) : ℝ) : ℂ) * Complex.I := by push_cast; ring
      have h2 : Complex.I * (((m : ℝ) * ω : ℝ) : ℂ) =
          (((m : ℝ) * ω : ℝ) : ℂ) * Complex.I := by push_cast; ring
      rw [h1, h2, Complex.exp_mul_I, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin,
          ← Complex.ofReal_cos, ← Complex.ofReal_sin, Real.cos_neg, Real.sin_neg]
      push_cast
      ring
    dsimp only [term]
    rw [hcm, hexp_mirror, ← mul_add, hcos_sum]
    push_cast
    ring
  have hterm0 : term 0 = (cepAt c 0 : ℂ) := by
    dsimp only [term]
    simp
  have htermM : term M = ((cepAt c M * Real.cos ((M : ℝ) * ω) : ℝ) : ℂ) := by
    dsimp only [term]
    have hMω : (M : ℝ) * ω = (k : ℝ) * Real.pi := by
      dsimp only [ω]; field_simp [hM_ne]
    have hexpM : Complex.exp (-Complex.I * (((M : ℝ) * ω : ℝ) : ℂ)) =
        (Real.cos ((M : ℝ) * ω) : ℂ) := by
      have harg : -Complex.I * (((M : ℝ) * ω : ℝ) : ℂ) =
          ((-((M : ℝ) * ω) : ℝ) : ℂ) * Complex.I := by push_cast; ring
      rw [harg, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin,
          Real.cos_neg, Real.sin_neg, hMω, Real.sin_int_mul_pi]
      simp
    rw [hexpM]
    push_cast
    rfl
  calc term 0 + ∑ m ∈ Finset.Ico 1 M, term m + (term M + ∑ m ∈ Finset.Ico 1 M, term (2 * M - m))
      = term 0 + ((∑ m ∈ Finset.Ico 1 M, term m) + ∑ m ∈ Finset.Ico 1 M, term (2 * M - m)) +
          term M := by ring
    _ = (cepAt c 0 : ℂ) +
          (∑ m ∈ Finset.Ico 1 M, ((2 * cepAt c m * Real.cos ((m : ℝ) * ω) : ℝ) : ℂ)) +
          ((cepAt c M * Real.cos ((M : ℝ) * ω) : ℝ) : ℂ) := by
            rw [hterm0, hpair_comb, htermM]
    _ = (realCosineSpec M c ω : ℂ) := by
          unfold realCosineSpec
          push_cast
          rfl

/-- **Factor-2 Causal Cepstral Lifter Preserves Even-Symmetric `2M`-Point DFT Magnitude.**
At every DFT bin `k : ℤ` (`ω_k = π k / M`), exponentiating the causal folded spectrum
`causalFoldSpec M c ω_k` has the EXACT SAME modulus as exponentiating the full two-sided
even-symmetric cepstral DFT `twoSidedCepstrumDFT M c k`. -/
theorem causalFoldSpec_preserves_evenDFT_magnitude {M : ℕ} (hM : 0 < M)
    (c : Fin (2 * M) → ℝ)
    (hsymm : ∀ (m : ℕ) (hm1 : 1 ≤ m) (hm2 : m < M),
      c ⟨2 * M - m, by omega⟩ = c ⟨m, by omega⟩)
    (k : ℤ) :
    ‖Complex.exp (causalFoldSpec M c (Real.pi * (k : ℝ) / (M : ℝ)))‖ =
      ‖Complex.exp (twoSidedCepstrumDFT M c k)‖ := by
  rw [causalFoldSpec_exp_norm_eq, evenCepstrum_twoSidedDFT_eq_realCosineSpec hM c hsymm k,
      Complex.norm_exp, Complex.ofReal_re]

/-- **Exact Multiplicative Inversion of the Factor-2 Causal Cepstral Filter Under Cepstral Negation.**
Combining `causalFoldSpec_exp_norm_eq` with cepstral sign negation `c ↦ -c` gives an exact
frequency-domain multiplicative inverse at every `ω ∈ ℝ`:
  `Complex.exp (causalFoldSpec M (-c) ω) * Complex.exp (causalFoldSpec M c ω) = 1`. -/
theorem causalFoldSpec_neg_inverse (M : ℕ) (c : Fin (2 * M) → ℝ) (ω : ℝ) :
    Complex.exp (causalFoldSpec M (-c) ω) * Complex.exp (causalFoldSpec M c ω) = 1 := by
  have hcep_neg : ∀ m : ℕ, cepAt (-c) m = -cepAt c m := by
    intro m; unfold cepAt; split_ifs <;> simp
  have hfold_neg : causalFoldSpec M (-c) ω = -causalFoldSpec M c ω := by
    unfold causalFoldSpec
    simp only [hcep_neg, Complex.ofReal_neg]
    have hsum :
        (∑ m ∈ Finset.Ico 1 M,
          2 * -(cepAt c m : ℂ) * Complex.exp (-Complex.I * (((m : ℝ) * ω : ℝ) : ℂ))) =
        -(∑ m ∈ Finset.Ico 1 M,
          2 * (cepAt c m : ℂ) * Complex.exp (-Complex.I * (((m : ℝ) * ω : ℝ) : ℂ))) := by
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun m _ => by ring
    rw [hsum]
    ring
  rw [hfold_neg, ← Complex.exp_add, neg_add_cancel, Complex.exp_zero]

/-- Helper: for any nonzero integer `m`, `∫₀^{2π} cos(m θ + ψ) dθ = 0`. -/
private lemma integral_cos_zero_two_pi_eq_zero {m : ℤ} (hm : m ≠ 0) (ψ : ℝ) :
    ∫ θ in (0 : ℝ)..(2 * Real.pi), Real.cos ((m : ℝ) * θ + ψ) = 0 := by
  have hm_ne : (m : ℝ) ≠ 0 := Int.cast_ne_zero.mpr hm
  let F : ℝ → ℝ := fun θ => Real.sin ((m : ℝ) * θ + ψ) / (m : ℝ)
  have hderiv : ∀ θ ∈ Set.uIcc (0 : ℝ) (2 * Real.pi),
      HasDerivAt F (Real.cos ((m : ℝ) * θ + ψ)) θ := by
    intro θ _
    have hlin : HasDerivAt (fun x => (m : ℝ) * x + ψ) (m : ℝ) θ := by
      simpa using ((hasDerivAt_id θ).const_mul (m : ℝ)).add_const ψ
    have hsin := (Real.hasDerivAt_sin ((m : ℝ) * θ + ψ)).comp θ hlin
    have hdiv := hsin.div_const (m : ℝ)
    rwa [mul_div_cancel_right₀ _ hm_ne] at hdiv
  have hcont : IntervalIntegrable (fun θ => Real.cos ((m : ℝ) * θ + ψ))
      MeasureTheory.volume 0 (2 * Real.pi) :=
    (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).intervalIntegrable _ _
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hcont]
  dsimp only [F]
  have hper : Real.sin ((m : ℝ) * (2 * Real.pi) + ψ) = Real.sin ψ := by
    rw [add_comm, Real.sin_add_int_mul_two_pi]
  rw [hper, mul_zero, zero_add, sub_self]

/-- **Phase Invariance of Multi-Harmonic Mean-Square (RMS) Energy.**
For distinct positive integer harmonics (`1 ≤ k_h`, `Function.Injective k`), the cycle mean-square
energy depends ONLY on amplitudes `a_h`, never on phases `ψ_h`:
  `(1 / (2π)) ∫₀^{2π} (∑_h a_h cos(k_h θ + ψ_h))² dθ = (1/2) ∑_h a_h²`. -/
theorem harmonicSum_meanSquare_phase_invariant {H : ℕ}
    (a ψ : Fin H → ℝ) (k : Fin H → ℕ)
    (hk_pos : ∀ h : Fin H, 1 ≤ k h) (hk_inj : Function.Injective k) :
    (1 / (2 * Real.pi)) *
      ∫ θ in (0 : ℝ)..(2 * Real.pi), (∑ h : Fin H, a h * Real.cos ((k h : ℝ) * θ + ψ h)) ^ 2 =
      (1 / 2 : ℝ) * ∑ h : Fin H, (a h) ^ 2 := by
  have hpi_ne : 2 * Real.pi ≠ 0 := ne_of_gt (mul_pos two_pos Real.pi_pos)
  have hexp : ∀ θ : ℝ,
      (∑ h : Fin H, a h * Real.cos ((k h : ℝ) * θ + ψ h)) ^ 2 =
        ∑ h₁ : Fin H, ∑ h₂ : Fin H,
          (a h₁ * a h₂ / 2) *
            (Real.cos ((((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ + ψ h₂)) +
             Real.cos ((((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ - ψ h₂))) := by
    intro θ
    rw [sq, Finset.sum_mul]
    refine Finset.sum_congr rfl fun h₁ _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun h₂ _ => ?_
    have h1 : a h₁ * Real.cos ((k h₁ : ℝ) * θ + ψ h₁) * (a h₂ * Real.cos ((k h₂ : ℝ) * θ + ψ h₂)) =
        a h₁ * a h₂ * (Real.cos ((k h₁ : ℝ) * θ + ψ h₁) * Real.cos ((k h₂ : ℝ) * θ + ψ h₂)) := by ring
    rw [h1, cos_mul_cos_eq]
    have ha : ((k h₁ : ℝ) * θ + ψ h₁) + ((k h₂ : ℝ) * θ + ψ h₂) =
        (((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ + ψ h₂) := by push_cast; ring
    have hb : ((k h₁ : ℝ) * θ + ψ h₁) - ((k h₂ : ℝ) * θ + ψ h₂) =
        (((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ - ψ h₂) := by push_cast; ring
    rw [ha, hb]
    ring
  have hcont_hh : ∀ h₁ h₂ : Fin H,
      Continuous
        (fun θ : ℝ => (a h₁ * a h₂ / 2) *
          (Real.cos ((((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ + ψ h₂)) +
           Real.cos ((((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ - ψ h₂)))) := fun h₁ h₂ =>
    continuous_const.mul
      ((Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).add
       (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)))
  have hint_hh : ∀ h₁ h₂ : Fin H,
      IntervalIntegrable
        (fun θ => (a h₁ * a h₂ / 2) *
          (Real.cos ((((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ + ψ h₂)) +
           Real.cos ((((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ - ψ h₂))))
        MeasureTheory.volume 0 (2 * Real.pi) := fun h₁ h₂ =>
    (hcont_hh h₁ h₂).intervalIntegrable _ _
  simp_rw [hexp]
  rw [intervalIntegral.integral_finsetSum fun h₁ _ =>
    (continuous_finsetSum Finset.univ fun h₂ _ => hcont_hh h₁ h₂).intervalIntegrable _ _]
  have heval : ∀ h₁ : Fin H,
      (∫ θ in (0 : ℝ)..(2 * Real.pi), ∑ h₂ : Fin H,
        (a h₁ * a h₂ / 2) *
          (Real.cos ((((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ + ψ h₂)) +
           Real.cos ((((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ - ψ h₂)))) =
      (2 * Real.pi) * ((1 / 2 : ℝ) * (a h₁) ^ 2) := by
    intro h₁
    rw [intervalIntegral.integral_finsetSum fun h₂ _ => hint_hh h₁ h₂]
    have hpair : ∀ h₂ : Fin H,
        (∫ θ in (0 : ℝ)..(2 * Real.pi),
          (a h₁ * a h₂ / 2) *
            (Real.cos ((((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ + ψ h₂)) +
             Real.cos ((((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ - ψ h₂)))) =
        if h₁ = h₂ then (2 * Real.pi) * ((1 / 2 : ℝ) * (a h₁) ^ 2) else 0 := by
      intro h₂
      rw [intervalIntegral.integral_const_mul]
      have hi1 : IntervalIntegrable
          (fun θ => Real.cos ((((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ + ψ h₂)))
          MeasureTheory.volume 0 (2 * Real.pi) :=
        (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).intervalIntegrable _ _
      have hi2 : IntervalIntegrable
          (fun θ => Real.cos ((((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ - ψ h₂)))
          MeasureTheory.volume 0 (2 * Real.pi) :=
        (Real.continuous_cos.comp ((continuous_const.mul continuous_id).add continuous_const)).intervalIntegrable _ _
      rw [intervalIntegral.integral_add hi1 hi2]
      have hsum_nz : (k h₁ : ℤ) + (k h₂ : ℤ) ≠ 0 := by
        have := hk_pos h₁; have := hk_pos h₂; omega
      have h1_zero :
          ∫ θ in (0 : ℝ)..(2 * Real.pi),
            Real.cos ((((k h₁ : ℤ) + (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ + ψ h₂)) = 0 := by
        rw [← Int.cast_add]
        exact integral_cos_zero_two_pi_eq_zero hsum_nz _
      rw [h1_zero, zero_add]
      by_cases h12 : h₁ = h₂
      · subst h12
        simp only [sub_self, zero_mul, add_zero, Real.cos_zero,
          intervalIntegral.integral_const, sub_zero, smul_eq_mul, ↓reduceIte]
        ring
      · have hdif_nz : (k h₁ : ℤ) - (k h₂ : ℤ) ≠ 0 := by
          intro heq
          have : k h₁ = k h₂ := by omega
          exact h12 (hk_inj this)
        have h2_zero :
            ∫ θ in (0 : ℝ)..(2 * Real.pi),
              Real.cos ((((k h₁ : ℤ) - (k h₂ : ℤ)) : ℝ) * θ + (ψ h₁ - ψ h₂)) = 0 := by
          rw [← Int.cast_sub]
          exact integral_cos_zero_two_pi_eq_zero hdif_nz _
        rw [h2_zero, mul_zero]
        simp [h12]
    simp_rw [hpair]
    simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
  simp_rw [heval, ← Finset.mul_sum]
  field_simp [hpi_ne]

/-- **Peak Amplitude Upper Bound for Multi-Harmonic Sums.**
For nonnegative amplitudes `a_h ≥ 0`, `|∑_h a_h cos(k_h θ + ψ_h)| ≤ ∑_h a_h` for all `θ ∈ ℝ`. -/
theorem harmonicSum_abs_le_sum_amps {H : ℕ} (a ψ : Fin H → ℝ) (k : Fin H → ℕ)
    (ha : ∀ h : Fin H, 0 ≤ a h) (θ : ℝ) :
    |∑ h : Fin H, a h * Real.cos ((k h : ℝ) * θ + ψ h)| ≤ ∑ h : Fin H, a h := by
  calc |∑ h : Fin H, a h * Real.cos ((k h : ℝ) * θ + ψ h)|
      ≤ ∑ h : Fin H, |a h * Real.cos ((k h : ℝ) * θ + ψ h)| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ h : Fin H, a h := by
        refine Finset.sum_le_sum fun h _ => ?_
        rw [abs_mul, abs_of_nonneg (ha h)]
        calc a h * |Real.cos ((k h : ℝ) * θ + ψ h)| ≤ a h * 1 :=
              mul_le_mul_of_nonneg_left (Real.abs_cos_le_one _) (ha h)
          _ = a h := mul_one _

/-- **Zero-Phase Extremality.**
Zero phase (`ψ_h = 0`) attains the exact worst-case crest-factor peak `∑_h a_h` at `θ = 0`. -/
theorem zeroPhase_attains_peak_sum {H : ℕ} (a : Fin H → ℝ) (k : Fin H → ℕ) :
    ∑ h : Fin H, a h * Real.cos ((k h : ℝ) * (0 : ℝ) + 0) = ∑ h : Fin H, a h := by
  simp

/-- **Strict Quadrature Peak (Crest-Factor) Reduction.**
For any positive amplitudes `a₁ > 0, a₂ > 0`, shifting the second harmonic to quadrature phase
`π / 2` strictly lowers the waveform peak below the zero-phase maximum `a₁ + a₂` at EVERY `θ ∈ ℝ`
(at identical RMS energy `(a₁² + a₂²) / 2`). -/
theorem twoHarmonic_quadrature_strict_peak_reduction {a₁ a₂ : ℝ}
    (ha₁ : 0 < a₁) (ha₂ : 0 < a₂) (θ : ℝ) :
    |a₁ * Real.cos θ + a₂ * Real.cos (2 * θ + Real.pi / 2)| < a₁ + a₂ := by
  rw [Real.cos_add_pi_div_two]
  have hle : |a₁ * Real.cos θ + a₂ * (-Real.sin (2 * θ))| ≤ a₁ + a₂ := by
    calc |a₁ * Real.cos θ + a₂ * (-Real.sin (2 * θ))|
        ≤ |a₁ * Real.cos θ| + |a₂ * (-Real.sin (2 * θ))| := abs_add_le _ _
      _ = a₁ * |Real.cos θ| + a₂ * |Real.sin (2 * θ)| := by
            rw [abs_mul, abs_mul, abs_neg, abs_of_pos ha₁, abs_of_pos ha₂]
      _ ≤ a₁ * 1 + a₂ * 1 := by
            linarith [mul_le_mul_of_nonneg_left (Real.abs_cos_le_one θ) (le_of_lt ha₁),
                      mul_le_mul_of_nonneg_left (Real.abs_sin_le_one (2 * θ)) (le_of_lt ha₂)]
      _ = a₁ + a₂ := by ring
  refine lt_of_le_of_ne hle ?_
  intro heq
  have hstep : a₁ + a₂ ≤ a₁ * |Real.cos θ| + a₂ * |Real.sin (2 * θ)| := by
    calc a₁ + a₂ = |a₁ * Real.cos θ + a₂ * (-Real.sin (2 * θ))| := heq.symm
      _ ≤ |a₁ * Real.cos θ| + |a₂ * (-Real.sin (2 * θ))| := abs_add_le _ _
      _ = a₁ * |Real.cos θ| + a₂ * |Real.sin (2 * θ)| := by
            rw [abs_mul, abs_mul, abs_neg, abs_of_pos ha₁, abs_of_pos ha₂]
  have hcos1 : |Real.cos θ| = 1 := by
    have hle_c := Real.abs_cos_le_one θ
    have hle_s := Real.abs_sin_le_one (2 * θ)
    nlinarith
  have hsin1 : |Real.sin (2 * θ)| = 1 := by
    have hle_c := Real.abs_cos_le_one θ
    have hle_s := Real.abs_sin_le_one (2 * θ)
    nlinarith
  have hcos_sq : Real.cos θ ^ 2 = 1 := by
    rw [← sq_abs, hcos1]; norm_num
  have hsin_zero : Real.sin θ = 0 := by
    have hsq : Real.sin θ ^ 2 = 0 := by linarith [Real.sin_sq_add_cos_sq θ]
    exact sq_eq_zero_iff.mp hsq
  have hsin2_zero : Real.sin (2 * θ) = 0 := by
    rw [Real.sin_two_mul, hsin_zero]
    ring
  rw [hsin2_zero, abs_zero] at hsin1
  norm_num at hsin1

end HarmonicPhaseAndCrestFactor

/-! ## 4. Causal All-Pole Formant Impulse-Response Truncation Energy & Resonance Error -/

section CausalAllPoleTruncation

/-- **Exact Geometric Tail-Energy Ratio of a Causal Pole (`r ∈ (0, 1)`).**
Truncating a causal exponential impulse response `r^n` at length `L` leaves tail-to-total energy
ratio identically equal to `r^(2L)`. -/
theorem pole_tail_energy_ratio {r : ℝ} (hr0 : 0 < r) (hr1 : r < 1) (L : ℕ) :
    (∑' n : ℕ, (r ^ 2) ^ (n + L)) / (∑' n : ℕ, (r ^ 2) ^ n) = r ^ (2 * L) := by
  have hr2_nn : 0 ≤ r ^ 2 := sq_nonneg r
  have hr2_lt : r ^ 2 < 1 := by nlinarith
  have hsum_val : (∑' n : ℕ, (r ^ 2) ^ n) = (1 - r ^ 2)⁻¹ :=
    tsum_geometric_of_lt_one hr2_nn hr2_lt
  have hsum_ne : (∑' n : ℕ, (r ^ 2) ^ n) ≠ 0 := by
    rw [hsum_val]
    exact inv_ne_zero (by linarith)
  have hshift : ∀ n : ℕ, (r ^ 2) ^ (n + L) = (r ^ 2) ^ L * (r ^ 2) ^ n := by
    intro n; rw [pow_add, mul_comm]
  simp_rw [hshift, tsum_mul_left]
  rw [mul_div_cancel_right₀ _ hsum_ne, ← pow_mul]

/-- **Exact Truncation-Duration Threshold for Formant Bandwidth `B` and Sample Rate `fs`.**
For `r = exp(-π B / fs)` (`B > 0, fs > 0`) and energy tail tolerance `ε ∈ (0, 1)`:
  `r^(2L) ≤ ε ↔ L / fs ≥ log(1 / ε) / (2π B)`. -/
theorem pole_truncation_duration_iff {B fs ε : ℝ} (hB : 0 < B) (hfs : 0 < fs)
    (hε0 : 0 < ε) (_hε1 : ε < 1) (L : ℕ) :
    let r := Real.exp (-Real.pi * B / fs)
    r ^ (2 * L) ≤ ε ↔ (L : ℝ) / fs ≥ Real.log (1 / ε) / (2 * Real.pi * B) := by
  intro r
  have h2piB : 0 < 2 * Real.pi * B := mul_pos (mul_pos two_pos Real.pi_pos) hB
  have hrpow : r ^ (2 * L) = Real.exp (-((L : ℝ) / fs) * (2 * Real.pi * B)) := by
    dsimp only [r]
    rw [← Real.exp_nat_mul]
    congr 1
    push_cast
    field_simp [ne_of_gt hfs]
  rw [hrpow, ← Real.le_log_iff_exp_le hε0, one_div, Real.log_inv]
  constructor
  · intro h
    rw [ge_iff_le, div_le_iff₀ h2piB]
    linarith
  · intro h
    rw [ge_iff_le, div_le_iff₀ h2piB] at h
    linarith

/-- Single causal complex pole transfer function `H(ω) = (1 - r e^{i(ω₀ - ω)})⁻¹`. -/
noncomputable def poleTransfer (r ω₀ ω : ℝ) : ℂ :=
  (1 - (r : ℂ) * Complex.exp (Complex.I * ((ω₀ - ω : ℝ) : ℂ)))⁻¹

/-- `L`-tap FIR truncation `H_L(ω) = ∑_{n=0}^{L-1} (r e^{i(ω₀ - ω)})^n` of `poleTransfer`. -/
noncomputable def poleTransferTrunc (L : ℕ) (r ω₀ ω : ℝ) : ℂ :=
  ∑ n ∈ Finset.range L, ((r : ℂ) * Complex.exp (Complex.I * ((ω₀ - ω : ℝ) : ℂ))) ^ n

/-- Exact algebraic remainder identity `H(ω) - H_L(ω) = z^L · (1 - z)⁻¹`. -/
theorem pole_truncation_remainder_eq (L : ℕ) {r : ℝ} (hr0 : 0 ≤ r) (hr1 : r < 1) (ω₀ ω : ℝ) :
    let z : ℂ := (r : ℂ) * Complex.exp (Complex.I * ((ω₀ - ω : ℝ) : ℂ))
    poleTransfer r ω₀ ω - poleTransferTrunc L r ω₀ ω = z ^ L * (1 - z)⁻¹ := by
  intro z
  have hz_norm : ‖z‖ = r := by
    dsimp only [z]
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hr0,
        mul_comm Complex.I, Complex.norm_exp_ofReal_mul_I, mul_one]
  have h1mz_ne : 1 - z ≠ 0 := by
    intro h0
    have hz1 : z = 1 := (sub_eq_zero.mp h0).symm
    rw [hz1, norm_one] at hz_norm
    linarith
  have hgeom : (∑ n ∈ Finset.range L, z ^ n) * (1 - z) = 1 - z ^ L := by
    have h := geom_sum_mul z L
    calc (∑ n ∈ Finset.range L, z ^ n) * (1 - z)
        = -((∑ n ∈ Finset.range L, z ^ n) * (z - 1)) := by ring
      _ = -(z ^ L - 1) := by rw [h]
      _ = 1 - z ^ L := by ring
  unfold poleTransfer poleTransferTrunc
  change (1 - z)⁻¹ - ∑ n ∈ Finset.range L, z ^ n = z ^ L * (1 - z)⁻¹
  apply mul_right_cancel₀ h1mz_ne
  rw [sub_mul, inv_mul_cancel₀ h1mz_ne, hgeom, mul_assoc, inv_mul_cancel₀ h1mz_ne, mul_one]
  ring

/-- **Uniform Transfer-Function Truncation Error Bound.**
For any `r ∈ [0, 1)` and EVERY frequency `ω ∈ ℝ`:
  `‖H(ω) - H_L(ω)‖ ≤ r^L / (1 - r)`. -/
theorem pole_truncation_transfer_error_bound (L : ℕ) {r : ℝ} (hr0 : 0 ≤ r) (hr1 : r < 1)
    (ω₀ ω : ℝ) :
    ‖poleTransfer r ω₀ ω - poleTransferTrunc L r ω₀ ω‖ ≤ r ^ L / (1 - r) := by
  rw [pole_truncation_remainder_eq L hr0 hr1 ω₀ ω]
  set z : ℂ := (r : ℂ) * Complex.exp (Complex.I * ((ω₀ - ω : ℝ) : ℂ))
  have hz_norm : ‖z‖ = r := by
    dsimp only [z]
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hr0,
        mul_comm Complex.I, Complex.norm_exp_ofReal_mul_I, mul_one]
  rw [norm_mul, norm_pow, hz_norm, norm_inv, ← div_eq_mul_inv]
  have hden_ge : 1 - r ≤ ‖(1 : ℂ) - z‖ := by
    have htri := norm_sub_norm_le (1 : ℂ) z
    rw [norm_one, hz_norm] at htri
    exact htri
  exact div_le_div_of_nonneg_left (pow_nonneg hr0 L) (by linarith) hden_ge

/-- **Exact Resonance-Peak Truncation Error & Relative Error `r^L`.**
At formant resonance `ω = ω₀`, the uniform error bound is attained with EXACT equality:
  `‖H(ω₀) - H_L(ω₀)‖ = r^L / (1 - r)`, `‖H(ω₀)‖ = 1 / (1 - r)`, and
  `‖H(ω₀) - H_L(ω₀)‖ / ‖H(ω₀)‖ = r^L`. -/
theorem pole_truncation_resonance_peak_error (L : ℕ) {r : ℝ} (hr0 : 0 ≤ r) (hr1 : r < 1)
    (ω₀ : ℝ) :
    ‖poleTransfer r ω₀ ω₀ - poleTransferTrunc L r ω₀ ω₀‖ = r ^ L / (1 - r) ∧
    ‖poleTransfer r ω₀ ω₀‖ = 1 / (1 - r) ∧
    ‖poleTransfer r ω₀ ω₀ - poleTransferTrunc L r ω₀ ω₀‖ / ‖poleTransfer r ω₀ ω₀‖ = r ^ L := by
  have h1mr_pos : 0 < 1 - r := by linarith
  have h1mr_ne : 1 - r ≠ 0 := ne_of_gt h1mr_pos
  have hz_eq : (r : ℂ) * Complex.exp (Complex.I * ((ω₀ - ω₀ : ℝ) : ℂ)) = (r : ℂ) := by
    simp
  have h1mz_norm : ‖(1 : ℂ) - (r : ℂ)‖ = 1 - r := by
    have : (1 : ℂ) - (r : ℂ) = ((1 - r : ℝ) : ℂ) := by push_cast; ring
    rw [this, Complex.norm_real, Real.norm_eq_abs, abs_of_pos h1mr_pos]
  have herr : ‖poleTransfer r ω₀ ω₀ - poleTransferTrunc L r ω₀ ω₀‖ = r ^ L / (1 - r) := by
    rw [pole_truncation_remainder_eq L hr0 hr1 ω₀ ω₀]
    rw [hz_eq, norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hr0,
        norm_inv, h1mz_norm, ← div_eq_mul_inv]
  have hH : ‖poleTransfer r ω₀ ω₀‖ = 1 / (1 - r) := by
    unfold poleTransfer
    rw [hz_eq, norm_inv, h1mz_norm, one_div]
  have hrel : ‖poleTransfer r ω₀ ω₀ - poleTransferTrunc L r ω₀ ω₀‖ / ‖poleTransfer r ω₀ ω₀‖ =
      r ^ L := by
    rw [herr, hH]
    field_simp [h1mr_ne]
  exact ⟨herr, hH, hrel⟩

end CausalAllPoleTruncation

/-! ## 5. Smooth `C¹` Voicing Gate, Seam-Jump Energy Bound & Spine-Rooted Phase-Lock Bridge -/

section SmoothGateAndSpineBridge

/-- Hard step voicing threshold `if c < τ then 1 else 0`. -/
noncomputable def hardThreshold (τ c : ℝ) : ℝ :=
  if c < τ then 1 else 0

/-- **Discontinuity of Hard-Threshold Voicing Switching.**
`hardThreshold τ` is strictly discontinuous at `c = τ`. -/
theorem hardThreshold_not_continuousAt (τ : ℝ) :
    ¬ ContinuousAt (hardThreshold τ) τ := by
  intro hc
  rw [Metric.continuousAt_iff] at hc
  obtain ⟨δ, hδ, h⟩ := hc (1 / 2) (by norm_num)
  have hlt : τ - δ / 2 < τ := by linarith
  have hdist : dist (τ - δ / 2) τ < δ := by
    rw [Real.dist_eq]
    have hsub : τ - δ / 2 - τ = -(δ / 2) := by ring
    rw [hsub, abs_neg, abs_of_pos (half_pos hδ)]
    linarith
  have hbound := h hdist
  have hv1 : hardThreshold τ (τ - δ / 2) = 1 := by simp [hardThreshold, hlt]
  have hv2 : hardThreshold τ τ = 0 := by simp [hardThreshold]
  rw [hv1, hv2, Real.dist_eq] at hbound
  norm_num at hbound

/-- Clamped cubic smoothstep gate on `[0, 1]`: `0` for `u ≤ 0`, `1` for `u ≥ 1`, and
`3 u² - 2 u³` on `(0, 1)`. -/
noncomputable def clampedSmoothstep (u : ℝ) : ℝ :=
  if u ≤ 0 then 0 else if 1 ≤ u then 1 else 3 * u ^ 2 - 2 * u ^ 3

/-- Exact derivative of `clampedSmoothstep`: `6 u (1 - u)` on `(0, 1)`, `0` outside. -/
noncomputable def clampedSmoothstepDeriv (u : ℝ) : ℝ :=
  if u ≤ 0 ∨ 1 ≤ u then 0 else 6 * u * (1 - u)

/-- **Exact Everywhere Differentiability of `clampedSmoothstep` (Zero Boundary Slopes at `0, 1`).** -/
theorem clampedSmoothstep_hasDerivAt (u : ℝ) :
    HasDerivAt clampedSmoothstep (clampedSmoothstepDeriv u) u := by
  by_cases hu0 : u < 0
  · have hEq : clampedSmoothstep =ᶠ[nhds u] fun _ => (0 : ℝ) := by
      filter_upwards [isOpen_Iio.mem_nhds hu0] with x hx
      have hx' : x < 0 := hx
      simp [clampedSmoothstep, le_of_lt hx']
    have hd : clampedSmoothstepDeriv u = 0 := by simp [clampedSmoothstepDeriv, le_of_lt hu0]
    rw [hd]
    exact (hasDerivAt_const u (0 : ℝ)).congr_of_eventuallyEq hEq
  · by_cases hu0_eq : u = 0
    · subst hu0_eq
      have hd : clampedSmoothstepDeriv 0 = 0 := by simp [clampedSmoothstepDeriv]
      rw [hd, hasDerivAt_iff_tendsto_slope_zero]
      rw [Metric.tendsto_nhdsWithin_nhds]
      intro ε hε
      refine ⟨min (1 / 2) (ε / 4), lt_min (by norm_num) (by linarith), fun h hh_ne hh_dist => ?_⟩
      rw [Real.dist_eq, sub_zero] at hh_dist
      have hh_half : |h| < 1 / 2 := lt_of_lt_of_le hh_dist (min_le_left _ _)
      have hh_eps : |h| < ε / 4 := lt_of_lt_of_le hh_dist (min_le_right _ _)
      have h0_val : clampedSmoothstep 0 = 0 := by simp [clampedSmoothstep]
      rw [Real.dist_eq, sub_zero, zero_add, h0_val, sub_zero, smul_eq_mul]
      by_cases hh_le : h ≤ 0
      · have hv : clampedSmoothstep h = 0 := by simp [clampedSmoothstep, hh_le]
        rw [hv, mul_zero, abs_zero]
        exact hε
      · push Not at hh_le
        have hh_lt1 : ¬ (1 ≤ h) := by linarith [(abs_lt.mp hh_half).2]
        have hv : clampedSmoothstep h = 3 * h ^ 2 - 2 * h ^ 3 := by
          simp [clampedSmoothstep, not_le.mpr hh_le, hh_lt1]
        rw [hv]
        have hcalc : h⁻¹ * (3 * h ^ 2 - 2 * h ^ 3) = 3 * h - 2 * h ^ 2 := by
          field_simp [ne_of_gt hh_le]
        rw [hcalc]
        have habs_h : |h| = h := abs_of_pos hh_le
        have hpos_val : 0 ≤ 3 * h - 2 * h ^ 2 := by nlinarith [habs_h]
        rw [abs_of_nonneg hpos_val]
        nlinarith [habs_h]
    · have hu_pos : 0 < u := lt_of_le_of_ne (not_lt.mp hu0) (Ne.symm hu0_eq)
      by_cases hu1 : u < 1
      · have hEq : clampedSmoothstep =ᶠ[nhds u] fun x => 3 * x ^ 2 - 2 * x ^ 3 := by
          filter_upwards [isOpen_Ioo.mem_nhds ⟨hu_pos, hu1⟩] with x hx
          simp [clampedSmoothstep, not_le.mpr hx.1, not_le.mpr hx.2]
        have hd : clampedSmoothstepDeriv u = 6 * u * (1 - u) := by
          simp [clampedSmoothstepDeriv, not_le.mpr hu_pos, not_le.mpr hu1]
        rw [hd]
        have hpoly : HasDerivAt (fun x : ℝ => 3 * x ^ 2 - 2 * x ^ 3) (6 * u * (1 - u)) u := by
          have h1 : HasDerivAt (fun x : ℝ => 3 * x ^ 2) (3 * (2 * u)) u := by
            simpa using ((hasDerivAt_id u).fun_pow 2).const_mul (3 : ℝ)
          have h2 : HasDerivAt (fun x : ℝ => 2 * x ^ 3) (2 * (3 * u ^ 2)) u := by
            simpa using ((hasDerivAt_id u).fun_pow 3).const_mul (2 : ℝ)
          have hsub := h1.sub h2
          have hval : 3 * (2 * u) - 2 * (3 * u ^ 2) = 6 * u * (1 - u) := by ring
          rwa [hval] at hsub
        exact hpoly.congr_of_eventuallyEq hEq
      · by_cases hu1_eq : u = 1
        · subst hu1_eq
          have hd : clampedSmoothstepDeriv 1 = 0 := by simp [clampedSmoothstepDeriv]
          rw [hd, hasDerivAt_iff_tendsto_slope_zero]
          rw [Metric.tendsto_nhdsWithin_nhds]
          intro ε hε
          refine ⟨min (1 / 2) (ε / 4), lt_min (by norm_num) (by linarith), fun h hh_ne hh_dist => ?_⟩
          rw [Real.dist_eq, sub_zero] at hh_dist
          have hh_half : |h| < 1 / 2 := lt_of_lt_of_le hh_dist (min_le_left _ _)
          have hh_eps : |h| < ε / 4 := lt_of_lt_of_le hh_dist (min_le_right _ _)
          have h1_val : clampedSmoothstep 1 = 1 := by simp [clampedSmoothstep]
          rw [Real.dist_eq, sub_zero, h1_val, smul_eq_mul]
          by_cases hh_ge : 0 ≤ h
          · have hv : clampedSmoothstep (1 + h) = 1 := by
              simp [clampedSmoothstep, show ¬ (1 + h ≤ 0) by linarith, show 1 ≤ 1 + h by linarith]
            rw [hv, sub_self, mul_zero, abs_zero]
            exact hε
          · push Not at hh_ge
            have h1ph_pos : 0 < 1 + h := by linarith [(abs_lt.mp hh_half).1]
            have h1ph_lt1 : 1 + h < 1 := by linarith
            have hv : clampedSmoothstep (1 + h) = 3 * (1 + h) ^ 2 - 2 * (1 + h) ^ 3 := by
              simp [clampedSmoothstep, not_le.mpr h1ph_pos, not_le.mpr h1ph_lt1]
            rw [hv]
            have hcalc : h⁻¹ * (3 * (1 + h) ^ 2 - 2 * (1 + h) ^ 3 - 1) = -3 * h - 2 * h ^ 2 := by
              field_simp [ne_of_lt hh_ge]
              ring
            rw [hcalc]
            have habs_h : |h| = -h := abs_of_neg hh_ge
            have hpos_val : 0 ≤ -3 * h - 2 * h ^ 2 := by nlinarith [habs_h]
            rw [abs_of_nonneg hpos_val]
            nlinarith [habs_h]
        · have hu_gt1 : 1 < u := lt_of_le_of_ne (not_lt.mp hu1) (Ne.symm hu1_eq)
          have hEq : clampedSmoothstep =ᶠ[nhds u] fun _ => (1 : ℝ) := by
            filter_upwards [isOpen_Ioi.mem_nhds hu_gt1] with x hx
            have hx' : 1 < x := hx
            simp [clampedSmoothstep, show ¬ (x ≤ 0) by linarith, le_of_lt hx']
          have hd : clampedSmoothstepDeriv u = 0 := by simp [clampedSmoothstepDeriv, le_of_lt hu_gt1]
          rw [hd]
          exact (hasDerivAt_const u (1 : ℝ)).congr_of_eventuallyEq hEq

/-- **Derivative Bounds `0 ≤ s'(u) ≤ 3/2` for `clampedSmoothstep`.** -/
theorem clampedSmoothstepDeriv_bounds (u : ℝ) :
    0 ≤ clampedSmoothstepDeriv u ∧ clampedSmoothstepDeriv u ≤ 3 / 2 := by
  unfold clampedSmoothstepDeriv
  by_cases h : u ≤ 0 ∨ 1 ≤ u
  · simp only [h, ↓reduceIte]
    norm_num
  · simp only [h, ↓reduceIte]
    push Not at h
    constructor
    · nlinarith [h.1, h.2]
    · nlinarith [sq_nonneg (u - 1 / 2)]

/-- Continuity of `clampedSmoothstepDeriv`. -/
theorem continuous_clampedSmoothstepDeriv : Continuous clampedSmoothstepDeriv := by
  rw [continuous_iff_continuousAt]
  intro u
  by_cases hu0 : u < 0
  · have hEq : clampedSmoothstepDeriv =ᶠ[nhds u] fun _ => (0 : ℝ) := by
      filter_upwards [isOpen_Iio.mem_nhds hu0] with x hx
      have hx' : x < 0 := hx
      simp [clampedSmoothstepDeriv, le_of_lt hx']
    exact continuousAt_const.congr hEq.symm
  · by_cases hu1 : 1 < u
    · have hEq : clampedSmoothstepDeriv =ᶠ[nhds u] fun _ => (0 : ℝ) := by
        filter_upwards [isOpen_Ioi.mem_nhds hu1] with x hx
        have hx' : 1 < x := hx
        simp [clampedSmoothstepDeriv, le_of_lt hx']
      exact continuousAt_const.congr hEq.symm
    · by_cases hmid : 0 < u ∧ u < 1
      · have hEq : clampedSmoothstepDeriv =ᶠ[nhds u] fun x => 6 * x * (1 - x) := by
          filter_upwards [isOpen_Ioo.mem_nhds hmid] with x hx
          simp [clampedSmoothstepDeriv, not_le.mpr hx.1, not_le.mpr hx.2]
        have hc : ContinuousAt (fun x : ℝ => 6 * x * (1 - x)) u :=
          ((continuous_const.mul continuous_id).mul (continuous_const.sub continuous_id)).continuousAt
        exact hc.congr hEq.symm
      · have hzero : clampedSmoothstepDeriv u = 0 := by
          have : u ≤ 0 ∨ 1 ≤ u := by
            by_contra hnot
            push Not at hnot
            exact hmid hnot
          simp [clampedSmoothstepDeriv, this]
        rw [Metric.continuousAt_iff, hzero]
        intro ε hε
        refine ⟨min (1 / 2) (ε / 6), lt_min (by norm_num) (by linarith), fun x hx => ?_⟩
        rw [Real.dist_eq, sub_zero]
        by_cases hx_out : x ≤ 0 ∨ 1 ≤ x
        · simp [clampedSmoothstepDeriv, hx_out, hε]
        · push Not at hx_out
          have hval : clampedSmoothstepDeriv x = 6 * x * (1 - x) := by
            simp [clampedSmoothstepDeriv, not_le.mpr hx_out.1, not_le.mpr hx_out.2]
          rw [hval, abs_of_pos (by nlinarith [hx_out.1, hx_out.2])]
          rw [Real.dist_eq] at hx
          have hx_eps : |x - u| < ε / 6 := lt_of_lt_of_le hx (min_le_right _ _)
          have hu_end : u = 0 ∨ u = 1 := by
            have : u ≤ 0 ∨ 1 ≤ u := by
              by_contra hnot; push Not at hnot; exact hmid hnot
            rcases this with hle | hge
            · left; linarith
            · right; linarith
          rcases hu_end with rfl | rfl
          · rw [sub_zero, abs_of_pos hx_out.1] at hx_eps
            nlinarith [hx_out.1, hx_out.2]
          · have h1mx : |x - 1| = 1 - x := by rw [abs_of_neg (by linarith)]; ring
            rw [h1mx] at hx_eps
            nlinarith [hx_out.1, hx_out.2]

/-- **Exact `C¹` Regularity of `clampedSmoothstep`.** -/
theorem clampedSmoothstep_contDiff_one : ContDiff ℝ 1 clampedSmoothstep := by
  rw [contDiff_one_iff_deriv]
  refine ⟨fun u => (clampedSmoothstep_hasDerivAt u).differentiableAt, ?_⟩
  have hderiv : deriv clampedSmoothstep = clampedSmoothstepDeriv :=
    funext fun u => (clampedSmoothstep_hasDerivAt u).deriv
  rw [hderiv]
  exact continuous_clampedSmoothstepDeriv

/-- **Global `(3/2)`-Lipschitz Continuity of `clampedSmoothstep`.** -/
theorem clampedSmoothstep_lipschitz :
    LipschitzWith ⟨3 / 2, by norm_num⟩ clampedSmoothstep ∧
    ∀ x y : ℝ, |clampedSmoothstep x - clampedSmoothstep y| ≤ (3 / 2 : ℝ) * |x - y| := by
  have hlip : LipschitzWith ⟨3 / 2, by norm_num⟩ clampedSmoothstep := by
    refine lipschitzWith_of_nnnorm_deriv_le
      (fun u => (clampedSmoothstep_hasDerivAt u).differentiableAt) fun u => ?_
    rw [(clampedSmoothstep_hasDerivAt u).deriv]
    have hb := clampedSmoothstepDeriv_bounds u
    change ‖clampedSmoothstepDeriv u‖ ≤ (3 / 2 : ℝ)
    rw [Real.norm_eq_abs, abs_of_nonneg hb.1]
    exact hb.2
  refine ⟨hlip, fun x y => ?_⟩
  have hdist := hlip.dist_le_mul x y
  rw [Real.dist_eq, Real.dist_eq] at hdist
  exact hdist

/-- Helper: telescoping sum of first differences along a path `Fin (M + 1) → ℝ`. -/
private lemma sum_firstDiff_telescope {M : ℕ} (x : Fin (M + 1) → ℝ) :
    ∑ i : Fin M, (x i.succ - x i.castSucc) = x (Fin.last M) - x 0 := by
  induction M with
  | zero => simp
  | succ m ih =>
    rw [Fin.sum_univ_castSucc]
    have hprev := ih (fun k => x k.castSucc)
    have hlast : (Fin.last m).castSucc = (Fin.last m).castSucc := rfl
    have h1 : ∀ i : Fin m, x i.castSucc.succ - x i.castSucc.castSucc =
        x i.succ.castSucc - x i.castSucc.castSucc := fun i => rfl
    simp only [Fin.succ_castSucc] at hprev ⊢
    rw [hprev]
    have hcast0 : (0 : Fin (m + 1)).castSucc = 0 := rfl
    have hsucc_last : (Fin.last m).succ = Fin.last (m + 1) := rfl
    rw [hcast0, hsucc_last]
    ring

/-- **Exact Excess-Energy Identity for Discrete Seam Transitions.**
For any `M ≥ 1` and any path `x : Fin (M + 1) → ℝ` from `x 0 = a` to `x (Fin.last M) = b`:
  `∑_{i : Fin M} (x_{i+1} - x_i)² = (b - a)² / M + ∑_{i : Fin M} (x_{i+1} - x_i - (b - a) / M)²`. -/
theorem seam_jump_firstDiff_energy_identity {M : ℕ} (hM : 0 < M)
    (x : Fin (M + 1) → ℝ) {a b : ℝ} (ha : x 0 = a) (hb : x (Fin.last M) = b) :
    ∑ i : Fin M, (x i.succ - x i.castSucc) ^ 2 =
      (b - a) ^ 2 / (M : ℝ) +
      ∑ i : Fin M, (x i.succ - x i.castSucc - (b - a) / (M : ℝ)) ^ 2 := by
  have hM_ne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hM)
  set Δ : ℝ := (b - a) / (M : ℝ)
  have htel : ∑ i : Fin M, (x i.succ - x i.castSucc) = b - a := by
    rw [sum_firstDiff_telescope, ha, hb]
  have hexp : ∑ i : Fin M, (x i.succ - x i.castSucc - Δ) ^ 2 =
      (∑ i : Fin M, (x i.succ - x i.castSucc) ^ 2) -
      2 * Δ * (∑ i : Fin M, (x i.succ - x i.castSucc)) +
      (M : ℝ) * Δ ^ 2 := by
    have hpt : ∀ i : Fin M,
        (x i.succ - x i.castSucc - Δ) ^ 2 =
          (x i.succ - x i.castSucc) ^ 2 - 2 * Δ * (x i.succ - x i.castSucc) + Δ ^ 2 := by
      intro i; ring
    simp_rw [hpt]
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [hexp, htel]
  dsimp only [Δ]
  field_simp [hM_ne]
  ring

/-- **Seam-Jump First-Difference Energy Lower Bound (`(b - a)² / M`).**
An abrupt `M = 1` jump incurs `(b - a)²`, which is `M×` the minimal energy `(b - a)² / M` of an
`M`-frame continuous transition. -/
theorem seam_jump_firstDiff_energy_lower_bound {M : ℕ} (hM : 0 < M)
    (x : Fin (M + 1) → ℝ) {a b : ℝ} (ha : x 0 = a) (hb : x (Fin.last M) = b) :
    (b - a) ^ 2 / (M : ℝ) ≤ ∑ i : Fin M, (x i.succ - x i.castSucc) ^ 2 := by
  rw [seam_jump_firstDiff_energy_identity hM x ha hb]
  have hnn : 0 ≤ ∑ i : Fin M, (x i.succ - x i.castSucc - (b - a) / (M : ℝ)) ^ 2 :=
    Finset.sum_nonneg fun i _ => sq_nonneg _
  linarith

/-- **Linear Ramp Attains Exact Minimal Seam-Transition Energy.** -/
theorem seam_jump_linear_ramp_attains_bound {M : ℕ} (hM : 0 < M) (a b : ℝ) :
    let ramp : Fin (M + 1) → ℝ := fun k => a + (k : ℝ) * ((b - a) / (M : ℝ))
    ramp 0 = a ∧
    ramp (Fin.last M) = b ∧
    ∑ i : Fin M, (ramp i.succ - ramp i.castSucc) ^ 2 = (b - a) ^ 2 / (M : ℝ) := by
  intro ramp
  have hM_ne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hM)
  have h0 : ramp 0 = a := by simp [ramp]
  have hlast : ramp (Fin.last M) = b := by
    dsimp only [ramp]
    simp only [Fin.val_last]
    field_simp [hM_ne]
    ring
  have henergy : ∑ i : Fin M, (ramp i.succ - ramp i.castSucc) ^ 2 = (b - a) ^ 2 / (M : ℝ) := by
    rw [seam_jump_firstDiff_energy_identity hM ramp h0 hlast]
    have hzero : ∑ i : Fin M, (ramp i.succ - ramp i.castSucc - (b - a) / (M : ℝ)) ^ 2 = 0 := by
      refine Finset.sum_eq_zero fun i _ => ?_
      dsimp only [ramp]
      simp only [Fin.val_succ, Fin.val_castSucc, Nat.cast_add, Nat.cast_one]
      ring
    rw [hzero, add_zero]
  exact ⟨h0, hlast, henergy⟩

/-- **Spine-Rooted Cross-Frame `1:1` RPS Coherence Locking: Energy Lower Bound & Global Minimum.**
For any nonnegative pairwise coupling `K : Coupling (Fin n)` and any unit-amplitude oscillator
state `s : Spine.State n` (`∀ i, (s i).amp = 1`):
1. `Spine.energy K s ≥ - ∑ i, ∑ j, (K i j : ℝ)`, and
2. whenever all oscillators are `1:1` phase-locked (`∀ i j, (s i).phase = (s j).phase`),
   `Spine.energy K s` attains the exact global minimum `- ∑ i, ∑ j, (K i j : ℝ)`.

Modelling scope: `Spine.energy` measures `1:1` in-phase coherence across voiced frames of
shift-invariant RPS phasors at a fixed harmonic `k` (Kuramoto alignment of aligned RPS angles),
NOT `k:1` cross-harmonic locking of a single glottal pulse. -/
theorem harmonic_phase_lock_minimizes_spine_energy {n : ℕ}
    (K : Coupling (Fin n)) (s : Spine.State n)
    (hamp : ∀ i : Fin n, (s i).amp = 1) :
    - ∑ i : Fin n, ∑ j : Fin n, (K i j : ℝ) ≤ Spine.energy K s ∧
    ((∀ i j : Fin n, (s i).phase = (s j).phase) →
      Spine.energy K s = - ∑ i : Fin n, ∑ j : Fin n, (K i j : ℝ)) := by
  constructor
  · unfold Spine.energy Spine.Kr
    rw [neg_le_neg_iff]
    refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
    rw [hamp i, hamp j]
    simp only [NNReal.coe_one, mul_one]
    have hcos_le : Real.Angle.cos ((s i).phase - (s j).phase) ≤ 1 := by
      induction ((s i).phase - (s j).phase) using Real.Angle.induction_on with
      | h x =>
        rw [Real.Angle.cos_coe]
        exact Real.cos_le_one x
    calc (K i j : ℝ) * Real.Angle.cos ((s i).phase - (s j).phase)
        ≤ (K i j : ℝ) * 1 :=
          mul_le_mul_of_nonneg_left hcos_le (K i j).coe_nonneg
      _ = (K i j : ℝ) := mul_one _
  · intro hlock
    unfold Spine.energy Spine.Kr
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hamp i, hamp j, hlock i j, sub_self, Real.Angle.cos_zero]
    simp

/-- **Spine-Rooted Cross-Frame `1:1` RPS Coherence Locking: Stationary Equilibrium.**
Whenever all oscillators in `s : Spine.State n` are `1:1` phase-locked
(`∀ i j, (s i).phase = (s j).phase`), the spine phase-gradient drift `Spine.phaseDrift K s k`
vanishes identically for every site `k`. (Models cross-frame `1:1` alignment of shift-invariant RPS
phasors at a fixed harmonic, NOT `k:1` cross-harmonic glottal pulse locking.) -/
theorem harmonic_phase_lock_zero_spine_phaseDrift {n : ℕ}
    (K : Coupling (Fin n)) (s : Spine.State n)
    (hlock : ∀ i j : Fin n, (s i).phase = (s j).phase) (k : Fin n) :
    Spine.phaseDrift K s k = 0 := by
  unfold Spine.phaseDrift
  have hsum : ∑ j : Fin n,
      (Spine.Kr K k j + Spine.Kr K j k) * ((s k).amp : ℝ) * ((s j).amp : ℝ) *
        Real.Angle.sin ((s k).phase - (s j).phase) = 0 := by
    refine Finset.sum_eq_zero fun j _ => ?_
    rw [hlock k j, sub_self, Real.Angle.sin_zero, mul_zero]
  rw [hsum, neg_zero]

end SmoothGateAndSpineBridge

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_root_of_unity_cos_sum_eq_zero : Foundation.Meta.NodeMeta :=
  { decl := ``root_of_unity_cos_sum_eq_zero,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ROOT-OF-UNITY COSINE SUM ZERO: for N > 0, ¬(N ∣ m), and any θ ∈ ℝ, ∑_{r : Fin N} cos(2π m (r + θ) / N) = 0",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_raisedCosine_sq_lattice_sum_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``raisedCosine_sq_lattice_sum_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: periodic pitch-pulse train at constant period T₀ weighted by a (K+1)-term raised-cosine window of support N T₀"],
    title := "RAISED-COSINE WINDOW INTEGER-PERIOD LATTICE INVARIANCE: for N > 2K and any shift t₀, ∑ w_K(a, N T₀, t₀ + r T₀)² = N (a₀² + (1/2) ∑ a_{j+1}²)",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_hann_three_period_lattice_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``hann_three_period_lattice_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: 3-period Hann pitch-synchronous windowing at constant period T₀"],
    title := "HANN 3-PERIOD LATTICE INVARIANCE: ∑_{r : Fin 3} hannWin(3 T₀, t₀ + r T₀)² = 9/8 for every shift t₀",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_blackman_five_period_lattice_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``blackman_five_period_lattice_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: 5-period Blackman pitch-synchronous windowing at constant period T₀"],
    title := "BLACKMAN 5-PERIOD LATTICE INVARIANCE: ∑_{r : Fin 5} blackmanWin(5 T₀, t₀ + r T₀)² = 1523/1000 for every shift t₀",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_multiHarmonic_windowed_energy_phase_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``multiHarmonic_windowed_energy_phase_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: stationary constant-F₀ bandlimited periodic harmonic signal on an exact N-period window (N > 2K); total energy only, not per-band MCEP ripple"],
    title := "MULTI-HARMONIC TOTAL WINDOWED ENERGY PHASE INVARIANCE: for N > 2K, ∫ w_K² x² dt = ((1/2) ∫ w_K²) ∑ c_h², independent of t₀ and all phases φ_h",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_blackman_period4_ripple_witness : Foundation.Meta.NodeMeta :=
  { decl := ``blackman_period4_ripple_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: 4-period Blackman pitch-synchronous windowing at constant period T₀"],
    title := "BLACKMAN PERIOD-4 RIPPLE WITNESS: at N = 4 = 2K, Blackman squared lattice sum differs by 16/625 between t₀ = 0 and t₀ = T₀/2",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_hann_noninteger_period_ripple_witness : Foundation.Meta.NodeMeta :=
  { decl := ``hann_noninteger_period_ripple_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: non-integer 3.5-period Hann pitch-synchronous windowing at constant period T₀"],
    title := "HANN NON-INTEGER PERIOD RIPPLE WITNESS: at W = (7/2) T₀, ∫_{-W/2}^{W/2} hannWin² cos(2π t / T₀) dt = -8 T₀ / (495 π) ≠ 0",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_linearChirp_harmonic_peak_dephasing : Foundation.Meta.NodeMeta :=
  { decl := ``linearChirp_harmonic_peak_dephasing,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized linear pitch glide F₀(t) = f₀(1 + r t) analyzed with rigid one-period shift Δ = 1 / f₀"],
    title := "LINEAR-CHIRP RIGID-SHIFT PEAK DEPHASING: one-period shift at harmonic f_k yields peak phase error 2π f_k |r| / f₀² on [-1/f₀, 1/f₀]",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_rigidShift_dephasing_octave_fourfold : Foundation.Meta.NodeMeta :=
  { decl := ``rigidShift_dephasing_octave_fourfold,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized linear pitch glide F₀(t) = f₀(1 + r t) at fixed harmonic frequency f_k and fixed relative glide rate r = Ḟ₀ / f₀"],
    title := "OCTAVE FOURFOLD DEPHASING SCALING (FIXED RELATIVE GLIDE): halving f₀ ↦ f₀/2 at fixed f_k and r quadruples peak rigid-shift dephasing",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_rigidShift_dephasing_abs_slope_eightfold : Foundation.Meta.NodeMeta :=
  { decl := ``rigidShift_dephasing_abs_slope_eightfold,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized linear pitch glide F₀(t) = f₀ + a t at fixed harmonic frequency f_k and fixed absolute pitch slope a (Hz/s)"],
    title := "OCTAVE EIGHTFOLD DEPHASING SCALING (FIXED ABSOLUTE SLOPE): at fixed f_k and a = Ḟ₀, peak dephasing equals 2π f_k |a| / f₀³ and octuples when f₀ ↦ f₀/2",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_rigidShift_chirp_complete_destruction : Foundation.Meta.NodeMeta :=
  { decl := ``rigidShift_chirp_complete_destruction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: uniform-window average of noiseless linear-chirp harmonic mismatch under rigid constant-phase alignment across [-L, L]"],
    title := "UNIFORM-WINDOW RIGID-SHIFT CHIRP DESTRUCTION: when α L = π, (1/(2L)) ∫_{-L}^L (1 - cos(α t + γ)) dt = 1 for every constant alignment γ",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_rigidShift_hannSq_mismatch_at_pi : Foundation.Meta.NodeMeta :=
  { decl := ``rigidShift_hannSq_mismatch_at_pi,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Hann²-weighted BAP mismatch of a noiseless linear-chirp harmonic across [-L, L]"],
    title := "HANN²-WEIGHTED RIGID-SHIFT CHIRP MISMATCH AT α L = π: normalized Hann² mismatch equals 1 - (2/3) cos γ ≥ 1/3 for all γ",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_rigidShift_hannSq_complete_destruction_at_three_pi : Foundation.Meta.NodeMeta :=
  { decl := ``rigidShift_hannSq_complete_destruction_at_three_pi,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Hann²-weighted BAP mismatch of a noiseless linear-chirp harmonic across [-L, L]"],
    title := "HANN²-WEIGHTED RIGID-SHIFT COMPLETE DESTRUCTION AT α L = 3π: normalized Hann² mismatch equals 1 for every constant alignment γ",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_glottalPhase_bijective_of_pos_bound : Foundation.Meta.NodeMeta :=
  { decl := ``glottalPhase_bijective_of_pos_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: continuous positive pitch trajectory F₀(t) ≥ f_min > 0 defining cumulative glottal phase"],
    title := "GLOTTAL PHASE GLOBAL BIJECTIVITY: continuous F₀ with uniform positive floor f_min ≤ F₀(t) generates a bijective cumulative phase φ : ℝ → ℝ",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_phaseWarped_glottal_exact_periodic : Foundation.Meta.NodeMeta :=
  { decl := ``phaseWarped_glottal_exact_periodic,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: constant-amplitude integer-harmonic glottal source driven by continuous F₀(t) ≥ f_min > 0 (omits fixed-Hz formant amplitude modulation)"],
    title := "PHASE-WARPED GLOTTAL EXACT PERIODICITY: pulling back a constant-amplitude continuous-pitch harmonic glottal source along glottalPhase⁻¹ yields exact 2π-periodicity",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_harmonicRPS_timeShift_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``harmonicRPS_timeShift_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized stationary harmonic phasors under rigid time shift τ (windowed FFT bin leakage omitted)"],
    title := "HARMONIC RPS TIME-SHIFT INVARIANCE: (u_k e^{-i k ω₀ τ}) (u₁ e^{-i ω₀ τ})^{-k} = u_k u₁^{-k} for all τ ∈ ℝ",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_harmonicRPS_const_phase_rotation : Foundation.Meta.NodeMeta :=
  { decl := ``harmonicRPS_const_phase_rotation,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized harmonic phasors under positive-frequency constant-phase all-pass rotation exp(i ψ₀)"],
    title := "HARMONIC RPS CONSTANT-PHASE ALL-PASS ACTION: v n = e^{i ψ₀} u n scales both inverse and conjugate complex RPS at harmonic k by e^{i (1 - k) ψ₀}",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_blaschkeAllPass_unitModulus : Foundation.Meta.NodeMeta :=
  { decl := ``blaschkeAllPass_unitModulus,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: first-order real discrete all-pass filter on the unit circle |z| = 1"],
    title := "BLASCHKE ALL-PASS UNIT MODULUS: for real |a| < 1 and all ω ∈ ℝ, ‖(e^{-iω} - a) / (1 - a e^{-iω})‖ = 1",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_bilinearWarp_hasDerivAt : Foundation.Meta.NodeMeta :=
  { decl := ``bilinearWarp_hasDerivAt,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: first-order bilinear all-pass frequency warp used in Mel-cepstral (MCEP) spectral warping"],
    title := "BILINEAR WARP EXACT JACOBIAN: for |a| < 1, HasDerivAt (bilinearWarp a) ((1 - a²) / (1 + a² - 2 a cos ω)) ω",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_bilinearWarp_strictMono : Foundation.Meta.NodeMeta :=
  { decl := ``bilinearWarp_strictMono,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: first-order bilinear all-pass frequency warp used in Mel-cepstral (MCEP) spectral warping"],
    title := "BILINEAR WARP STRICT MONOTONICITY: for |a| < 1, bilinearWarp a is strictly increasing on ℝ",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_blaschkeAllPass_eq_exp_neg_bilinearWarp : Foundation.Meta.NodeMeta :=
  { decl := ``blaschkeAllPass_eq_exp_neg_bilinearWarp,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: first-order real Blaschke all-pass transfer function and bilinear frequency warp on the unit circle"],
    title := "BLASCHKE-TO-BILINEAR PHASE IDENTITY: for |a| < 1 and ω ∈ ℝ, exp(-i bilinearWarp a ω) = (e^{-iω} - a) / (1 - a e^{-iω})",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_causalFoldSpec_re_eq_realCosineSpec : Foundation.Meta.NodeMeta :=
  { decl := ``causalFoldSpec_re_eq_realCosineSpec,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: discrete factor-2 causal cepstral lifter on a 2M-point real cepstrum (open-unit-disk zero-freeness not formalized)"],
    title := "FACTOR-2 CAUSAL CEPSTRAL LIFTER LOG-MAGNITUDE PRESERVATION: (causalFoldSpec M c ω).re = realCosineSpec M c ω for all ω ∈ ℝ",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_causalFoldSpec_exp_norm_eq : Foundation.Meta.NodeMeta :=
  { decl := ``causalFoldSpec_exp_norm_eq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: discrete factor-2 causal cepstral filter on the unit circle (open-unit-disk zero-freeness not formalized)"],
    title := "FACTOR-2 CAUSAL CEPSTRAL TRANSFER MODULUS: ‖exp(causalFoldSpec M c ω)‖ = exp(realCosineSpec M c ω) for all ω ∈ ℝ",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_evenCepstrum_twoSidedDFT_eq_realCosineSpec : Foundation.Meta.NodeMeta :=
  { decl := ``evenCepstrum_twoSidedDFT_eq_realCosineSpec,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: even-symmetric 2M-point real cepstrum evaluated on the 2M-point DFT grid ω_k = π k / M"],
    title := "EVEN-SYMMETRIC CEPSTRUM TWO-SIDED DFT IDENTITY: for M > 0 and c_{2M-m} = c_m, twoSidedCepstrumDFT M c k = realCosineSpec M c (π k / M)",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_causalFoldSpec_preserves_evenDFT_magnitude : Foundation.Meta.NodeMeta :=
  { decl := ``causalFoldSpec_preserves_evenDFT_magnitude,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: discrete factor-2 causal cepstral lifter applied to an even-symmetric 2M-point real cepstrum"],
    title := "FACTOR-2 CAUSAL LIFTER PRESERVES EVEN DFT MAGNITUDE: ‖exp(causalFoldSpec M c (π k / M))‖ = ‖exp(twoSidedCepstrumDFT M c k)‖",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_causalFoldSpec_neg_inverse : Foundation.Meta.NodeMeta :=
  { decl := ``causalFoldSpec_neg_inverse,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: discrete factor-2 causal cepstral filter inverted by cepstral sign negation c ↦ -c"],
    title := "FACTOR-2 CAUSAL CEPSTRAL NEGATION INVERSE: exp(causalFoldSpec M (-c) ω) * exp(causalFoldSpec M c ω) = 1",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_harmonicSum_meanSquare_phase_invariant : Foundation.Meta.NodeMeta :=
  { decl := ``harmonicSum_meanSquare_phase_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized stationary bandlimited periodic harmonic superposition"],
    title := "MULTI-HARMONIC RMS PHASE INVARIANCE: for distinct positive integer harmonics, (1/(2π)) ∫₀^{2π} (∑ a_h cos(k_h θ + ψ_h))² dθ = (1/2) ∑ a_h²",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_twoHarmonic_quadrature_strict_peak_reduction : Foundation.Meta.NodeMeta :=
  { decl := ``twoHarmonic_quadrature_strict_peak_reduction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized stationary two-harmonic superposition under quadrature second-harmonic phasing"],
    title := "QUADRATURE STRICT PEAK REDUCTION: for a₁, a₂ > 0 and every θ ∈ ℝ, |a₁ cos θ + a₂ cos(2θ + π/2)| < a₁ + a₂",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_pole_tail_energy_ratio : Foundation.Meta.NodeMeta :=
  { decl := ``pole_tail_energy_ratio,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: isolated single causal complex pole impulse response r^n"],
    title := "CAUSAL POLE TAIL-ENERGY RATIO: for r ∈ (0, 1), (∑' n, (r²)^(n + L)) / (∑' n, (r²)^n) = r^(2L)",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_pole_truncation_duration_iff : Foundation.Meta.NodeMeta :=
  { decl := ``pole_truncation_duration_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: single-pole radius-bandwidth relation r = exp(-π B / fs)"],
    title := "CAUSAL POLE TRUNCATION DURATION THRESHOLD: exp(-π B / fs)^(2L) ≤ ε iff L / fs ≥ log(1/ε) / (2π B)",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_pole_truncation_transfer_error_bound : Foundation.Meta.NodeMeta :=
  { decl := ``pole_truncation_transfer_error_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: isolated single causal complex pole transfer function H(ω) = (1 - r e^{i(ω₀ - ω)})⁻¹"],
    title := "CAUSAL POLE UNIFORM TRUNCATION ERROR BOUND: for r ∈ [0, 1) and all ω ∈ ℝ, ‖H(ω) - H_L(ω)‖ ≤ r^L / (1 - r)",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_pole_truncation_resonance_peak_error : Foundation.Meta.NodeMeta :=
  { decl := ``pole_truncation_resonance_peak_error,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: isolated single causal complex pole at resonance ω = ω₀"],
    title := "CAUSAL POLE RESONANCE PEAK TRUNCATION ERROR: at ω = ω₀, ‖H(ω₀) - H_L(ω₀)‖ = r^L / (1 - r) and relative peak error equals r^L",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_hardThreshold_not_continuousAt : Foundation.Meta.NodeMeta :=
  { decl := ``hardThreshold_not_continuousAt,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: scalar voicing decision thresholded at c = τ"],
    title := "HARD VOICING THRESHOLD DISCONTINUITY: step gate (if c < τ then 1 else 0) is discontinuous at τ",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_clampedSmoothstep_hasDerivAt : Foundation.Meta.NodeMeta :=
  { decl := ``clampedSmoothstep_hasDerivAt,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SMOOTHSTEP EXACT DERIVATIVE: clampedSmoothstep has derivative 6u(1-u) on (0,1) and 0 outside (including at 0 and 1)",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_clampedSmoothstep_contDiff_one : Foundation.Meta.NodeMeta :=
  { decl := ``clampedSmoothstep_contDiff_one,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SMOOTHSTEP C¹ REGULARITY: clamped cubic smoothstep satisfies ContDiff ℝ 1 clampedSmoothstep",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_clampedSmoothstep_lipschitz : Foundation.Meta.NodeMeta :=
  { decl := ``clampedSmoothstep_lipschitz,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SMOOTHSTEP GLOBAL LIPSCHITZ BOUND: clamped cubic smoothstep is globally (3/2)-Lipschitz",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_seam_jump_firstDiff_energy_lower_bound : Foundation.Meta.NodeMeta :=
  { decl := ``seam_jump_firstDiff_energy_lower_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: discrete frame-to-frame parameter transition modeled by squared first-difference energy"],
    title := "SEAM-JUMP FIRST-DIFFERENCE ENERGY BOUND: any M-step transition from a to b has ∑ (x_{i+1} - x_i)² ≥ (b - a)² / M",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_harmonic_phase_lock_minimizes_spine_energy : Foundation.Meta.NodeMeta :=
  { decl := ``harmonic_phase_lock_minimizes_spine_energy,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: unit-amplitude cross-frame 1:1 shift-invariant RPS phasors at a fixed harmonic k modelled as a Rung-0 Spine state with nonnegative coupling K (NOT k:1 cross-harmonic glottal pulse locking)"],
    title := "SPINE-ROOTED CROSS-FRAME 1:1 RPS COHERENCE ENERGY MINIMUM: unit-amplitude Spine.energy K s ≥ -∑ K_ij, attained identically at 1:1 phase lock",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

def node_harmonic_phase_lock_zero_spine_phaseDrift : Foundation.Meta.NodeMeta :=
  { decl := ``harmonic_phase_lock_zero_spine_phaseDrift,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["modelling-correspondence: 1:1 cross-frame phase-locked shift-invariant RPS phasors at a fixed harmonic k modelled as a Rung-0 Spine state (NOT k:1 cross-harmonic glottal pulse locking)"],
    title := "SPINE-ROOTED CROSS-FRAME 1:1 RPS COHERENCE EQUILIBRIUM: 1:1 phase-locked oscillators have identically zero Spine.phaseDrift at every site",
    paper := "Low-Spectrum Speech Physics Lean Formalization 2026-12-03" }

end RegisteredNodes

end Foundation.Rung0.AcousticLowSpectrumPhysics
