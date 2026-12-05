/-
Rung 0 (substrate) — Discrete-Time Acoustic Tube Dynamics for Pure-Physics Speech Synthesis:
1. Discrete-Time Delayed Kelly–Lochbaum Lattice Recursion & Exact Stored-Wave Energy Balance
2. Passive Zero-Input Lyapunov Decay, All-Time Iteration Bounds & Time-Varying Tube Energy Growth
3. Convex Log-Area-Ratio (LAR) Sample-Rate Interpolation & Exact Positive-Area Profile Recovery
4. Causal Conjugate-Zero Nasal / Fricative Section (`B(z) = 1 - 2 r cos θ z⁻¹ + r² z⁻²`)

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + AcousticOscillatorSynthesis only, zero `sorry`):
1. **Discrete-Time Delayed Kelly–Lochbaum Lattice Recursion & Exact Stored-Wave Energy Balance:**
   - `tubeEnergy_nonneg`, `tubeEnergy_eq_zero_iff`, `tubeEnergy_pos_of_ne_zero`:
     For strictly positive cross-sectional areas `A : Fin (M + 1) → ℝ` (`∀ m, 0 < A m`), the
     area-weighted stored acoustic wave energy `tubeEnergy A f b = ∑ m, A m * (f m ^ 2 + b m ^ 2)`
     is strictly positive-definite (nonnegative, vanishing iff `f = 0 ∧ b = 0`).
   - `abs_areaRefl_lt_one`, `kelly_lochbaum_junction_energy_balance`:
     At every interior junction `m` with pressure reflection coefficient
     `k = (A_m - A_{m+1}) / (A_m + A_{m+1})`, `|k| < 1` and the 1-step delayed scattering update
     `f_out_{m+1} = (1 + k) f_in_m - k b_in_{m+1}`, `b_out_m = k f_in_m + (1 - k) b_in_{m+1}`
     conserves stored wave energy identically:
     `A_{m+1} f_out_{m+1}² + A_m b_out_m² = A_m f_in_m² + A_{m+1} b_in_{m+1}²`.
   - `kelly_lochbaum_step_energy_balance` & `klStep_energy_balance`:
     Summing across all `M` interior junctions proves the exact sample-by-sample stored-energy
     balance for any `M`-section delayed vocal-tract tube:
     `tubeEnergy A f_out b_out - tubeEnergy A f_in b_in =
      A_0 (f_out 0 ^ 2 - b_in 0 ^ 2) + A_M (b_out M ^ 2 - f_in M ^ 2)`.
2. **Passive Zero-Input Lyapunov Decay & Time-Varying Tube Bounded Energy Growth:**
   - `kelly_lochbaum_zeroInput_energy_le`, `kelly_lochbaum_zeroGlottis_energy_le`,
     `kelly_lochbaum_lossless_boundary_conserves_energy`:
     With passive glottal reflection `f_out 0 = r_G * b_in 0` (`|r_G| ≤ 1`, including zero input
     `r_G = 0`) and passive lip reflection `b_out M = r_L * f_in M` (`|r_L| ≤ 1`), discrete-time
     stored wave energy is non-increasing: `tubeEnergy A f_out b_out ≤ tubeEnergy A f_in b_in`,
     with exact conservation when `|r_G| = 1` and `|r_L| = 1`.
   - `kelly_lochbaum_strict_dissipation_lip`, `kelly_lochbaum_strict_dissipation_glottis`,
     `kelly_lochbaum_strict_dissipation`:
     Stored energy decays strictly (`tubeEnergy A f_out b_out < tubeEnergy A f_in b_in`) whenever
     `|r_L| < 1` with `f_in M ≠ 0` or `|r_G| < 1` with `b_in 0 ≠ 0`.
   - `kelly_lochbaum_passive_iter_energy_le`:
     Inducting over `n : ℕ` proves all-time discrete-time Lyapunov stability
     `tubeEnergy A s_n.1 s_n.2 ≤ tubeEnergy A f₀ b₀` for the iterated passive `M`-section recursion.
   - `kelly_lochbaum_timeVarying_energy_bound`, `kelly_lochbaum_timeVarying_passive_step_bound`,
     `kelly_lochbaum_timeVarying_logSlew_bound`:
     Under time-varying cross-sectional areas with `A_next m ≤ C * A_curr m` (`C ≥ 1`, or bounded
     per-sample log-area slew `|log(A_next m / A_curr m)| ≤ δ`), the post-update energy satisfies
     `tubeEnergy A_next f_out b_out ≤ C * tubeEnergy A_curr f_out b_out` (and
     `≤ C * tubeEnergy A_curr f_in b_in` for passive boundaries, `≤ exp(δ) * E_in` under log-slew).
3. **Convex Log-Area-Ratio (LAR) Sample-Rate Interpolation & Positive-Area Recovery:**
   - `tanh_half_strictMono`, `larInterp_refl_abs_lt_one`, `larInterp_mem_Icc`,
     `larInterp_refl_between`, `larInterp_refl_strictly_between`,
     `larVecInterp_refl_passivity_and_bounds`:
     `ℓ ↦ tanh(ℓ / 2)` is strictly increasing on `ℝ`; hence any convex interpolation
     `ℓ(α) = (1 - α) ℓ₀ + α ℓ₁` (`α ∈ [0, 1]`) satisfies strict passivity `|tanh(ℓ(α) / 2)| < 1`
     AND stays monotonically bracketed between `min(k₀, k₁)` and `max(k₀, k₁)` (strictly when
     `ℓ₀ ≠ ℓ₁` and `α ∈ (0, 1)`), with zero overshoot and zero stability violation.
   - `lar_step_area_pos_and_refl`, `areaFromLAR_zero`, `areaFromLAR_succ`, `areaFromLAR_pos`,
     `areaFromLAR_refl_eq_tanh_half`:
     Recovering section areas via `A_{m+1} = A_m * exp(-ℓ_m)` from any `A₀ > 0` and arbitrary LAR
     vector `ℓ : Fin M → ℝ` yields strictly positive areas everywhere whose exact pressure
     reflection coefficients equal `areaRefl A_m A_{m+1} = tanh(ℓ_m / 2)`.
4. **Causal Conjugate-Zero Nasal / Fricative Section:**
   - `zeroSection_factor`:
     Exact factorization
     `1 - 2 r cos θ e^{-iω} + r² e^{-2iω} = (1 - r e^{i(θ - ω)}) * (1 - r e^{-i(θ + ω)})`.
   - `zeroSection_at_antiformant`, `zeroSection_notch_le`, `zeroSection_notch_lt_one`,
     `zeroSection_unitCircle_exact_null`:
     At the antiformant frequency `ω = θ`, `‖zeroSection r θ θ‖ = |1 - r| * ‖1 - r e^{-2iθ}‖ ≤
     |1 - r| * (1 + |r|)`; for every `r ∈ (0, 1)`, `‖zeroSection r θ θ‖ ≤ 1 - r² < 1`, and for
     `r = 1`, `zeroSection 1 θ θ = 0` identically.
   - `zeroSection_norm_le`, `zeroSectionFIR_causal`, `zeroSectionFIR_depends_only_on_past`,
     `zeroSectionFIR_freq_response`, `zeroSectionFIR_bibo_bound`:
     Uniform frequency-domain gain bound `‖zeroSection r θ ω‖ ≤ (1 + |r|)²`, exact zero-before-onset
     causality and non-anticipation of the 3-tap FIR realization
     `y[n] = x[n] - 2 r cos θ x[n-1] + r² x[n-2]`, exact eigenfunction response to `e^{iωn}`, and
     exact `ℓ^∞` BIBO gain bound `|y[n]| ≤ (1 + |r|)² M`.

HARD BOUNDARY (do not round up):
- Proves exact deterministic algebraic, Lyapunov, order-theoretic, and complex-frequency identities
  for the idealized discrete-time Kelly–Lochbaum tube recursion, convex LAR interpolation, and
  2nd-order causal FIR zero section defined below.
- Families 1–2 upgrade the delay-free flux identity of `AcousticOscillatorSynthesis` to the
  explicit 1-step delayed discrete-time wave-buffer recursion (one half-delay per traveling wave per
  section in the standard Kelly–Lochbaum staging) with lossless walls and scalar real boundary
  reflections `r_G, r_L`; frequency-dependent radiation impedance (`Z_rad(ω)`), viscous/thermal
  wall losses, nonlinear vocal-fold self-oscillation, and floating-point quantization noise are
  outside theorem scope.
- `kelly_lochbaum_timeVarying_energy_bound` proves a multiplicative single-step energy bound
  `E_next ≤ C * E_curr` under `A_next m ≤ C * A_curr m` (and `≤ exp(δ) * E_in` under bounded
  log-area slew); it does NOT claim uniform global boundedness over unbounded time without
  sufficient boundary dissipation to dominate cumulative positive area-change rate.
- Family 3 proves strict open-interval passivity `|k_m(α)| < 1`, zero-overshoot monotonicity, and
  positive area recovery for convex LAR interpolation; perceptual smoothness of formant trajectories
  under LAR vs. LSF interpolation is NOT claimed.
- Family 4 analyzes a single isolated 2nd-order causal conjugate-zero FIR section representing an
  idealized nasal/fricative antiformant; full branched vocal-nasal acoustic coupling networks,
  pole-zero cancellation conditioning, and perceptual nasalization quality are outside theorem scope.
- Every registered `NodeMeta` node whose title invokes an acoustic/physical model carries an
  explicit `modelling-correspondence: ...` tag in `NodeMeta.imports` (purely mathematical lemmas
  carry `imports := []`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AcousticOscillatorSynthesis

set_option autoImplicit false

namespace Foundation.Rung0.AcousticTubeDynamics

open Foundation.Meta Finset
open Foundation.Rung0.AcousticOscillatorSynthesis

/-! ## 1. Discrete-Time Delayed Kelly–Lochbaum Lattice Recursion & Exact Stored-Wave Energy Balance -/

section KellyLochbaumDiscreteEnergy

/-- Area-weighted stored acoustic wave energy across an `(M + 1)`-section vocal tract:
`tubeEnergy A f b = ∑ m : Fin (M + 1), A m * (f m ^ 2 + b m ^ 2)`. -/
def tubeEnergy {M : ℕ} (A f b : Fin (M + 1) → ℝ) : ℝ :=
  ∑ m : Fin (M + 1), A m * (f m ^ 2 + b m ^ 2)

/-- Pressure-wave reflection coefficient at the junction between cross-sectional areas `A_m` and
`A_next`: `areaRefl A_m A_next = (A_m - A_next) / (A_m + A_next)`. -/
noncomputable def areaRefl (A_m A_next : ℝ) : ℝ :=
  (A_m - A_next) / (A_m + A_next)

/-- One-step discrete-time forward-wave update across `M` interior Kelly–Lochbaum junctions,
taking glottal boundary input `f_glottis` at section `0`. -/
noncomputable def klStepFwd {M : ℕ} (A f_in b_in : Fin (M + 1) → ℝ) (f_glottis : ℝ) :
    Fin (M + 1) → ℝ :=
  Fin.cons f_glottis fun m : Fin M =>
    let k := areaRefl (A m.castSucc) (A m.succ)
    (1 + k) * f_in m.castSucc - k * b_in m.succ

/-- One-step discrete-time backward-wave update across `M` interior Kelly–Lochbaum junctions,
taking lip boundary input `b_lip` at section `Fin.last M`. -/
noncomputable def klStepBwd {M : ℕ} (A f_in b_in : Fin (M + 1) → ℝ) (b_lip : ℝ) :
    Fin (M + 1) → ℝ :=
  Fin.snoc (fun m : Fin M =>
    let k := areaRefl (A m.castSucc) (A m.succ)
    k * f_in m.castSucc + (1 - k) * b_in m.succ) b_lip

/-- **Nonnegativity of Area-Weighted Stored Acoustic Wave Energy.**
For strictly positive cross-sectional areas `∀ m, 0 < A m`, `tubeEnergy A f b ≥ 0`. -/
theorem tubeEnergy_nonneg {M : ℕ} {A f b : Fin (M + 1) → ℝ}
    (hA : ∀ m : Fin (M + 1), 0 < A m) :
    0 ≤ tubeEnergy A f b := by
  unfold tubeEnergy
  exact Finset.sum_nonneg fun m _ =>
    mul_nonneg (le_of_lt (hA m)) (add_nonneg (sq_nonneg _) (sq_nonneg _))

/-- **Strict Positive-Definiteness of Stored Wave Energy (`tubeEnergy A f b = 0 ↔ f = 0 ∧ b = 0`).** -/
theorem tubeEnergy_eq_zero_iff {M : ℕ} {A f b : Fin (M + 1) → ℝ}
    (hA : ∀ m : Fin (M + 1), 0 < A m) :
    tubeEnergy A f b = 0 ↔ f = 0 ∧ b = 0 := by
  constructor
  · intro hzero
    unfold tubeEnergy at hzero
    have hterm : ∀ m : Fin (M + 1), A m * (f m ^ 2 + b m ^ 2) = 0 := fun m =>
      (Finset.sum_eq_zero_iff_of_nonneg fun i _ =>
        mul_nonneg (le_of_lt (hA i)) (add_nonneg (sq_nonneg _) (sq_nonneg _))).mp
        hzero m (Finset.mem_univ m)
    have hfb : ∀ m : Fin (M + 1), f m = 0 ∧ b m = 0 := by
      intro m
      have hsum0 : f m ^ 2 + b m ^ 2 = 0 :=
        (mul_eq_zero.mp (hterm m)).resolve_left (ne_of_gt (hA m))
      have hf0 : f m ^ 2 = 0 := by nlinarith [sq_nonneg (f m), sq_nonneg (b m)]
      have hb0 : b m ^ 2 = 0 := by nlinarith [sq_nonneg (f m), sq_nonneg (b m)]
      exact ⟨sq_eq_zero_iff.mp hf0, sq_eq_zero_iff.mp hb0⟩
    exact ⟨funext fun m => (hfb m).1, funext fun m => (hfb m).2⟩
  · rintro ⟨rfl, rfl⟩
    unfold tubeEnergy
    simp

/-- Any nonzero acoustic wave state in a positive-area tube has strictly positive stored energy. -/
theorem tubeEnergy_pos_of_ne_zero {M : ℕ} {A f b : Fin (M + 1) → ℝ}
    (hA : ∀ m : Fin (M + 1), 0 < A m) (hne : f ≠ 0 ∨ b ≠ 0) :
    0 < tubeEnergy A f b := by
  have hnn : 0 ≤ tubeEnergy A f b := tubeEnergy_nonneg hA
  refine lt_of_le_of_ne hnn fun heq => ?_
  have hzero := (tubeEnergy_eq_zero_iff hA).mp heq.symm
  rcases hne with hf | hb
  · exact hf hzero.1
  · exact hb hzero.2

/-- Strict open-interval bound `|areaRefl A_m A_next| < 1` for positive areas `A_m, A_next > 0`. -/
theorem abs_areaRefl_lt_one {A_m A_next : ℝ} (hA_m : 0 < A_m) (hA_next : 0 < A_next) :
    |areaRefl A_m A_next| < 1 := by
  unfold areaRefl
  have hsum : 0 < A_m + A_next := add_pos hA_m hA_next
  rw [abs_div, abs_of_pos hsum, div_lt_one hsum, abs_lt]
  constructor <;> linarith

/-- **Exact Single-Junction Discrete-Time Kelly–Lochbaum Stored-Energy Conservation.**
At any junction between positive cross-sectional areas `A_m, A_next > 0` with pressure reflection
coefficient `k = (A_m - A_next) / (A_m + A_next)`, the scattered outgoing waves
`f_out = (1 + k) * f_in - k * b_in` and `b_out = k * f_in + (1 - k) * b_in` satisfy the exact
area-weighted stored-energy identity (orthogonality in the `√A`-weighted metric):
  `A_next * f_out ^ 2 + A_m * b_out ^ 2 = A_m * f_in ^ 2 + A_next * b_in ^ 2`. -/
theorem kelly_lochbaum_junction_energy_balance
    {A_m A_next f_in b_in f_out b_out : ℝ}
    (hA_m : 0 < A_m) (hA_next : 0 < A_next)
    (hf : f_out = (1 + areaRefl A_m A_next) * f_in - areaRefl A_m A_next * b_in)
    (hb : b_out = areaRefl A_m A_next * f_in + (1 - areaRefl A_m A_next) * b_in) :
    A_next * f_out ^ 2 + A_m * b_out ^ 2 = A_m * f_in ^ 2 + A_next * b_in ^ 2 := by
  have hflux := kelly_lochbaum_step_area_power_conservation hA_m hA_next hf hb
  linarith

/-- **Exact `M`-Section Discrete-Time Kelly–Lochbaum Stored-Energy Balance.**
Summing `kelly_lochbaum_junction_energy_balance` over all `M` interior junctions proves that the
single-step change in total stored acoustic energy across the tube equals exact net boundary power
injected at the glottis (`0`) and lips (`Fin.last M`):
  `tubeEnergy A f_out b_out - tubeEnergy A f_in b_in =
   A 0 * (f_out 0 ^ 2 - b_in 0 ^ 2) + A (Fin.last M) * (b_out (Fin.last M) ^ 2 - f_in (Fin.last M) ^ 2)`. -/
theorem kelly_lochbaum_step_energy_balance {M : ℕ}
    (A f_in b_in f_out b_out : Fin (M + 1) → ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      f_out m.succ = (1 + k) * f_in m.castSucc - k * b_in m.succ)
    (hb : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      b_out m.castSucc = k * f_in m.castSucc + (1 - k) * b_in m.succ) :
    tubeEnergy A f_out b_out - tubeEnergy A f_in b_in =
      A 0 * (f_out 0 ^ 2 - b_in 0 ^ 2) +
      A (Fin.last M) * (b_out (Fin.last M) ^ 2 - f_in (Fin.last M) ^ 2) := by
  have hsplit : ∀ f b : Fin (M + 1) → ℝ,
      tubeEnergy A f b =
        (∑ m : Fin (M + 1), A m * f m ^ 2) + ∑ m : Fin (M + 1), A m * b m ^ 2 := by
    intro f b
    unfold tubeEnergy
    simp_rw [mul_add]
    exact Finset.sum_add_distrib
  have hout_eq :
      tubeEnergy A f_out b_out =
        A 0 * f_out 0 ^ 2 + A (Fin.last M) * b_out (Fin.last M) ^ 2 +
        ∑ m : Fin M, (A m.succ * f_out m.succ ^ 2 + A m.castSucc * b_out m.castSucc ^ 2) := by
    rw [hsplit f_out b_out,
        Fin.sum_univ_succ (fun m => A m * f_out m ^ 2),
        Fin.sum_univ_castSucc (fun m => A m * b_out m ^ 2),
        Finset.sum_add_distrib]
    ring
  have hin_eq :
      tubeEnergy A f_in b_in =
        A (Fin.last M) * f_in (Fin.last M) ^ 2 + A 0 * b_in 0 ^ 2 +
        ∑ m : Fin M, (A m.castSucc * f_in m.castSucc ^ 2 + A m.succ * b_in m.succ ^ 2) := by
    rw [hsplit f_in b_in,
        Fin.sum_univ_castSucc (fun m => A m * f_in m ^ 2),
        Fin.sum_univ_succ (fun m => A m * b_in m ^ 2),
        Finset.sum_add_distrib]
    ring
  have hsum_eq :
      (∑ m : Fin M, (A m.succ * f_out m.succ ^ 2 + A m.castSucc * b_out m.castSucc ^ 2)) =
      ∑ m : Fin M, (A m.castSucc * f_in m.castSucc ^ 2 + A m.succ * b_in m.succ ^ 2) :=
    Finset.sum_congr rfl fun m _ =>
      kelly_lochbaum_junction_energy_balance (hA m.castSucc) (hA m.succ) (hf m) (hb m)
  rw [hout_eq, hin_eq, hsum_eq]
  ring

/-- Concrete 1-step recursion form of `kelly_lochbaum_step_energy_balance` for
`klStepFwd` / `klStepBwd`. -/
theorem klStep_energy_balance {M : ℕ}
    (A f_in b_in : Fin (M + 1) → ℝ) (f_glottis b_lip : ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m) :
    tubeEnergy A (klStepFwd A f_in b_in f_glottis) (klStepBwd A f_in b_in b_lip) -
      tubeEnergy A f_in b_in =
      A 0 * (f_glottis ^ 2 - b_in 0 ^ 2) +
      A (Fin.last M) * (b_lip ^ 2 - f_in (Fin.last M) ^ 2) := by
  have hbal := kelly_lochbaum_step_energy_balance A f_in b_in
    (klStepFwd A f_in b_in f_glottis) (klStepBwd A f_in b_in b_lip) hA
    (fun m => by simp [klStepFwd])
    (fun m => by simp [klStepBwd])
  simpa [klStepFwd, klStepBwd] using hbal

end KellyLochbaumDiscreteEnergy

/-! ## 2. Passive Zero-Input Lyapunov Decay & Time-Varying Tube Bounded Energy Growth -/

section KellyLochbaumLyapunovAndTimeVarying

/-- One-step passive state transition operator for an `(M + 1)`-section Kelly–Lochbaum tube with
scalar glottal reflection `r_G` and lip reflection `r_L`. -/
noncomputable def klPassiveStep {M : ℕ} (A : Fin (M + 1) → ℝ) (r_G r_L : ℝ)
    (s : (Fin (M + 1) → ℝ) × (Fin (M + 1) → ℝ)) :
    (Fin (M + 1) → ℝ) × (Fin (M + 1) → ℝ) :=
  (klStepFwd A s.1 s.2 (r_G * s.2 0), klStepBwd A s.1 s.2 (r_L * s.1 (Fin.last M)))

/-- **Passive Zero-Input Lyapunov Decay (`E_{n+1} ≤ E_n`).**
With passive glottal boundary reflection `f_out 0 = r_G * b_in 0` (`|r_G| ≤ 1`) and passive lip
reflection `b_out (Fin.last M) = r_L * f_in (Fin.last M)` (`|r_L| ≤ 1`), discrete-time stored
acoustic energy is monotonically non-increasing at every sample step. -/
theorem kelly_lochbaum_zeroInput_energy_le {M : ℕ}
    (A f_in b_in f_out b_out : Fin (M + 1) → ℝ) (r_G r_L : ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      f_out m.succ = (1 + k) * f_in m.castSucc - k * b_in m.succ)
    (hb : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      b_out m.castSucc = k * f_in m.castSucc + (1 - k) * b_in m.succ)
    (hglott : f_out 0 = r_G * b_in 0)
    (hlip : b_out (Fin.last M) = r_L * f_in (Fin.last M))
    (hrG : |r_G| ≤ 1) (hrL : |r_L| ≤ 1) :
    tubeEnergy A f_out b_out ≤ tubeEnergy A f_in b_in := by
  have hbal := kelly_lochbaum_step_energy_balance A f_in b_in f_out b_out hA hf hb
  rw [hglott, hlip] at hbal
  have hrG_sq : r_G ^ 2 ≤ 1 := by
    have h := abs_le.mp hrG
    nlinarith
  have hrL_sq : r_L ^ 2 ≤ 1 := by
    have h := abs_le.mp hrL
    nlinarith
  have hG_nonpos : A 0 * ((r_G * b_in 0) ^ 2 - b_in 0 ^ 2) ≤ 0 := by
    have hfac : A 0 * ((r_G * b_in 0) ^ 2 - b_in 0 ^ 2) =
        -(A 0 * b_in 0 ^ 2 * (1 - r_G ^ 2)) := by ring
    rw [hfac]
    have hnn : 0 ≤ A 0 * b_in 0 ^ 2 * (1 - r_G ^ 2) :=
      mul_nonneg (mul_nonneg (le_of_lt (hA 0)) (sq_nonneg _)) (by linarith)
    linarith
  have hL_nonpos :
      A (Fin.last M) * ((r_L * f_in (Fin.last M)) ^ 2 - f_in (Fin.last M) ^ 2) ≤ 0 := by
    have hfac : A (Fin.last M) * ((r_L * f_in (Fin.last M)) ^ 2 - f_in (Fin.last M) ^ 2) =
        -(A (Fin.last M) * f_in (Fin.last M) ^ 2 * (1 - r_L ^ 2)) := by ring
    rw [hfac]
    have hnn : 0 ≤ A (Fin.last M) * f_in (Fin.last M) ^ 2 * (1 - r_L ^ 2) :=
      mul_nonneg (mul_nonneg (le_of_lt (hA (Fin.last M))) (sq_nonneg _)) (by linarith)
    linarith
  linarith

/-- Specialization of `kelly_lochbaum_zeroInput_energy_le` to an absorbing zero-input glottis
(`f_out 0 = 0`) and passive lip reflection (`|r_L| ≤ 1`). -/
theorem kelly_lochbaum_zeroGlottis_energy_le {M : ℕ}
    (A f_in b_in f_out b_out : Fin (M + 1) → ℝ) (r_L : ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      f_out m.succ = (1 + k) * f_in m.castSucc - k * b_in m.succ)
    (hb : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      b_out m.castSucc = k * f_in m.castSucc + (1 - k) * b_in m.succ)
    (hglott : f_out 0 = 0)
    (hlip : b_out (Fin.last M) = r_L * f_in (Fin.last M))
    (hrL : |r_L| ≤ 1) :
    tubeEnergy A f_out b_out ≤ tubeEnergy A f_in b_in :=
  kelly_lochbaum_zeroInput_energy_le A f_in b_in f_out b_out 0 r_L hA hf hb
    (by simp [hglott]) hlip (by norm_num) hrL

/-- **Strict Lyapunov Dissipation at a Radiating Lip Boundary (`|r_L| < 1`, `f_in M ≠ 0`).** -/
theorem kelly_lochbaum_strict_dissipation_lip {M : ℕ}
    (A f_in b_in f_out b_out : Fin (M + 1) → ℝ) (r_G r_L : ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      f_out m.succ = (1 + k) * f_in m.castSucc - k * b_in m.succ)
    (hb : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      b_out m.castSucc = k * f_in m.castSucc + (1 - k) * b_in m.succ)
    (hglott : f_out 0 = r_G * b_in 0)
    (hlip : b_out (Fin.last M) = r_L * f_in (Fin.last M))
    (hrG : |r_G| ≤ 1) (hrL : |r_L| < 1) (hfM : f_in (Fin.last M) ≠ 0) :
    tubeEnergy A f_out b_out < tubeEnergy A f_in b_in := by
  have hbal := kelly_lochbaum_step_energy_balance A f_in b_in f_out b_out hA hf hb
  rw [hglott, hlip] at hbal
  have hrG_sq : r_G ^ 2 ≤ 1 := by
    have h := abs_le.mp hrG
    nlinarith
  have hrL_sq : r_L ^ 2 < 1 := by
    have h := abs_lt.mp hrL
    nlinarith
  have hG_nonpos : A 0 * ((r_G * b_in 0) ^ 2 - b_in 0 ^ 2) ≤ 0 := by
    have hfac : A 0 * ((r_G * b_in 0) ^ 2 - b_in 0 ^ 2) =
        -(A 0 * b_in 0 ^ 2 * (1 - r_G ^ 2)) := by ring
    rw [hfac]
    have hnn : 0 ≤ A 0 * b_in 0 ^ 2 * (1 - r_G ^ 2) :=
      mul_nonneg (mul_nonneg (le_of_lt (hA 0)) (sq_nonneg _)) (by linarith)
    linarith
  have hL_neg :
      A (Fin.last M) * ((r_L * f_in (Fin.last M)) ^ 2 - f_in (Fin.last M) ^ 2) < 0 := by
    have hfac : A (Fin.last M) * ((r_L * f_in (Fin.last M)) ^ 2 - f_in (Fin.last M) ^ 2) =
        -(A (Fin.last M) * f_in (Fin.last M) ^ 2 * (1 - r_L ^ 2)) := by ring
    rw [hfac]
    have hpos : 0 < A (Fin.last M) * f_in (Fin.last M) ^ 2 * (1 - r_L ^ 2) :=
      mul_pos (mul_pos (hA (Fin.last M)) (sq_pos_of_ne_zero hfM)) (by linarith)
    linarith
  linarith

/-- **Strict Lyapunov Dissipation at a Partially Absorbing Glottal Boundary (`|r_G| < 1`, `b_in 0 ≠ 0`).** -/
theorem kelly_lochbaum_strict_dissipation_glottis {M : ℕ}
    (A f_in b_in f_out b_out : Fin (M + 1) → ℝ) (r_G r_L : ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      f_out m.succ = (1 + k) * f_in m.castSucc - k * b_in m.succ)
    (hb : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      b_out m.castSucc = k * f_in m.castSucc + (1 - k) * b_in m.succ)
    (hglott : f_out 0 = r_G * b_in 0)
    (hlip : b_out (Fin.last M) = r_L * f_in (Fin.last M))
    (hrG : |r_G| < 1) (hrL : |r_L| ≤ 1) (hb0 : b_in 0 ≠ 0) :
    tubeEnergy A f_out b_out < tubeEnergy A f_in b_in := by
  have hbal := kelly_lochbaum_step_energy_balance A f_in b_in f_out b_out hA hf hb
  rw [hglott, hlip] at hbal
  have hrG_sq : r_G ^ 2 < 1 := by
    have h := abs_lt.mp hrG
    nlinarith
  have hrL_sq : r_L ^ 2 ≤ 1 := by
    have h := abs_le.mp hrL
    nlinarith
  have hG_neg : A 0 * ((r_G * b_in 0) ^ 2 - b_in 0 ^ 2) < 0 := by
    have hfac : A 0 * ((r_G * b_in 0) ^ 2 - b_in 0 ^ 2) =
        -(A 0 * b_in 0 ^ 2 * (1 - r_G ^ 2)) := by ring
    rw [hfac]
    have hpos : 0 < A 0 * b_in 0 ^ 2 * (1 - r_G ^ 2) :=
      mul_pos (mul_pos (hA 0) (sq_pos_of_ne_zero hb0)) (by linarith)
    linarith
  have hL_nonpos :
      A (Fin.last M) * ((r_L * f_in (Fin.last M)) ^ 2 - f_in (Fin.last M) ^ 2) ≤ 0 := by
    have hfac : A (Fin.last M) * ((r_L * f_in (Fin.last M)) ^ 2 - f_in (Fin.last M) ^ 2) =
        -(A (Fin.last M) * f_in (Fin.last M) ^ 2 * (1 - r_L ^ 2)) := by ring
    rw [hfac]
    have hnn : 0 ≤ A (Fin.last M) * f_in (Fin.last M) ^ 2 * (1 - r_L ^ 2) :=
      mul_nonneg (mul_nonneg (le_of_lt (hA (Fin.last M))) (sq_nonneg _)) (by linarith)
    linarith
  linarith

/-- **Strict Passive Boundary Dissipation (Lip or Glottis).**
If either boundary is strictly passive with a nonzero incident wave, stored tube energy strictly
decreases in one step. -/
theorem kelly_lochbaum_strict_dissipation {M : ℕ}
    (A f_in b_in f_out b_out : Fin (M + 1) → ℝ) (r_G r_L : ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      f_out m.succ = (1 + k) * f_in m.castSucc - k * b_in m.succ)
    (hb : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      b_out m.castSucc = k * f_in m.castSucc + (1 - k) * b_in m.succ)
    (hglott : f_out 0 = r_G * b_in 0)
    (hlip : b_out (Fin.last M) = r_L * f_in (Fin.last M))
    (hrG : |r_G| ≤ 1) (hrL : |r_L| ≤ 1)
    (hdiss : (|r_L| < 1 ∧ f_in (Fin.last M) ≠ 0) ∨ (|r_G| < 1 ∧ b_in 0 ≠ 0)) :
    tubeEnergy A f_out b_out < tubeEnergy A f_in b_in := by
  rcases hdiss with ⟨hrL_lt, hfM⟩ | ⟨hrG_lt, hb0⟩
  · exact kelly_lochbaum_strict_dissipation_lip A f_in b_in f_out b_out r_G r_L
      hA hf hb hglott hlip hrG hrL_lt hfM
  · exact kelly_lochbaum_strict_dissipation_glottis A f_in b_in f_out b_out r_G r_L
      hA hf hb hglott hlip hrG_lt hrL hb0

/-- **Conservative Limit Under Lossless Reflecting Boundaries (`|r_G| = 1`, `|r_L| = 1`).** -/
theorem kelly_lochbaum_lossless_boundary_conserves_energy {M : ℕ}
    (A f_in b_in f_out b_out : Fin (M + 1) → ℝ) (r_G r_L : ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m)
    (hf : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      f_out m.succ = (1 + k) * f_in m.castSucc - k * b_in m.succ)
    (hb : ∀ m : Fin M,
      let k := areaRefl (A m.castSucc) (A m.succ)
      b_out m.castSucc = k * f_in m.castSucc + (1 - k) * b_in m.succ)
    (hglott : f_out 0 = r_G * b_in 0)
    (hlip : b_out (Fin.last M) = r_L * f_in (Fin.last M))
    (hrG : |r_G| = 1) (hrL : |r_L| = 1) :
    tubeEnergy A f_out b_out = tubeEnergy A f_in b_in := by
  have hbal := kelly_lochbaum_step_energy_balance A f_in b_in f_out b_out hA hf hb
  have hrG_sq : r_G ^ 2 = 1 := by rw [← sq_abs, hrG, one_pow]
  have hrL_sq : r_L ^ 2 = 1 := by rw [← sq_abs, hrL, one_pow]
  rw [hglott, hlip] at hbal
  have h1 : (r_G * b_in 0) ^ 2 - b_in 0 ^ 2 = 0 := by
    calc (r_G * b_in 0) ^ 2 - b_in 0 ^ 2 = (r_G ^ 2 - 1) * b_in 0 ^ 2 := by ring
      _ = 0 := by rw [hrG_sq]; ring
  have h2 : (r_L * f_in (Fin.last M)) ^ 2 - f_in (Fin.last M) ^ 2 = 0 := by
    calc (r_L * f_in (Fin.last M)) ^ 2 - f_in (Fin.last M) ^ 2
        = (r_L ^ 2 - 1) * f_in (Fin.last M) ^ 2 := by ring
      _ = 0 := by rw [hrL_sq]; ring
  rw [h1, h2] at hbal
  linarith

/-- **All-Time `n`-Step Discrete-Time Lyapunov Stability of the Passive Kelly–Lochbaum Lattice.**
For any `n : ℕ`, iterating the passive discrete-time update `klPassiveStep A r_G r_L` with
`|r_G| ≤ 1` and `|r_L| ≤ 1` keeps total stored energy bounded by the initial energy
`tubeEnergy A f₀ b₀`. -/
theorem kelly_lochbaum_passive_iter_energy_le {M : ℕ}
    (A f₀ b₀ : Fin (M + 1) → ℝ) (r_G r_L : ℝ)
    (hA : ∀ m : Fin (M + 1), 0 < A m) (hrG : |r_G| ≤ 1) (hrL : |r_L| ≤ 1) (n : ℕ) :
    let s := (klPassiveStep A r_G r_L)^[n] (f₀, b₀)
    tubeEnergy A s.1 s.2 ≤ tubeEnergy A f₀ b₀ := by
  induction n with
  | zero => simp
  | succ k ih =>
    simp only [Function.iterate_succ_apply']
    set prev := (klPassiveStep A r_G r_L)^[k] (f₀, b₀)
    have hstep :
        tubeEnergy A (klPassiveStep A r_G r_L prev).1 (klPassiveStep A r_G r_L prev).2 ≤
          tubeEnergy A prev.1 prev.2 := by
      unfold klPassiveStep
      exact kelly_lochbaum_zeroInput_energy_le A prev.1 prev.2
        (klStepFwd A prev.1 prev.2 (r_G * prev.2 0))
        (klStepBwd A prev.1 prev.2 (r_L * prev.1 (Fin.last M)))
        r_G r_L hA
        (fun m => by simp [klStepFwd])
        (fun m => by simp [klStepBwd])
        (by simp [klStepFwd])
        (by simp [klStepBwd])
        hrG hrL
    exact le_trans hstep ih

/-- **Time-Varying Tube Energy Re-Weighting Bound.**
When vocal-tract cross-sectional areas transition from `A_curr` to `A_next` with uniform ratio
bound `A_next m ≤ C * A_curr m` (`C ≥ 1`), the stored energy measured in the new area metric obeys
`tubeEnergy A_next f_out b_out ≤ C * tubeEnergy A_curr f_out b_out`. -/
theorem kelly_lochbaum_timeVarying_energy_bound {M : ℕ}
    (A_curr A_next f_out b_out : Fin (M + 1) → ℝ) {C : ℝ} (_hC : 1 ≤ C)
    (hA_ratio : ∀ m : Fin (M + 1), A_next m ≤ C * A_curr m) :
    tubeEnergy A_next f_out b_out ≤ C * tubeEnergy A_curr f_out b_out := by
  unfold tubeEnergy
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun m _ => ?_
  have hsq_nn : 0 ≤ f_out m ^ 2 + b_out m ^ 2 := add_nonneg (sq_nonneg _) (sq_nonneg _)
  have hmul := mul_le_mul_of_nonneg_right (hA_ratio m) hsq_nn
  linarith

/-- **Time-Varying Passive Kelly–Lochbaum Step Energy Growth Bound.**
Combining passive scattering under `A_curr` with smooth area update `A_next m ≤ C * A_curr m`
(`C ≥ 1`) guarantees `tubeEnergy A_next f_out b_out ≤ C * tubeEnergy A_curr f_in b_in`. -/
theorem kelly_lochbaum_timeVarying_passive_step_bound {M : ℕ}
    (A_curr A_next f_in b_in f_out b_out : Fin (M + 1) → ℝ) (r_G r_L C : ℝ)
    (hA_curr : ∀ m : Fin (M + 1), 0 < A_curr m)
    (hC : 1 ≤ C)
    (hA_ratio : ∀ m : Fin (M + 1), A_next m ≤ C * A_curr m)
    (hf : ∀ m : Fin M,
      let k := areaRefl (A_curr m.castSucc) (A_curr m.succ)
      f_out m.succ = (1 + k) * f_in m.castSucc - k * b_in m.succ)
    (hb : ∀ m : Fin M,
      let k := areaRefl (A_curr m.castSucc) (A_curr m.succ)
      b_out m.castSucc = k * f_in m.castSucc + (1 - k) * b_in m.succ)
    (hglott : f_out 0 = r_G * b_in 0)
    (hlip : b_out (Fin.last M) = r_L * f_in (Fin.last M))
    (hrG : |r_G| ≤ 1) (hrL : |r_L| ≤ 1) :
    tubeEnergy A_next f_out b_out ≤ C * tubeEnergy A_curr f_in b_in := by
  have h1 := kelly_lochbaum_timeVarying_energy_bound A_curr A_next f_out b_out hC hA_ratio
  have h2 := kelly_lochbaum_zeroInput_energy_le A_curr f_in b_in f_out b_out r_G r_L
    hA_curr hf hb hglott hlip hrG hrL
  have hC_nn : 0 ≤ C := by linarith
  exact le_trans h1 (mul_le_mul_of_nonneg_left h2 hC_nn)

/-- **Log-Area Slew-Rate Energy Growth Bound (`exp(δ)` Envelope).**
If positive areas change with bounded per-sample log-area slew
`|Real.log (A_next m / A_curr m)| ≤ δ` (`δ ≥ 0`), then `A_next m ≤ Real.exp δ * A_curr m` and
`tubeEnergy A_next f_out b_out ≤ Real.exp δ * tubeEnergy A_curr f_out b_out`. -/
theorem kelly_lochbaum_timeVarying_logSlew_bound {M : ℕ}
    (A_curr A_next f_out b_out : Fin (M + 1) → ℝ) {δ : ℝ} (hδ : 0 ≤ δ)
    (hA_curr : ∀ m : Fin (M + 1), 0 < A_curr m)
    (hA_next : ∀ m : Fin (M + 1), 0 < A_next m)
    (hslew : ∀ m : Fin (M + 1), |Real.log (A_next m / A_curr m)| ≤ δ) :
    tubeEnergy A_next f_out b_out ≤ Real.exp δ * tubeEnergy A_curr f_out b_out := by
  have hC : 1 ≤ Real.exp δ := Real.one_le_exp hδ
  refine kelly_lochbaum_timeVarying_energy_bound A_curr A_next f_out b_out hC fun m => ?_
  have hlog_le : Real.log (A_next m / A_curr m) ≤ δ := (abs_le.mp (hslew m)).2
  have hdiv_le : A_next m / A_curr m ≤ Real.exp δ := by
    have hpos : 0 < A_next m / A_curr m := div_pos (hA_next m) (hA_curr m)
    rw [← Real.exp_log hpos]
    exact Real.exp_le_exp.mpr hlog_le
  exact (div_le_iff₀ (hA_curr m)).mp hdiv_le

end KellyLochbaumLyapunovAndTimeVarying

/-! ## 3. Convex Log-Area-Ratio (LAR) Sample-Rate Interpolation & Positive-Area Recovery -/

section ConvexLARInterpolation

/-- Linear / convex Log-Area-Ratio (LAR) sample-rate interpolation:
`larInterp ℓ₀ ℓ₁ α = (1 - α) * ℓ₀ + α * ℓ₁`. -/
def larInterp (ℓ₀ ℓ₁ α : ℝ) : ℝ :=
  (1 - α) * ℓ₀ + α * ℓ₁

/-- Exact positive cross-sectional area profile recovered from glottal area `A₀` and LAR vector
`ℓ : Fin M → ℝ`: `A_i = A₀ * exp(- ∑_{j < i} ℓ_j)`. -/
noncomputable def areaFromLAR {M : ℕ} (A₀ : ℝ) (ℓ : Fin M → ℝ) : Fin (M + 1) → ℝ :=
  fun i => A₀ * Real.exp (- ∑ j : Fin M, if (j : ℕ) < (i : ℕ) then ℓ j else 0)

/-- **Strict Monotonicity of the LAR-to-Reflection Map `ℓ ↦ tanh(ℓ / 2)`.** -/
theorem tanh_half_strictMono : StrictMono (fun ℓ : ℝ => Real.tanh (ℓ / 2)) := by
  intro ℓ₁ ℓ₂ hlt
  dsimp only
  rw [tanh_half_eq_exp_sub_div_add, tanh_half_eq_exp_sub_div_add]
  have h1 : 0 < Real.exp ℓ₁ + 1 := add_pos (Real.exp_pos ℓ₁) one_pos
  have h2 : 0 < Real.exp ℓ₂ + 1 := add_pos (Real.exp_pos ℓ₂) one_pos
  have hexp : Real.exp ℓ₁ < Real.exp ℓ₂ := Real.exp_lt_exp.mpr hlt
  rw [div_lt_div_iff₀ h1 h2]
  nlinarith

/-- **Unconditional Strict Passivity of Any Convex LAR Interpolation (`|tanh(ℓ(α) / 2)| < 1`).** -/
theorem larInterp_refl_abs_lt_one (ℓ₀ ℓ₁ α : ℝ) :
    |Real.tanh (larInterp ℓ₀ ℓ₁ α / 2)| < 1 :=
  abs_tanh_half_lt_one (larInterp ℓ₀ ℓ₁ α)

/-- Convex interpolation `larInterp ℓ₀ ℓ₁ α` stays inside `[min ℓ₀ ℓ₁, max ℓ₀ ℓ₁]` for `α ∈ [0, 1]`. -/
theorem larInterp_mem_Icc (ℓ₀ ℓ₁ : ℝ) {α : ℝ} (hα0 : 0 ≤ α) (hα1 : α ≤ 1) :
    min ℓ₀ ℓ₁ ≤ larInterp ℓ₀ ℓ₁ α ∧ larInterp ℓ₀ ℓ₁ α ≤ max ℓ₀ ℓ₁ := by
  unfold larInterp
  have h1m : 0 ≤ 1 - α := by linarith
  constructor
  · have h0 : (1 - α) * min ℓ₀ ℓ₁ ≤ (1 - α) * ℓ₀ := mul_le_mul_of_nonneg_left (min_le_left _ _) h1m
    have h1 : α * min ℓ₀ ℓ₁ ≤ α * ℓ₁ := mul_le_mul_of_nonneg_left (min_le_right _ _) hα0
    linarith
  · have h0 : (1 - α) * ℓ₀ ≤ (1 - α) * max ℓ₀ ℓ₁ := mul_le_mul_of_nonneg_left (le_max_left _ _) h1m
    have h1 : α * ℓ₁ ≤ α * max ℓ₀ ℓ₁ := mul_le_mul_of_nonneg_left (le_max_right _ _) hα0
    linarith

/-- **Zero-Overshoot Monotone Reflection Bracketing Under Convex LAR Interpolation.**
For any `ℓ₀, ℓ₁ ∈ ℝ` and `α ∈ [0, 1]`, the interpolated reflection coefficient
`k(α) = tanh(((1 - α) ℓ₀ + α ℓ₁) / 2)` stays monotonically between `min(k₀, k₁)` and `max(k₀, k₁)`. -/
theorem larInterp_refl_between (ℓ₀ ℓ₁ : ℝ) {α : ℝ} (hα0 : 0 ≤ α) (hα1 : α ≤ 1) :
    min (Real.tanh (ℓ₀ / 2)) (Real.tanh (ℓ₁ / 2)) ≤ Real.tanh (larInterp ℓ₀ ℓ₁ α / 2) ∧
    Real.tanh (larInterp ℓ₀ ℓ₁ α / 2) ≤ max (Real.tanh (ℓ₀ / 2)) (Real.tanh (ℓ₁ / 2)) := by
  have hmem := larInterp_mem_Icc ℓ₀ ℓ₁ hα0 hα1
  have hmono : Monotone (fun ℓ : ℝ => Real.tanh (ℓ / 2)) := tanh_half_strictMono.monotone
  constructor
  · rw [← Monotone.map_min hmono]
    exact hmono hmem.1
  · rw [← Monotone.map_max hmono]
    exact hmono hmem.2

/-- **Strict Interior Monotone Bracketing for Distinct LAR Endpoints.**
If `ℓ₀ ≠ ℓ₁` and `α ∈ (0, 1)`, `k(α) = tanh(larInterp ℓ₀ ℓ₁ α / 2)` lies STRICTLY between
`min(k₀, k₁)` and `max(k₀, k₁)`. -/
theorem larInterp_refl_strictly_between {ℓ₀ ℓ₁ α : ℝ} (hne : ℓ₀ ≠ ℓ₁)
    (hα0 : 0 < α) (hα1 : α < 1) :
    min (Real.tanh (ℓ₀ / 2)) (Real.tanh (ℓ₁ / 2)) < Real.tanh (larInterp ℓ₀ ℓ₁ α / 2) ∧
    Real.tanh (larInterp ℓ₀ ℓ₁ α / 2) < max (Real.tanh (ℓ₀ / 2)) (Real.tanh (ℓ₁ / 2)) := by
  have hmono := tanh_half_strictMono
  have h1m : 0 < 1 - α := by linarith
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · have hlo : ℓ₀ < larInterp ℓ₀ ℓ₁ α := by unfold larInterp; nlinarith
    have hhi : larInterp ℓ₀ ℓ₁ α < ℓ₁ := by unfold larInterp; nlinarith
    have hk_lt : Real.tanh (ℓ₀ / 2) < Real.tanh (ℓ₁ / 2) := hmono hlt
    rw [min_eq_left (le_of_lt hk_lt), max_eq_right (le_of_lt hk_lt)]
    exact ⟨hmono hlo, hmono hhi⟩
  · have hlo : ℓ₁ < larInterp ℓ₀ ℓ₁ α := by unfold larInterp; nlinarith
    have hhi : larInterp ℓ₀ ℓ₁ α < ℓ₀ := by unfold larInterp; nlinarith
    have hk_lt : Real.tanh (ℓ₁ / 2) < Real.tanh (ℓ₀ / 2) := hmono hgt
    rw [min_eq_right (le_of_lt hk_lt), max_eq_left (le_of_lt hk_lt)]
    exact ⟨hmono hlo, hmono hhi⟩

/-- **Vector-Valued Sample-Rate LAR Interpolation: Simultaneous Strict Passivity & Zero Overshoot.** -/
theorem larVecInterp_refl_passivity_and_bounds {M : ℕ} (ℓ₀ ℓ₁ : Fin M → ℝ)
    {α : ℝ} (hα0 : 0 ≤ α) (hα1 : α ≤ 1) (m : Fin M) :
    |Real.tanh (larInterp (ℓ₀ m) (ℓ₁ m) α / 2)| < 1 ∧
    min (Real.tanh (ℓ₀ m / 2)) (Real.tanh (ℓ₁ m / 2)) ≤
      Real.tanh (larInterp (ℓ₀ m) (ℓ₁ m) α / 2) ∧
    Real.tanh (larInterp (ℓ₀ m) (ℓ₁ m) α / 2) ≤
      max (Real.tanh (ℓ₀ m / 2)) (Real.tanh (ℓ₁ m / 2)) := by
  have hb := larInterp_refl_between (ℓ₀ m) (ℓ₁ m) hα0 hα1
  exact ⟨larInterp_refl_abs_lt_one (ℓ₀ m) (ℓ₁ m) α, hb.1, hb.2⟩

/-- **Single-Step Exact Positive-Area Recovery from LAR.**
For `A_m > 0` and any `ℓ_m ∈ ℝ`, setting `A_next = A_m * exp(-ℓ_m)` satisfies `A_next > 0` and
exact pressure reflection identity `areaRefl A_m A_next = tanh(ℓ_m / 2)`. -/
theorem lar_step_area_pos_and_refl {A_m : ℝ} (hA_m : 0 < A_m) (ℓ_m : ℝ) :
    let A_next := A_m * Real.exp (-ℓ_m)
    0 < A_next ∧ areaRefl A_m A_next = Real.tanh (ℓ_m / 2) := by
  intro A_next
  have hexp_pos : 0 < Real.exp (-ℓ_m) := Real.exp_pos (-ℓ_m)
  have hnext_pos : 0 < A_next := mul_pos hA_m hexp_pos
  refine ⟨hnext_pos, ?_⟩
  unfold areaRefl
  rw [tanh_half_eq_exp_sub_div_add]
  have hsum1 : A_m + A_next ≠ 0 := ne_of_gt (add_pos hA_m hnext_pos)
  have hsum2 : Real.exp ℓ_m + 1 ≠ 0 := ne_of_gt (add_pos (Real.exp_pos ℓ_m) one_pos)
  have hprod : Real.exp (-ℓ_m) * Real.exp ℓ_m = 1 := by
    rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
  rw [div_eq_div_iff hsum1 hsum2]
  dsimp only [A_next]
  calc (A_m - A_m * Real.exp (-ℓ_m)) * (Real.exp ℓ_m + 1)
      = A_m * (Real.exp ℓ_m + 1 - Real.exp (-ℓ_m) * Real.exp ℓ_m - Real.exp (-ℓ_m)) := by ring
    _ = A_m * (Real.exp ℓ_m - Real.exp (-ℓ_m)) := by rw [hprod]; ring
    _ = A_m * (Real.exp ℓ_m - 1 + Real.exp (-ℓ_m) * Real.exp ℓ_m - Real.exp (-ℓ_m)) := by
          rw [hprod]; ring
    _ = (Real.exp ℓ_m - 1) * (A_m + A_m * Real.exp (-ℓ_m)) := by ring

/-- Glottal boundary value of `areaFromLAR`: `areaFromLAR A₀ ℓ 0 = A₀`. -/
theorem areaFromLAR_zero {M : ℕ} (A₀ : ℝ) (ℓ : Fin M → ℝ) :
    areaFromLAR A₀ ℓ 0 = A₀ := by
  unfold areaFromLAR
  simp

/-- Recursive section-to-section step law of `areaFromLAR`:
`areaFromLAR A₀ ℓ m.succ = areaFromLAR A₀ ℓ m.castSucc * exp(-ℓ m)`. -/
theorem areaFromLAR_succ {M : ℕ} (A₀ : ℝ) (ℓ : Fin M → ℝ) (m : Fin M) :
    areaFromLAR A₀ ℓ m.succ = areaFromLAR A₀ ℓ m.castSucc * Real.exp (-ℓ m) := by
  unfold areaFromLAR
  rw [mul_assoc, ← Real.exp_add]
  congr 2
  have hsum :
      (∑ j : Fin M, if (j : ℕ) < (m.succ : ℕ) then ℓ j else 0) =
      (∑ j : Fin M, if (j : ℕ) < (m.castSucc : ℕ) then ℓ j else 0) + ℓ m := by
    have hsplit : ∀ j : Fin M,
        (if (j : ℕ) < (m.succ : ℕ) then ℓ j else 0) =
          (if (j : ℕ) < (m.castSucc : ℕ) then ℓ j else 0) + (if j = m then ℓ j else 0) := by
      intro j
      simp only [Fin.val_succ, Fin.val_castSucc]
      by_cases hjm : j = m
      · subst hjm
        simp
      · have hval_ne : (j : ℕ) ≠ (m : ℕ) := fun h => hjm (Fin.ext h)
        by_cases hlt : (j : ℕ) < (m : ℕ)
        · have hlt' : (j : ℕ) < (m : ℕ) + 1 := by omega
          simp [hjm, hlt, hlt']
        · have hlt' : ¬ ((j : ℕ) < (m : ℕ) + 1) := by omega
          simp [hjm, hlt, hlt']
    simp_rw [hsplit]
    rw [Finset.sum_add_distrib, Finset.sum_ite_eq']
    simp
  rw [hsum]
  ring

/-- **Strict Positivity of the Recovered Vocal-Tract Area Profile (`areaFromLAR A₀ ℓ i > 0`).** -/
theorem areaFromLAR_pos {M : ℕ} {A₀ : ℝ} (hA₀ : 0 < A₀) (ℓ : Fin M → ℝ) (i : Fin (M + 1)) :
    0 < areaFromLAR A₀ ℓ i :=
  mul_pos hA₀ (Real.exp_pos _)

/-- **Exact Reflection Consistency of Recovered Area Profile (`areaRefl A_m A_{m+1} = tanh(ℓ_m / 2)`).** -/
theorem areaFromLAR_refl_eq_tanh_half {M : ℕ} {A₀ : ℝ} (hA₀ : 0 < A₀)
    (ℓ : Fin M → ℝ) (m : Fin M) :
    areaRefl (areaFromLAR A₀ ℓ m.castSucc) (areaFromLAR A₀ ℓ m.succ) = Real.tanh (ℓ m / 2) := by
  rw [areaFromLAR_succ]
  exact (lar_step_area_pos_and_refl (areaFromLAR_pos hA₀ ℓ m.castSucc) (ℓ m)).2

end ConvexLARInterpolation

/-! ## 4. Causal Conjugate-Zero Nasal / Fricative Section -/

section CausalConjugateZeroSection

/-- Causal 2nd-order conjugate-zero transfer function on the unit circle (`z = e^{iω}`):
`zeroSection r θ ω = 1 - 2 r cos θ e^{-iω} + r² e^{-2iω}`. -/
noncomputable def zeroSection (r θ ω : ℝ) : ℂ :=
  1 - 2 * (r : ℂ) * (Real.cos θ : ℂ) * Complex.exp (-Complex.I * (ω : ℂ)) +
    (r : ℂ) ^ 2 * Complex.exp (-2 * Complex.I * (ω : ℂ))

/-- Causal 3-tap FIR time-domain realization of the conjugate-zero section:
`y[n] = x[n] - 2 r cos θ x[n - 1] + r² x[n - 2]`. -/
noncomputable def zeroSectionFIR (r θ : ℝ) (x : ℤ → ℝ) (n : ℤ) : ℝ :=
  x n - 2 * r * Real.cos θ * x (n - 1) + r ^ 2 * x (n - 2)

/-- Complex-valued 3-tap FIR operator for exact eigenfunction / frequency-response analysis. -/
noncomputable def zeroSectionFIRComplex (r θ : ℝ) (x : ℤ → ℂ) (n : ℤ) : ℂ :=
  x n - 2 * (r : ℂ) * (Real.cos θ : ℂ) * x (n - 1) + (r : ℂ) ^ 2 * x (n - 2)

/-- **Exact Conjugate-Zero Factorization of `zeroSection`.**
For all `r, θ, ω ∈ ℝ`:
  `1 - 2 r cos θ e^{-iω} + r² e^{-2iω} = (1 - r e^{i(θ - ω)}) * (1 - r e^{-i(θ + ω)})`. -/
theorem zeroSection_factor (r θ ω : ℝ) :
    zeroSection r θ ω =
      (1 - (r : ℂ) * Complex.exp (Complex.I * ((θ - ω : ℝ) : ℂ))) *
      (1 - (r : ℂ) * Complex.exp (-Complex.I * ((θ + ω : ℝ) : ℂ))) := by
  unfold zeroSection
  have hcos :
      Complex.exp (Complex.I * (θ : ℂ)) + Complex.exp (-Complex.I * (θ : ℂ)) =
        2 * (Real.cos θ : ℂ) := by
    have hc := Complex.cos (θ : ℂ)
    rw [Complex.ofReal_cos, Complex.cos]
    have h1 : (θ : ℂ) * Complex.I = Complex.I * (θ : ℂ) := mul_comm _ _
    have h2 : -(θ : ℂ) * Complex.I = -Complex.I * (θ : ℂ) := by ring
    rw [h1, h2]
    ring
  have he1 :
      Complex.exp (Complex.I * ((θ - ω : ℝ) : ℂ)) =
        Complex.exp (Complex.I * (θ : ℂ)) * Complex.exp (-Complex.I * (ω : ℂ)) := by
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  have he2 :
      Complex.exp (-Complex.I * ((θ + ω : ℝ) : ℂ)) =
        Complex.exp (-Complex.I * (θ : ℂ)) * Complex.exp (-Complex.I * (ω : ℂ)) := by
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  have hprod :
      Complex.exp (Complex.I * ((θ - ω : ℝ) : ℂ)) *
        Complex.exp (-Complex.I * ((θ + ω : ℝ) : ℂ)) =
      Complex.exp (-2 * Complex.I * (ω : ℂ)) := by
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  have hsum :
      Complex.exp (Complex.I * ((θ - ω : ℝ) : ℂ)) +
        Complex.exp (-Complex.I * ((θ + ω : ℝ) : ℂ)) =
      2 * (Real.cos θ : ℂ) * Complex.exp (-Complex.I * (ω : ℂ)) := by
    rw [he1, he2, ← add_mul, hcos]
  calc 1 - 2 * (r : ℂ) * (Real.cos θ : ℂ) * Complex.exp (-Complex.I * (ω : ℂ)) +
        (r : ℂ) ^ 2 * Complex.exp (-2 * Complex.I * (ω : ℂ))
      = 1 - (r : ℂ) * (2 * (Real.cos θ : ℂ) * Complex.exp (-Complex.I * (ω : ℂ))) +
        (r : ℂ) ^ 2 * Complex.exp (-2 * Complex.I * (ω : ℂ)) := by ring
    _ = 1 - (r : ℂ) * (Complex.exp (Complex.I * ((θ - ω : ℝ) : ℂ)) +
          Complex.exp (-Complex.I * ((θ + ω : ℝ) : ℂ))) +
        (r : ℂ) ^ 2 * (Complex.exp (Complex.I * ((θ - ω : ℝ) : ℂ)) *
          Complex.exp (-Complex.I * ((θ + ω : ℝ) : ℂ))) := by rw [hsum, hprod]
    _ = (1 - (r : ℂ) * Complex.exp (Complex.I * ((θ - ω : ℝ) : ℂ))) *
        (1 - (r : ℂ) * Complex.exp (-Complex.I * ((θ + ω : ℝ) : ℂ))) := by ring

/-- **Exact Antiformant Notch Magnitude at `ω = θ`.**
`‖zeroSection r θ θ‖ = |1 - r| * ‖1 - r e^{-2iθ}‖`. -/
theorem zeroSection_at_antiformant (r θ : ℝ) :
    ‖zeroSection r θ θ‖ =
      |1 - r| * ‖(1 : ℂ) - (r : ℂ) * Complex.exp (-2 * Complex.I * (θ : ℂ))‖ := by
  rw [zeroSection_factor, norm_mul]
  have h1 : (1 : ℂ) - (r : ℂ) * Complex.exp (Complex.I * ((θ - θ : ℝ) : ℂ)) =
      ((1 - r : ℝ) : ℂ) := by
    simp
  have h2 : -Complex.I * ((θ + θ : ℝ) : ℂ) = -2 * Complex.I * (θ : ℂ) := by
    push_cast
    ring
  rw [h1, h2, Complex.norm_real, Real.norm_eq_abs]

/-- Antiformant notch magnitude upper bound `‖zeroSection r θ θ‖ ≤ |1 - r| * (1 + |r|)`. -/
theorem zeroSection_notch_le (r θ : ℝ) :
    ‖zeroSection r θ θ‖ ≤ |1 - r| * (1 + |r|) := by
  rw [zeroSection_at_antiformant]
  refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
  have hexp_norm : ‖Complex.exp (-2 * Complex.I * (θ : ℂ))‖ = 1 := by
    have harg : -2 * Complex.I * (θ : ℂ) = ((-2 * θ : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [harg, Complex.norm_exp_ofReal_mul_I]
  calc ‖(1 : ℂ) - (r : ℂ) * Complex.exp (-2 * Complex.I * (θ : ℂ))‖
      ≤ ‖(1 : ℂ)‖ + ‖(r : ℂ) * Complex.exp (-2 * Complex.I * (θ : ℂ))‖ := norm_sub_le _ _
    _ = 1 + |r| := by
        rw [norm_one, norm_mul, Complex.norm_real, Real.norm_eq_abs, hexp_norm, mul_one]

/-- **Strict Antiformant Notch Attenuation (`‖zeroSection r θ θ‖ ≤ 1 - r² < 1`).**
For any strictly inside-unit-circle zero radius `0 < r < 1` and ANY antiformant angle `θ ∈ ℝ`,
the transfer function strictly attenuates at `ω = θ` with `‖zeroSection r θ θ‖ ≤ 1 - r² < 1`. -/
theorem zeroSection_notch_lt_one {r : ℝ} (hr0 : 0 < r) (hr1 : r < 1) (θ : ℝ) :
    ‖zeroSection r θ θ‖ ≤ 1 - r ^ 2 ∧ ‖zeroSection r θ θ‖ < 1 := by
  have hle := zeroSection_notch_le r θ
  rw [abs_of_pos (sub_pos.mpr hr1), abs_of_pos hr0] at hle
  have hprod : (1 - r) * (1 + r) = 1 - r ^ 2 := by ring
  rw [hprod] at hle
  exact ⟨hle, lt_of_le_of_lt hle (by nlinarith)⟩

/-- **Exact Unit-Circle Antiformant Null (`r = 1`).**
When the conjugate zero lies on the unit circle (`r = 1`), the transfer response vanishes
identically at `ω = θ`. -/
theorem zeroSection_unitCircle_exact_null (θ : ℝ) :
    zeroSection 1 θ θ = 0 := by
  rw [zeroSection_factor]
  simp

/-- **Uniform Bounded-Gain Passivity of the Conjugate-Zero Section (`‖B(e^{iω})‖ ≤ (1 + |r|)²`).** -/
theorem zeroSection_norm_le (r θ ω : ℝ) :
    ‖zeroSection r θ ω‖ ≤ (1 + |r|) ^ 2 := by
  rw [zeroSection_factor, norm_mul]
  have hfac : ∀ φ : ℝ, ‖(1 : ℂ) - (r : ℂ) * Complex.exp ((φ : ℂ) * Complex.I)‖ ≤ 1 + |r| := by
    intro φ
    calc ‖(1 : ℂ) - (r : ℂ) * Complex.exp ((φ : ℂ) * Complex.I)‖
        ≤ ‖(1 : ℂ)‖ + ‖(r : ℂ) * Complex.exp ((φ : ℂ) * Complex.I)‖ := norm_sub_le _ _
      _ = 1 + |r| := by
          rw [norm_one, norm_mul, Complex.norm_real, Real.norm_eq_abs,
              Complex.norm_exp_ofReal_mul_I, mul_one]
  have ha : Complex.I * ((θ - ω : ℝ) : ℂ) = (((θ - ω : ℝ) : ℂ) * Complex.I) := mul_comm _ _
  have hb : -Complex.I * ((θ + ω : ℝ) : ℂ) = (((-(θ + ω) : ℝ) : ℂ) * Complex.I) := by
    push_cast; ring
  rw [ha, hb, sq]
  exact mul_le_mul (hfac (θ - ω)) (hfac (-(θ + ω))) (norm_nonneg _) (by positivity)

/-- **Exact Zero-Before-Onset Causality of the 3-Tap FIR Realization.**
If input `x` vanishes prior to onset `n₀` (`∀ k < n₀, x k = 0`), then `zeroSectionFIR r θ x`
vanishes identically for every sample `n < n₀`. -/
theorem zeroSectionFIR_causal (r θ : ℝ) (x : ℤ → ℝ) (n₀ : ℤ)
    (hx : ∀ k : ℤ, k < n₀ → x k = 0) :
    ∀ n : ℤ, n < n₀ → zeroSectionFIR r θ x n = 0 := by
  intro n hn
  unfold zeroSectionFIR
  rw [hx n hn, hx (n - 1) (by omega), hx (n - 2) (by omega)]
  ring

/-- **Strict Non-Anticipation of `zeroSectionFIR`.**
The output at sample `n` depends solely on `x[k]` for `k ≤ n`. -/
theorem zeroSectionFIR_depends_only_on_past (r θ : ℝ) (x y : ℤ → ℝ) (n : ℤ)
    (hxy : ∀ k : ℤ, k ≤ n → x k = y k) :
    zeroSectionFIR r θ x n = zeroSectionFIR r θ y n := by
  unfold zeroSectionFIR
  rw [hxy n (le_refl n), hxy (n - 1) (by omega), hxy (n - 2) (by omega)]

/-- **Exact Frequency-Response Eigenfunction Identity of the 3-Tap FIR Realization.**
Applying `zeroSectionFIRComplex r θ` to the complex exponential `n ↦ exp(i ω n)` produces
`zeroSection r θ ω * exp(i ω n)` identically for every `n : ℤ`. -/
theorem zeroSectionFIR_freq_response (r θ ω : ℝ) (n : ℤ) :
    zeroSectionFIRComplex r θ (fun k => Complex.exp (Complex.I * (ω : ℂ) * (k : ℂ))) n =
      zeroSection r θ ω * Complex.exp (Complex.I * (ω : ℂ) * (n : ℂ)) := by
  unfold zeroSectionFIRComplex zeroSection
  have h1 : Complex.exp (Complex.I * (ω : ℂ) * ((n - 1 : ℤ) : ℂ)) =
      Complex.exp (-Complex.I * (ω : ℂ)) * Complex.exp (Complex.I * (ω : ℂ) * (n : ℂ)) := by
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  have h2 : Complex.exp (Complex.I * (ω : ℂ) * ((n - 2 : ℤ) : ℂ)) =
      Complex.exp (-2 * Complex.I * (ω : ℂ)) * Complex.exp (Complex.I * (ω : ℂ) * (n : ℂ)) := by
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  dsimp only
  rw [h1, h2]
  ring

/-- **Unconditional `ℓ^∞` BIBO Stability Bound of the 3-Tap Conjugate-Zero FIR Realization.**
Whenever `|x[k]| ≤ M` for all `k : ℤ`, `|zeroSectionFIR r θ x n| ≤ (1 + |r|)² * M` for all `n`. -/
theorem zeroSectionFIR_bibo_bound (r θ : ℝ) (x : ℤ → ℝ) {M : ℝ}
    (hx : ∀ k : ℤ, |x k| ≤ M) (n : ℤ) :
    |zeroSectionFIR r θ x n| ≤ (1 + |r|) ^ 2 * M := by
  unfold zeroSectionFIR
  have hM : 0 ≤ M := le_trans (abs_nonneg (x n)) (hx n)
  have hcos : |Real.cos θ| ≤ 1 := Real.abs_cos_le_one θ
  have h1 : |x n - 2 * r * Real.cos θ * x (n - 1) + r ^ 2 * x (n - 2)| ≤
      |x n - 2 * r * Real.cos θ * x (n - 1)| + |r ^ 2 * x (n - 2)| := abs_add_le _ _
  have h2 : |x n - 2 * r * Real.cos θ * x (n - 1)| ≤
      |x n| + |2 * r * Real.cos θ * x (n - 1)| := abs_sub _ _
  have hterm1 : |2 * r * Real.cos θ * x (n - 1)| ≤ 2 * |r| * M := by
    rw [abs_mul, abs_mul, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 2)]
    have hcr : |Real.cos θ| * |x (n - 1)| ≤ 1 * M :=
      mul_le_mul hcos (hx (n - 1)) (abs_nonneg _) zero_le_one
    have hmul := mul_le_mul_of_nonneg_left hcr (mul_nonneg (by norm_num : (0 : ℝ) ≤ 2) (abs_nonneg r))
    linarith
  have hterm2 : |r ^ 2 * x (n - 2)| ≤ |r| ^ 2 * M := by
    rw [abs_mul, abs_pow]
    exact mul_le_mul_of_nonneg_left (hx (n - 2)) (sq_nonneg _)
  have hxn : |x n| ≤ M := hx n
  nlinarith

end CausalConjugateZeroSection

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_tubeEnergy_eq_zero_iff : Foundation.Meta.NodeMeta :=
  { decl := ``tubeEnergy_eq_zero_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: area-weighted acoustic stored wave energy ∑ A_m (f_m² + b_m²) of a discrete vocal-tract tube"],
    title := "STORED WAVE ENERGY POSITIVE-DEFINITENESS: for A_m > 0, tubeEnergy A f b = 0 ↔ f = 0 ∧ b = 0",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_kelly_lochbaum_junction_energy_balance : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_junction_energy_balance,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: 1-step delayed Kelly–Lochbaum acoustic pressure-wave scattering junction with k_m = (A_m - A_{m+1})/(A_m + A_{m+1})"],
    title := "KELLY–LOCHBAUM JUNCTION STORED-ENERGY CONSERVATION: A_{m+1} f_out² + A_m b_out² = A_m f_in² + A_{m+1} b_in²",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_kelly_lochbaum_step_energy_balance : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_step_energy_balance,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: M-section discrete-time delayed Kelly–Lochbaum vocal-tract tube with lossless walls"],
    title := "M-SECTION DISCRETE-TIME KELLY–LOCHBAUM ENERGY BALANCE: Δ(tubeEnergy) = A₀(f_out₀² - b_in₀²) + A_M(b_out_M² - f_in_M²)",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_kelly_lochbaum_zeroInput_energy_le : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_zeroInput_energy_le,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: passive glottal (|r_G| ≤ 1) and lip (|r_L| ≤ 1) boundary terminations of a discrete Kelly–Lochbaum vocal tract"],
    title := "PASSIVE ZERO-INPUT KELLY–LOCHBAUM LYAPUNOV DECAY: for |r_G| ≤ 1 and |r_L| ≤ 1, tubeEnergy A f_out b_out ≤ tubeEnergy A f_in b_in",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_kelly_lochbaum_strict_dissipation : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_strict_dissipation,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: strictly passive radiating lip (|r_L| < 1) or absorbing glottis (|r_G| < 1) in a discrete Kelly–Lochbaum tube"],
    title := "STRICT BOUNDARY LYAPUNOV DISSIPATION: nonzero wave at a strictly passive lip or glottal boundary gives tubeEnergy A f_out b_out < tubeEnergy A f_in b_in",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_kelly_lochbaum_passive_iter_energy_le : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_passive_iter_energy_le,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: iterated discrete-time M-section Kelly–Lochbaum recursion with constant positive areas and passive scalar boundaries"],
    title := "ALL-TIME PASSIVE KELLY–LOCHBAUM LYAPUNOV STABILITY: for all n : ℕ, n-step stored wave energy ≤ initial energy",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_kelly_lochbaum_timeVarying_energy_bound : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_timeVarying_energy_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: time-varying vocal-tract cross-sectional area transition A_next m ≤ C * A_curr m"],
    title := "TIME-VARYING TUBE ENERGY RE-WEIGHTING BOUND: A_next ≤ C * A_curr implies tubeEnergy A_next ≤ C * tubeEnergy A_curr",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_kelly_lochbaum_timeVarying_passive_step_bound : Foundation.Meta.NodeMeta :=
  { decl := ``kelly_lochbaum_timeVarying_passive_step_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: passive Kelly–Lochbaum scattering combined with smooth sample-rate area updates A_next ≤ C * A_curr"],
    title := "TIME-VARYING PASSIVE STEP ENERGY BOUND: tubeEnergy A_next f_out b_out ≤ C * tubeEnergy A_curr f_in b_in",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_tanh_half_strictMono : Foundation.Meta.NodeMeta :=
  { decl := ``tanh_half_strictMono,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "STRICT MONOTONICITY OF HALF-ARGUMENT TANH: ℓ ↦ tanh(ℓ / 2) is strictly increasing on ℝ",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_larInterp_refl_between : Foundation.Meta.NodeMeta :=
  { decl := ``larInterp_refl_between,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: sample-rate convex Log-Area-Ratio (LAR) interpolation mapped to vocal-tract reflection coefficients k = tanh(ℓ / 2)"],
    title := "CONVEX LAR ZERO-OVERSHOOT REFLECTION INTERPOLATION: for α ∈ [0, 1], tanh(larInterp ℓ₀ ℓ₁ α / 2) lies between min(k₀, k₁) and max(k₀, k₁)",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_larVecInterp_refl_passivity_and_bounds : Foundation.Meta.NodeMeta :=
  { decl := ``larVecInterp_refl_passivity_and_bounds,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: sample-rate convex LAR vector interpolation across an M-junction vocal-tract lattice"],
    title := "VECTOR LAR INTERPOLATION STRICT PASSIVITY & MONOTONICITY: |k_m(α)| < 1 with zero overshoot across all M junctions",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_areaFromLAR_refl_eq_tanh_half : Foundation.Meta.NodeMeta :=
  { decl := ``areaFromLAR_refl_eq_tanh_half,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: vocal-tract cross-sectional area profile A_{m+1} = A_m exp(-ℓ_m) recovered from LAR parameters"],
    title := "EXACT LAR POSITIVE-AREA RECOVERY: A_{m+1} = A_m exp(-ℓ_m) > 0 satisfies areaRefl A_m A_{m+1} = tanh(ℓ_m / 2)",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_zeroSection_factor : Foundation.Meta.NodeMeta :=
  { decl := ``zeroSection_factor,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONJUGATE-ZERO POLYNOMIAL FACTORIZATION: 1 - 2 r cos θ e^{-iω} + r² e^{-2iω} = (1 - r e^{i(θ-ω)})(1 - r e^{-i(θ+ω)})",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_zeroSection_notch_lt_one : Foundation.Meta.NodeMeta :=
  { decl := ``zeroSection_notch_lt_one,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: 2nd-order causal conjugate-zero transfer function modelling a nasal or fricative spectral antiformant at ω = θ"],
    title := "ANTIFORMANT NOTCH ATTENUATION: for 0 < r < 1 and all θ, ‖zeroSection r θ θ‖ ≤ 1 - r² < 1",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_zeroSection_norm_le : Foundation.Meta.NodeMeta :=
  { decl := ``zeroSection_norm_le,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONJUGATE-ZERO UNIFORM GAIN BOUND: for all r, θ, ω ∈ ℝ, ‖zeroSection r θ ω‖ ≤ (1 + |r|)²",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_zeroSectionFIR_causal : Foundation.Meta.NodeMeta :=
  { decl := ``zeroSectionFIR_causal,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: 3-tap causal FIR realization of a nasal/fricative conjugate-zero section"],
    title := "CONJUGATE-ZERO 3-TAP FIR CAUSALITY: vanishing input before n₀ implies zeroSectionFIR vanishes identically before n₀",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

def node_zeroSectionFIR_bibo_bound : Foundation.Meta.NodeMeta :=
  { decl := ``zeroSectionFIR_bibo_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: 3-tap causal FIR realization of a nasal/fricative conjugate-zero section under bounded input"],
    title := "CONJUGATE-ZERO 3-TAP FIR ℓ^∞ BIBO STABILITY: |x[k]| ≤ M implies |zeroSectionFIR r θ x n| ≤ (1 + |r|)² M",
    paper := "Acoustic Tube Dynamics Lean Formalization 2026-12-04" }

end RegisteredNodes

end Foundation.Rung0.AcousticTubeDynamics
