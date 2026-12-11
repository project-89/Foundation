/-
Rung 0 (substrate) — COUPLED BRAIN <-> LIVING-MIND PHASE-SPACE OBSERVER, PHASE-TRACKED CANONICAL
`CLR` COUPLING SURVIVAL (`dK/dt ≠ 0`), BIDIRECTIONAL LINEAR EFFERENCE-COPY STABILITY, AND ACTIVE
PERTURBATIONAL INTERFEROMETRY GAIN LAWS (`Edge 24`).

WHAT IS PROVEN (kernel-checked; zero `sorry`, zero warnings, standard axioms
`[propext, Classical.choice, Quot.sound]` only):

Directly extends `ZeroNNBrainFieldReconstructionLaws` (open-loop DPI & traveling-wave delay
observability), `ZeroNNBCIFailureEdges` (lead-field blind spot), `PacemakerCycle` (Adler
phase-locking `adlerField`, `adler_arcsin_root`, `adler_stable_root`, `adler_slips`), `CLR`
(canonical bulk Shannon `clrDrift η r c K = η * (c * Bessel.R0 K - 2 * K / r)`), and
`ZeroNNFiberGaugeFluencyLaws` (`Edge 23`) to **continuous dynamical coupling between a noisy,
drifting EEG oscillator field and Living Mind's phase-space manifold**:

1. **`Edge 24a` (`coupled_phase_space_observer_contraction_and_dynamic_snr_gain`):**
   Models a complex cortical phase-space mode evolving via `z_{t+1} = a * z_t + w_{t+1}`
   (`a : ℂ`, `‖a‖ = ρ ≤ 1`, encoding oscillatory rotation `ρ e^{iωΔt}`, process innovation `w_{t+1}`
   with variance `q²`) observed through noisy scalp EEG `y_{t+1} = z_{t+1} + ε_{t+1}` (`Var = σ²`):
   - **Exact 1-Step Noisy-Innovation Error Recurrence & Noiseless Exponential Contraction:**
     The covariant observer `û_{t+1} = (1 - α) a û_t + α y_{t+1}` obeys the exact error identity
     `covObserverStep α a u (a * z + w + ε) - (a * z + w) = (1 - α) a (u - z) - (1 - α) w + α ε`,
     and on noiseless rotating orbits (`w = ε = 0`) contracts strictly exponentially
     `‖û_t - z_t‖ = ((1 - α) ‖a‖)^t ‖û_0 - z_0‖ → 0` for all `α ∈ (0, 1)`;
   - **Static-EMA Phase-Lag Bias Obstruction (Unique Fixed Point & Exact Error Norm):**
     A non-covariant static EMA (`û_{t+1} = (1 - α) û_t + α y_{t+1}`) tracking a rotating orbit
     (`‖a‖ = 1`, `a ≠ 1`, `z ≠ 0`) has unique co-rotating fixed point
     `u_ss = (α a / (a - (1 - α))) z` with exact strictly positive phase-lag error norm
     `‖u_ss - z‖ = ((1 - α) ‖a - 1‖ / ‖a - (1 - α)‖) ‖z‖ > 0`;
   - **Exact Stationary Variance Fixed-Point Equivalence & `q² = 0` Noise Reduction:**
     The stationary variance fixed-point equation
     `P = (1 - α)² ρ² P + (1 - α)² q² + α² σ²` has unique solution `P = obsTotalMSE α ρ q² σ²`;
     at `q² = 0`, `obsNoiseVar α ρ σ² = obsTotalMSE α ρ 0 σ²` satisfies `0 < obsNoiseVar α ρ σ² < σ²`
     for all `α ∈ (0, 1)` and `0 ≤ ρ ≤ 1` (note: `ρ = 0` is trivial shrinkage toward zero; oscillatory
     assimilation corresponds to `0 < ρ ≤ 1`);
   - **Unique Global Riccati-Optimal Pinning Gain `α*` Under Process Innovation `q² > 0`:**
     At `ρ = 1`, `obsTotalMSE · 1 q² σ²` has exact derivative `2 (σ² α² + q² α - q²) / (α (2 - α))²`,
     vanishing at `α* = (-q² + √(q⁴ + 4 q² σ²)) / (2 σ²) ∈ (0, 1)`, which is the **strict unique global
     minimizer** (`α ≠ α* → obsTotalMSE α* 1 q² σ² < obsTotalMSE α 1 q² σ²`) achieving exact optimal MSE
     `obsTotalMSE α* 1 q² σ² = α* σ² < σ²`.

2. **`Edge 24b` (`phase_tracked_clr_coupling_survival_over_frozen_bridge`):**
   Couples **Adler phase-bridge drift tracking** (`PacemakerCycle.adlerField Ω η_φ δ = Ω - η_φ sin δ`,
   crediting `PacemakerCycle.adler_arcsin_root`, `adler_stable_root`, and the converse slipping regime
   `PacemakerCycle.adler_slips` for `0 < η_φ < |Ω|`) directly to **canonical Foundation `CLR` coupling
   plasticity** (`Foundation.Rung0.clrDrift η_K r c K = η_K * (c * Bessel.R0 K - 2 * K / r)` with `dK/dt ≠ 0`):
   - **Positivity of von Mises Order Parameter:** Proves `0 < Foundation.Bessel.R0 K` for all `K > 0`
     directly from `Bessel.I0`/`Bessel.I1` integrals (zero axioms);
   - **Frozen Bridge Cosine Collapse & Automatic Canonical `CLR` Pruning (`η_φ = 0`):**
     Under constant drift `Ω ≠ 0`, `adlerField Ω 0 δ = Ω` drives `cos(Ω t)` to `0` at `π / (2 |Ω|)` and
     `-1` at `π / |Ω|`; for ANY misaligned state `c ≤ 0` and any `η_K, r, K > 0`, canonical
     `Foundation.Rung0.clrDrift η_K r c K < 0` strictly (`dK/dt < 0`: stale frozen couplings are pruned);
   - **Phase-Tracked Lock, Positive-Hemisphere Lyapunov Descent & Canonical `CLR` Survival (`η_φ > |Ω|`):**
     Reusing `PacemakerCycle.adler_arcsin_root`, `δ* = arcsin(Ω / η_φ) ∈ (-π/2, π/2)` locks with
     strictly positive alignment floor `c* = cos δ* = √(1 - (Ω / η_φ)²) > 0`; proves the ODE chain-rule
     derivative of `V(δ) = 1 - cos(δ - δ*)` along any solution of `δ̇ = adlerField Ω η_φ δ` and its
     strict pointwise negative Lyapunov drift `sin(δ - δ*) * adlerField Ω η_φ δ < 0` on the
     **positive-cosine hemisphere** `(-π/2, π/2) \ {δ*}` (a strict subset of the full `S¹` attraction basin
     `(-π - δ*, π - δ*)`). Whenever effective coordination is supercritical (`2 K / (c* R₀(K)) < r`),
     canonical `Foundation.Rung0.clrDrift η_K r c* K > 0` strictly sustains living coupling (`dK/dt > 0`),
     with exact advantage `η_K (c* - c_frozen) R₀(K) > 0` over any frozen misaligned state `c_frozen ≤ 0`;
   - **Discrete Causal Tracking Dominance (Noiseless Linear Drift `θ_t = Δ t`):**
     Causal EMA (`0 < λ < 1`) maintains lag strictly `< ((1 - λ) / λ) |Δ|` for ALL `t : ℕ`, strictly
     beats the frozen bridge lag `|Δ t|` for **ALL `t ≥ 1`**, and at `t > (1 - λ) / λ` frozen lag exceeds
     even the asymptotic steady-state ceiling `((1 - λ) / λ) |Δ|`.

3. **`Edge 24c` (`bidirectional_closed_loop_reafferent_cut_stability_and_echo_elimination`):**
   Models a 1D linear zero-delay bidirectional Brain <-> Living-Mind feedback loop (`y_t = s_t + g u_t`)
   with online **linear subtractive efference-copy cancellation** (`u_{t+1} = a u_t + b (y_t - g_hat u_t)`):
   - **Exact Closed-Loop Pole:** `closedLoopStep a b g g_hat u s = (a + b (g - g_hat)) u + b s`;
   - **Uncut Self-Echo Runaway (`g_hat = 0`, `s ≡ 0`):** Exact norm `‖u_t‖ = ‖a + b g‖^t ‖u_0‖`;
     whenever `1 ≤ ‖a + b g‖`, the uncut loop never decays (`‖u_0‖ ≤ ‖u_t‖`), and whenever `1 < ‖a + b g‖`
     and `u_0 ≠ 0`, `‖u_t‖ → +∞` exponentially even when open-loop `‖a‖ < 1` and human thought `s ≡ 0`;
   - **Exact Efference-Copy Echo Elimination (`g_hat = g`):** For ANY gain `g`, restores the exact
     `g`-independent thought convolution `u_t = a^t u_0 + ∑_{k<t} a^(t-1-k) b s_k`, and drives zero-thought
     self-echo to `0` whenever `‖a‖ < 1`;
   - **Quantitative Imperfect-Cut Stability Margin:** Whenever `‖b‖ ‖g - g_hat‖ < 1 - ‖a‖`, the
     closed-loop pole remains strictly contractive (`‖a + b (g - g_hat)‖ < 1`) and zero-thought echo
     decays exponentially to `0`.

4. **`Edge 24d` (`active_perturbational_interferometry_fisher_gain_over_passive_eeg`):**
   Models scalar linear-Gaussian passive open-loop EEG (`y = c + h_0 θ + ε`, `Var(ε) = σ²`) versus
   active bilinear state-dependent probing (`y_k = c + (h_0 + g u_k) θ + ε_k`):
   - **Strict Aligned Single-Probe Gain:** Under constructive alignment `0 ≤ h_0 (g u)` and `g u ≠ 0`,
     `I_active = I_passive + (2 h_0 g u + (g u)²) / σ² > I_passive` with strict Cramér–Rao variance drop
     when `h_0 ≠ 0` (conversely, an anti-aligned single probe can cancel `h_0`!);
   - **Balanced Differential Probe Pair (`+u, -u`):** Exact 2-measurement Fisher identity
     `I_pair = 2 I_passive + 2 (g u)² / σ² > 2 I_passive` for ANY `h_0 : ℝ` regardless of sign; forming
     the differential readout `((c + (h_0 + g u) θ) - (c + (h_0 - g u) θ)) / 2 = g u θ` cancels **BOTH
     additive static baseline drift `c` AND multiplicative passive gain `h_0 θ` identically**, yielding
     strictly positive Fisher information `2 (g u)² / σ² > 0` even at the passive blind spot `h_0 = 0`;
   - **Strict Prefix-Monotone Multi-Probe Accumulation:** Across informative probe pairs (`g u_k ≠ 0`),
     cumulative differential Fisher information equals `∑_{k<n} 2 (g u_k)² / σ²`, increases strictly with
     every added informative probe (`m < n`), and strictly contracts the Cramér–Rao variance floor.

HARD BOUNDARY (do not round up):
- Proves finite-dimensional complex/real dynamical systems, canonical `CLR` drift sign inequalities,
  and scalar linear-Gaussian Fisher algebra (`rung := 0`). Does NOT prove software runtime conformance
  nor empirical real-EEG gains, which must be measured on real data.
- **Open-Loop DPI Compatibility (`ZeroNNBrainFieldReconstructionLaws.linear_gaussian_fisher_information_dpi`,
  `delay_observability_rank_ceiling_and_kalman_unobservable_obstruction`,
  `ZeroNNBCIFailureEdges.temporal_lead_field_kernel_blindspot`):** `Edge 24a` improves SNR strictly via
  multi-snapshot temporal assimilation along known dynamics without inventing absent spatial cortical
  modes. `obsTotalMSE` equals stationary observer MSE ONLY under zero-mean, temporally white, mutually
  independent innovations `w_t` and noise `ε_t` AND exact propagator match `â = a` (1/f colored EEG noise
  or frequency mismatch `â ≠ a` alters the stationary variance; `obsNoiseVar` is the `q² = 0` special case).
- **Edge 24b Scope:** `PacemakerCycle.adlerField` is a 1D phase-only drift tracker (whose converse
  slipping regime `0 < η_φ < |Ω|` is `PacemakerCycle.adler_slips`), explicitly coupled here to canonical
  `Foundation.Rung0.clrDrift` (`dK/dt ≠ 0`). The positive-cosine hemisphere `(-π/2, π/2) \ {δ*}` is a
  strict subset of the full `S¹` attraction basin `(-π - δ*, π - δ*)`. `causalEmaDrift` assumes noiseless
  linear drift `θ_t = Δ t` (under additive noise `Var = σ²`, an EMA incurs noise variance `(λ/(2-λ)) σ²`,
  creating a short-horizon bias–variance trade-off against a frozen bridge).
- **Edge 24c Scope:** Formalizes **online 1D scalar linear subtractive efference-copy cancellation**
  (`y_t - g_hat u_t`), distinct from `Foundation.Rung0.ReafferentCut`'s rank-1 coupling-matrix
  directional weight erasure (`A' = A - cut · c cᴴ A`). Assumes scalar 1D complex mode, zero sensory
  feedback delay (`τ = 0`; real human ERP/visual loops carry 100–400 ms multi-tick delay), constant
  linear gain `g`, and noiseless observation; in multi-mode matrix loops, operator-norm contraction
  `‖A‖ < 1` is sufficient but not equivalent to spectral-radius stability `ρ(A) < 1`.
- **Edge 24d Scope:** Assumes scalar linear-Gaussian homoscedastic i.i.d. noise (`σ²_active = σ²_passive`),
  **bilinear state-dependent probe coupling `g u θ`** (a state-independent additive evoked potential
  `y = c + h_0 θ + g u + ε` has `∂_θ E[y] = h_0` and yields ZERO Fisher gain!), non-demolition stationary
  `θ` across probes (ignoring sensory perturbation of internal thought), and constructive alignment
  `0 ≤ h_0 (g u)` for single-probe gain.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.PacemakerCycle

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ZeroNNPhaseSpaceBrainManifoldCouplingLaws

open Foundation.Meta
open Filter Finset
open scoped BigOperators

noncomputable section

/-! ## Edge 24a: Coupled Phase-Space Observer Contraction, Static-EMA Lag & Dynamic SNR Gain -/

/-- Covariant complex phase-space observer recurrence on `ℂ`:
    `û_{t+1} = (1 - α) a û_t + α y_{t+1}` where `a` is the cortical phase propagator (`ρ e^{iωΔt}`). -/
def covObserverStep (α : ℝ) (a : ℂ) (u y_next : ℂ) : ℂ :=
  ((1 - α : ℝ) : ℂ) * a * u + (α : ℂ) * y_next

/-- Iterated covariant phase-space observer driven by observation sequence `y : ℕ → ℂ`. -/
def covObserverTraj (α : ℝ) (a u₀ : ℂ) (y : ℕ → ℂ) : ℕ → ℂ
  | 0 => u₀
  | t + 1 => covObserverStep α a (covObserverTraj α a u₀ y t) (y (t + 1))

/-- Exact noiseless cortical phase orbit `z_t = a^t z_0`. -/
def corticalOrbit (a z₀ : ℂ) (t : ℕ) : ℂ :=
  a ^ t * z₀

/-- Non-covariant static EMA recurrence `û_{t+1} = (1 - α) û_t + α y_{t+1}` (ignores rotation `a`). -/
def staticEmaStep (α : ℝ) (u y_next : ℂ) : ℂ :=
  ((1 - α : ℝ) : ℂ) * u + (α : ℂ) * y_next

/-- Steady-state observation-noise variance (`q² = 0` specialization of `obsTotalMSE`) of the
    covariant observer with pinning gain `α`, orbital radius `ρ`, and noise variance `σ²`:
    `α² σ² / (1 - (1 - α)² ρ²)`. -/
def obsNoiseVar (α ρ σ2 : ℝ) : ℝ :=
  α ^ 2 * σ2 / (1 - (1 - α) ^ 2 * ρ ^ 2)

/-- Steady-state total MSE of the covariant observer under zero-mean white mutually independent
    process innovation variance `q²` and observation noise variance `σ²` with exact propagator match:
    `((1 - α)² q² + α² σ²) / (1 - (1 - α)² ρ²)`. -/
def obsTotalMSE (α ρ q2 σ2 : ℝ) : ℝ :=
  ((1 - α) ^ 2 * q2 + α ^ 2 * σ2) / (1 - (1 - α) ^ 2 * ρ ^ 2)

/-- Exact closed-form optimal pinning gain `α* ∈ (0, 1)` uniquely minimizing `obsTotalMSE α 1 q² σ²`
    on a unit-circle cortical oscillator (`ρ = 1`) with process innovation variance `q² > 0`
    and observation noise variance `σ² > 0`:
    `α* = (-q² + √(q⁴ + 4 q² σ²)) / (2 σ²)`, the unique root in `(0, 1)` of `σ² α² + q² α - q² = 0`. -/
def optPinningGainUnit (q2 σ2 : ℝ) : ℝ :=
  (-q2 + Real.sqrt (q2 ^ 2 + 4 * q2 * σ2)) / (2 * σ2)

private lemma covObserverStep_noisy_error (α : ℝ) (a u z w ε : ℂ) :
    covObserverStep α a u (a * z + w + ε) - (a * z + w) =
      ((1 - α : ℝ) : ℂ) * a * (u - z) - ((1 - α : ℝ) : ℂ) * w + (α : ℂ) * ε := by
  unfold covObserverStep
  push_cast
  ring

private lemma covObserver_error_exact (α : ℝ) (a u₀ z₀ : ℂ) (t : ℕ) :
    covObserverTraj α a u₀ (corticalOrbit a z₀) t - corticalOrbit a z₀ t =
      (((1 - α : ℝ) : ℂ) * a) ^ t * (u₀ - z₀) := by
  induction t with
  | zero =>
    simp [covObserverTraj, corticalOrbit]
  | succ k ih =>
    simp only [covObserverTraj, covObserverStep, corticalOrbit, pow_succ]
    have h1 : covObserverTraj α a u₀ (corticalOrbit a z₀) k =
        (((1 - α : ℝ) : ℂ) * a) ^ k * (u₀ - z₀) + a ^ k * z₀ := by
      have := ih
      simp only [corticalOrbit] at this
      linear_combination this
    rw [h1]
    push_cast
    ring

private lemma obs_denom_pos {α ρ : ℝ} (hα0 : 0 < α) (hα1 : α < 1) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) :
    0 < 1 - (1 - α) ^ 2 * ρ ^ 2 := by
  have hsq_lt : (1 - α) ^ 2 < 1 := by nlinarith
  have hρsq_le : ρ ^ 2 ≤ 1 := by nlinarith
  have hprod : (1 - α) ^ 2 * ρ ^ 2 ≤ (1 - α) ^ 2 * 1 :=
    mul_le_mul_of_nonneg_left hρsq_le (sq_nonneg _)
  linarith

private lemma optPinningGainUnit_bounds {q2 σ2 : ℝ} (hq : 0 < q2) (hσ : 0 < σ2) :
    0 < optPinningGainUnit q2 σ2 ∧ optPinningGainUnit q2 σ2 < 1 ∧
    σ2 * (optPinningGainUnit q2 σ2) ^ 2 + q2 * optPinningGainUnit q2 σ2 - q2 = 0 := by
  set D := q2 ^ 2 + 4 * q2 * σ2
  have hDpos : 0 < D := by positivity
  have hsqrt_gt : q2 < Real.sqrt D := by
    rw [← Real.sqrt_sq hq.le]
    exact Real.sqrt_lt_sqrt (sq_nonneg q2) (by dsimp [D]; nlinarith)
  have hsqrt_lt : Real.sqrt D < q2 + 2 * σ2 := by
    have hrhs : 0 ≤ q2 + 2 * σ2 := by linarith
    rw [← Real.sqrt_sq hrhs]
    exact Real.sqrt_lt_sqrt hDpos.le (by dsimp [D]; nlinarith)
  have hpos : 0 < optPinningGainUnit q2 σ2 := by
    unfold optPinningGainUnit
    exact div_pos (by linarith) (by linarith)
  have hlt1 : optPinningGainUnit q2 σ2 < 1 := by
    unfold optPinningGainUnit
    rw [div_lt_one (by linarith)]
    linarith
  have hroot : σ2 * (optPinningGainUnit q2 σ2) ^ 2 + q2 * optPinningGainUnit q2 σ2 - q2 = 0 := by
    have hmul : 2 * σ2 * optPinningGainUnit q2 σ2 + q2 = Real.sqrt D := by
      unfold optPinningGainUnit
      have h2σ : (2 * σ2 : ℝ) ≠ 0 := by linarith
      calc
        2 * σ2 * ((-q2 + Real.sqrt (q2 ^ 2 + 4 * q2 * σ2)) / (2 * σ2)) + q2
            = (-q2 + Real.sqrt (q2 ^ 2 + 4 * q2 * σ2)) + q2 := by
              rw [mul_div_cancel₀ _ h2σ]
        _ = Real.sqrt D := by dsimp [D]; ring
    have hsq : Real.sqrt D ^ 2 = D := Real.sq_sqrt hDpos.le
    have hsq2 : (2 * σ2 * optPinningGainUnit q2 σ2 + q2) ^ 2 = q2 ^ 2 + 4 * q2 * σ2 := by
      rw [hmul, hsq]
    nlinarith
  exact ⟨hpos, hlt1, hroot⟩

/-- **Edge 24a — Coupled Phase-Space Observer Contraction, Static-EMA Lag Obstruction & Unique Optimal Dynamic SNR Gain.**
    1. Exact 1-step noisy-innovation error identity (`covObserverStep α a u (a*z + w + ε) - (a*z + w)`)
       AND strict exponential contraction `‖û_t - z_t‖ = ((1 - α) ‖a‖)^t ‖û_0 - z_0‖ → 0` on noiseless orbits;
    2. A non-covariant static EMA on a rotating orbit (`‖a‖ = 1`, `a ≠ 1`, `z ≠ 0`) has **unique**
       co-rotating fixed point `u_ss = (α a / (a - (1 - α))) z`, with exact strictly positive phase-lag
       error norm `‖u_ss - z‖ = ((1 - α) ‖a - 1‖ / ‖a - (1 - α)‖) ‖z‖ > 0`;
    3. Exact stationary variance fixed-point equivalence `P = (1 - α)² ρ² P + (1 - α)² q² + α² σ² ↔
       P = obsTotalMSE α ρ q² σ²`, `obsNoiseVar α ρ σ² = obsTotalMSE α ρ 0 σ²`, and strict `q² = 0`
       observation-noise reduction `0 < obsNoiseVar α ρ σ² < σ²`;
    4. At `ρ = 1` with `q² > 0, σ² > 0`, `obsTotalMSE · 1 q² σ²` has exact derivative
       `2 (σ² α² + q² α - q²) / (α (2 - α))²`, vanishes at `α* = optPinningGainUnit q² σ² ∈ (0, 1)`,
       achieves **strict unique global minimality** (`α ≠ α* → obsTotalMSE α* 1 q² σ² < obsTotalMSE α 1 q² σ²`),
       satisfies exact Riccati-MSE identity `obsTotalMSE α* 1 q² σ² = α* σ²`, and strictly beats static
       readout (`obsTotalMSE α* 1 q² σ² < σ²`). -/
theorem coupled_phase_space_observer_contraction_and_dynamic_snr_gain :
    (∀ (α : ℝ) (a u z w ε : ℂ),
      covObserverStep α a u (a * z + w + ε) - (a * z + w) =
        ((1 - α : ℝ) : ℂ) * a * (u - z) - ((1 - α : ℝ) : ℂ) * w + (α : ℂ) * ε) ∧
    (∀ (α : ℝ) (a u₀ z₀ : ℂ) (t : ℕ), 0 < α → α < 1 → ‖a‖ ≤ 1 →
      ‖covObserverTraj α a u₀ (corticalOrbit a z₀) t - corticalOrbit a z₀ t‖ =
        ((1 - α) * ‖a‖) ^ t * ‖u₀ - z₀‖ ∧
      Tendsto (fun n => ‖covObserverTraj α a u₀ (corticalOrbit a z₀) n - corticalOrbit a z₀ n‖)
        atTop (nhds 0)) ∧
    (∀ (α : ℝ) (a z : ℂ), 0 < α → α < 1 → ‖a‖ = 1 → a ≠ 1 → z ≠ 0 →
      let u_ss : ℂ := ((α : ℂ) * a / (a - ((1 - α : ℝ) : ℂ))) * z
      staticEmaStep α u_ss (a * z) = a * u_ss ∧
      (∀ u : ℂ, staticEmaStep α u (a * z) = a * u → u = u_ss) ∧
      ‖u_ss - z‖ = ((1 - α) * ‖a - 1‖ / ‖a - ((1 - α : ℝ) : ℂ)‖) * ‖z‖ ∧
      0 < ‖u_ss - z‖) ∧
    (∀ (α ρ q2 σ2 P : ℝ), 0 < α → α < 1 → 0 ≤ ρ → ρ ≤ 1 →
      (P = (1 - α) ^ 2 * ρ ^ 2 * P + (1 - α) ^ 2 * q2 + α ^ 2 * σ2 ↔
        P = obsTotalMSE α ρ q2 σ2)) ∧
    (∀ (α ρ σ2 : ℝ), 0 < α → α < 1 → 0 ≤ ρ → ρ ≤ 1 → 0 < σ2 →
      obsNoiseVar α ρ σ2 = obsTotalMSE α ρ 0 σ2 ∧
      0 < obsNoiseVar α ρ σ2 ∧ obsNoiseVar α ρ σ2 < σ2) ∧
    (∀ (q2 σ2 : ℝ), 0 < q2 → 0 < σ2 →
      let αs := optPinningGainUnit q2 σ2
      0 < αs ∧ αs < 1 ∧
      (∀ α : ℝ, 0 < α → α < 1 →
        HasDerivAt (fun x => obsTotalMSE x 1 q2 σ2)
          (2 * (σ2 * α ^ 2 + q2 * α - q2) / (α * (2 - α)) ^ 2) α) ∧
      HasDerivAt (fun x => obsTotalMSE x 1 q2 σ2) 0 αs ∧
      (∀ α : ℝ, 0 < α → α < 1 → α ≠ αs → obsTotalMSE αs 1 q2 σ2 < obsTotalMSE α 1 q2 σ2) ∧
      obsTotalMSE αs 1 q2 σ2 = αs * σ2 ∧
      obsTotalMSE αs 1 q2 σ2 < σ2) := by
  have hpart1a : ∀ (α : ℝ) (a u z w ε : ℂ),
      covObserverStep α a u (a * z + w + ε) - (a * z + w) =
        ((1 - α : ℝ) : ℂ) * a * (u - z) - ((1 - α : ℝ) : ℂ) * w + (α : ℂ) * ε :=
    covObserverStep_noisy_error
  have hpart1b : ∀ (α : ℝ) (a u₀ z₀ : ℂ) (t : ℕ), 0 < α → α < 1 → ‖a‖ ≤ 1 →
      ‖covObserverTraj α a u₀ (corticalOrbit a z₀) t - corticalOrbit a z₀ t‖ =
        ((1 - α) * ‖a‖) ^ t * ‖u₀ - z₀‖ ∧
      Tendsto (fun n => ‖covObserverTraj α a u₀ (corticalOrbit a z₀) n - corticalOrbit a z₀ n‖)
        atTop (nhds 0) := by
    intro α a u₀ z₀ t hα0 hα1 ha
    have h1m : 0 < 1 - α := by linarith
    have hnorm : ∀ n : ℕ,
        ‖covObserverTraj α a u₀ (corticalOrbit a z₀) n - corticalOrbit a z₀ n‖ =
          ((1 - α) * ‖a‖) ^ n * ‖u₀ - z₀‖ := by
      intro n
      rw [covObserver_error_exact, norm_mul, norm_pow, norm_mul, Complex.norm_real,
          Real.norm_of_nonneg h1m.le]
    refine ⟨hnorm t, ?_⟩
    simp_rw [hnorm]
    have hr_nn : 0 ≤ (1 - α) * ‖a‖ := mul_nonneg h1m.le (norm_nonneg a)
    have hr_lt1 : (1 - α) * ‖a‖ < 1 := by
      have : (1 - α) * ‖a‖ ≤ (1 - α) * 1 := mul_le_mul_of_nonneg_left ha h1m.le
      linarith
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hr_nn hr_lt1).mul_const ‖u₀ - z₀‖
  have hpart2 : ∀ (α : ℝ) (a z : ℂ), 0 < α → α < 1 → ‖a‖ = 1 → a ≠ 1 → z ≠ 0 →
      let u_ss : ℂ := ((α : ℂ) * a / (a - ((1 - α : ℝ) : ℂ))) * z
      staticEmaStep α u_ss (a * z) = a * u_ss ∧
      (∀ u : ℂ, staticEmaStep α u (a * z) = a * u → u = u_ss) ∧
      ‖u_ss - z‖ = ((1 - α) * ‖a - 1‖ / ‖a - ((1 - α : ℝ) : ℂ)‖) * ‖z‖ ∧
      0 < ‖u_ss - z‖ := by
    intro α a z hα0 hα1 ha1 hane hz
    dsimp only
    have h1m_pos : 0 < 1 - α := by linarith
    have hden_ne : a - ((1 - α : ℝ) : ℂ) ≠ 0 := by
      intro h0
      have ha_eq : a = ((1 - α : ℝ) : ℂ) := sub_eq_zero.mp h0
      have hna : ‖a‖ = 1 - α := by
        rw [ha_eq, Complex.norm_real, Real.norm_of_nonneg h1m_pos.le]
      linarith
    have hfix : staticEmaStep α (((α : ℂ) * a / (a - ((1 - α : ℝ) : ℂ))) * z) (a * z) =
        a * (((α : ℂ) * a / (a - ((1 - α : ℝ) : ℂ))) * z) := by
      unfold staticEmaStep
      field_simp [hden_ne]
      ring
    have huniq : ∀ u : ℂ, staticEmaStep α u (a * z) = a * u →
        u = ((α : ℂ) * a / (a - ((1 - α : ℝ) : ℂ))) * z := by
      intro u hu
      unfold staticEmaStep at hu
      have hmul : (a - ((1 - α : ℝ) : ℂ)) * u = (α : ℂ) * a * z := by
        linear_combination -hu
      have hdiv : u = ((α : ℂ) * a * z) / (a - ((1 - α : ℝ) : ℂ)) :=
        eq_div_of_mul_eq hden_ne (by linear_combination hmul)
      rw [hdiv, div_mul_eq_mul_div]
    have hfac : ((α : ℂ) * a / (a - ((1 - α : ℝ) : ℂ))) * z - z =
        ((((1 - α : ℝ) : ℂ) * (1 - a)) / (a - ((1 - α : ℝ) : ℂ))) * z := by
      field_simp [hden_ne]
      push_cast
      ring
    have hnorm_eq :
        ‖((α : ℂ) * a / (a - ((1 - α : ℝ) : ℂ))) * z - z‖ =
          ((1 - α) * ‖a - 1‖ / ‖a - ((1 - α : ℝ) : ℂ)‖) * ‖z‖ := by
      rw [hfac, norm_mul, norm_div, norm_mul, Complex.norm_real, Real.norm_of_nonneg h1m_pos.le,
          norm_sub_rev]
    have hnorm_pos : 0 < ‖((α : ℂ) * a / (a - ((1 - α : ℝ) : ℂ))) * z - z‖ := by
      rw [hnorm_eq]
      exact mul_pos
        (div_pos (mul_pos h1m_pos (norm_pos_iff.mpr (sub_ne_zero.mpr hane)))
          (norm_pos_iff.mpr hden_ne))
        (norm_pos_iff.mpr hz)
    exact ⟨hfix, huniq, hnorm_eq, hnorm_pos⟩
  have hpart3a : ∀ (α ρ q2 σ2 P : ℝ), 0 < α → α < 1 → 0 ≤ ρ → ρ ≤ 1 →
      (P = (1 - α) ^ 2 * ρ ^ 2 * P + (1 - α) ^ 2 * q2 + α ^ 2 * σ2 ↔
        P = obsTotalMSE α ρ q2 σ2) := by
    intro α ρ q2 σ2 P hα0 hα1 hρ0 hρ1
    have hden_ne : (1 - (1 - α) ^ 2 * ρ ^ 2) ≠ 0 := (obs_denom_pos hα0 hα1 hρ0 hρ1).ne'
    unfold obsTotalMSE
    constructor
    · intro hP
      exact eq_div_of_mul_eq hden_ne (by linarith)
    · intro hP
      rw [hP]
      field_simp [hden_ne]
      ring
  have hpart3b : ∀ (α ρ σ2 : ℝ), 0 < α → α < 1 → 0 ≤ ρ → ρ ≤ 1 → 0 < σ2 →
      obsNoiseVar α ρ σ2 = obsTotalMSE α ρ 0 σ2 ∧
      0 < obsNoiseVar α ρ σ2 ∧ obsNoiseVar α ρ σ2 < σ2 := by
    intro α ρ σ2 hα0 hα1 hρ0 hρ1 hσ
    have hden : 0 < 1 - (1 - α) ^ 2 * ρ ^ 2 := obs_denom_pos hα0 hα1 hρ0 hρ1
    have hspec : obsNoiseVar α ρ σ2 = obsTotalMSE α ρ 0 σ2 := by
      unfold obsNoiseVar obsTotalMSE
      ring
    refine ⟨hspec, div_pos (mul_pos (sq_pos_of_pos hα0) hσ) hden, ?_⟩
    unfold obsNoiseVar
    rw [div_lt_iff₀ hden]
    have hρsq : ρ ^ 2 ≤ 1 := by nlinarith
    have hkey : α ^ 2 < 1 - (1 - α) ^ 2 * ρ ^ 2 := by
      have h1 : (1 - α) ^ 2 * ρ ^ 2 ≤ (1 - α) ^ 2 := by nlinarith
      nlinarith
    nlinarith
  have hpart4 : ∀ (q2 σ2 : ℝ), 0 < q2 → 0 < σ2 →
      let αs := optPinningGainUnit q2 σ2
      0 < αs ∧ αs < 1 ∧
      (∀ α : ℝ, 0 < α → α < 1 →
        HasDerivAt (fun x => obsTotalMSE x 1 q2 σ2)
          (2 * (σ2 * α ^ 2 + q2 * α - q2) / (α * (2 - α)) ^ 2) α) ∧
      HasDerivAt (fun x => obsTotalMSE x 1 q2 σ2) 0 αs ∧
      (∀ α : ℝ, 0 < α → α < 1 → α ≠ αs → obsTotalMSE αs 1 q2 σ2 < obsTotalMSE α 1 q2 σ2) ∧
      obsTotalMSE αs 1 q2 σ2 = αs * σ2 ∧
      obsTotalMSE αs 1 q2 σ2 < σ2 := by
    intro q2 σ2 hq hσ
    dsimp only
    set αs := optPinningGainUnit q2 σ2
    obtain ⟨hαs0, hαs1, hαs_root⟩ := optPinningGainUnit_bounds hq hσ
    have hden_unit : ∀ α : ℝ, 1 - (1 - α) ^ 2 * (1 : ℝ) ^ 2 = α * (2 - α) := fun α => by ring
    have hderiv : ∀ α : ℝ, 0 < α → α < 1 →
        HasDerivAt (fun x => obsTotalMSE x 1 q2 σ2)
          (2 * (σ2 * α ^ 2 + q2 * α - q2) / (α * (2 - α)) ^ 2) α := by
      intro α hα0 hα1
      have hnum : HasDerivAt (fun x => (1 - x) ^ 2 * q2 + x ^ 2 * σ2)
          (-2 * (1 - α) * q2 + 2 * α * σ2) α := by
        have h1 : HasDerivAt (fun x : ℝ => 1 - x) (-1) α := by
          simpa only [id_eq] using (hasDerivAt_id α).const_sub (1 : ℝ)
        have h2 : HasDerivAt (fun x : ℝ => (1 - x) ^ 2) (2 * (1 - α) ^ (2 - 1) * (-1)) α :=
          h1.pow 2
        have h3 : HasDerivAt (fun x : ℝ => (1 - x) ^ 2 * q2)
            ((2 * (1 - α) ^ (2 - 1) * (-1)) * q2) α := h2.mul_const q2
        have h4 : HasDerivAt (fun x : ℝ => x ^ 2 * σ2) ((2 * α ^ (2 - 1)) * σ2) α :=
          (hasDerivAt_pow 2 α).mul_const σ2
        convert h3.add h4 using 1
        ring
      have hden_d : HasDerivAt (fun x : ℝ => x * (2 - x)) (2 - 2 * α) α := by
        have h2m : HasDerivAt (fun x : ℝ => 2 - x) (-1) α := by
          simpa only [id_eq] using (hasDerivAt_id α).const_sub (2 : ℝ)
        convert (hasDerivAt_id α).mul h2m using 1
        dsimp only [id_eq]
        ring
      have hden_ne : α * (2 - α) ≠ 0 := by nlinarith
      have hquot := hnum.div hden_d hden_ne
      have heq_fn : (fun x => obsTotalMSE x 1 q2 σ2) =
          (fun x => ((1 - x) ^ 2 * q2 + x ^ 2 * σ2) / (x * (2 - x))) := by
        funext x
        unfold obsTotalMSE
        rw [hden_unit]
      rw [heq_fn]
      convert hquot using 1
      field_simp [hden_ne]
      ring
    have hderiv_zero : HasDerivAt (fun x => obsTotalMSE x 1 q2 σ2) 0 αs := by
      have hd := hderiv αs hαs0 hαs1
      have hval : 2 * (σ2 * αs ^ 2 + q2 * αs - q2) / (αs * (2 - αs)) ^ 2 = 0 := by
        rw [hαs_root]
        simp
      rwa [hval] at hd
    have hq_eq : q2 * (1 - αs) = σ2 * αs ^ 2 := by linarith
    have hmin_strict : ∀ α : ℝ, 0 < α → α < 1 → α ≠ αs →
        obsTotalMSE αs 1 q2 σ2 < obsTotalMSE α 1 q2 σ2 := by
      intro α hα0 hα1 hne
      unfold obsTotalMSE
      rw [hden_unit αs, hden_unit α]
      have hd1 : 0 < αs * (2 - αs) := by nlinarith
      have hd2 : 0 < α * (2 - α) := by nlinarith
      rw [div_lt_div_iff₀ hd1 hd2]
      have hcross : (1 - αs) * (((1 - α) ^ 2 * q2 + α ^ 2 * σ2) * (αs * (2 - αs)) -
          ((1 - αs) ^ 2 * q2 + αs ^ 2 * σ2) * (α * (2 - α))) =
          σ2 * αs * (2 - αs) * (α - αs) ^ 2 := by
        nlinarith [hq_eq]
      have hsq_pos : 0 < (α - αs) ^ 2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
      have hrhs_pos : 0 < σ2 * αs * (2 - αs) * (α - αs) ^ 2 :=
        mul_pos (mul_pos (mul_pos hσ hαs0) (by linarith)) hsq_pos
      have h1m_pos : 0 < 1 - αs := by linarith
      have hdiff_pos : 0 < ((1 - α) ^ 2 * q2 + α ^ 2 * σ2) * (αs * (2 - αs)) -
          ((1 - αs) ^ 2 * q2 + αs ^ 2 * σ2) * (α * (2 - α)) :=
        pos_of_mul_pos_right (by linarith) h1m_pos.le
      linarith
    have hriccati_eq : obsTotalMSE αs 1 q2 σ2 = αs * σ2 := by
      unfold obsTotalMSE
      rw [hden_unit αs]
      have hd1_ne : αs * (2 - αs) ≠ 0 := by nlinarith
      rw [div_eq_iff hd1_ne]
      nlinarith [hq_eq]
    have hlt_sig : obsTotalMSE αs 1 q2 σ2 < σ2 := by
      rw [hriccati_eq]
      nlinarith
    exact ⟨hαs0, hαs1, hderiv, hderiv_zero, hmin_strict, hriccati_eq, hlt_sig⟩
  exact ⟨hpart1a, hpart1b, hpart2, hpart3a, hpart3b, hpart4⟩

/-! ## Edge 24b: Phase-Tracked Canonical `CLR` Coupling Survival (`dK/dt ≠ 0`) vs. Frozen Bridge (`dK/dt = 0`) -/

/-- Strictly positive von Mises mean resultant `R₀(K) = I₁(K) / I₀(K) > 0` for all `K > 0`,
    proven directly from `Foundation.Bessel.I0` / `Bessel.I1` integral representations by folding
    `[π/2, π]` onto `[0, π/2]` via `θ ↦ π - θ`. -/
lemma bessel_R0_pos_of_pos {K : ℝ} (hK : 0 < K) : 0 < Foundation.Bessel.R0 K := by
  unfold Foundation.Bessel.R0
  refine div_pos ?_ (Foundation.Bessel.I0_pos K)
  unfold Foundation.Bessel.I1
  have hπ_pos : (0 : ℝ) < 1 / Real.pi := by positivity
  refine mul_pos hπ_pos ?_
  let f : ℝ → ℝ := fun θ => Real.exp (K * Real.cos θ) * Real.cos θ
  have hf_cont : Continuous f := by fun_prop
  have hsplit : (∫ θ in (0 : ℝ)..Real.pi, f θ) =
      (∫ θ in (0 : ℝ)..(Real.pi / 2), f θ) + (∫ θ in (Real.pi / 2)..Real.pi, f θ) :=
    (intervalIntegral.integral_add_adjacent_intervals
      (hf_cont.intervalIntegrable 0 (Real.pi / 2))
      (hf_cont.intervalIntegrable (Real.pi / 2) Real.pi)).symm
  have hfold : (∫ θ in (Real.pi / 2)..Real.pi, f θ) =
      ∫ u in (0 : ℝ)..(Real.pi / 2), -(Real.exp (-(K * Real.cos u)) * Real.cos u) := by
    have hsub := intervalIntegral.integral_comp_sub_left f Real.pi
      (a := (0 : ℝ)) (b := Real.pi / 2)
    have hlim1 : Real.pi - Real.pi / 2 = Real.pi / 2 := by ring
    have hlim2 : Real.pi - 0 = Real.pi := by ring
    rw [hlim1, hlim2] at hsub
    rw [← hsub]
    refine intervalIntegral.integral_congr fun u _ => ?_
    dsimp only [f]
    rw [Real.cos_pi_sub, mul_neg, mul_neg]
  have hcomb : (∫ θ in (0 : ℝ)..Real.pi, f θ) =
      ∫ θ in (0 : ℝ)..(Real.pi / 2),
        (Real.exp (K * Real.cos θ) - Real.exp (-(K * Real.cos θ))) * Real.cos θ := by
    rw [hsplit, hfold]
    have hg1 : IntervalIntegrable f MeasureTheory.volume 0 (Real.pi / 2) :=
      hf_cont.intervalIntegrable 0 (Real.pi / 2)
    have hg2 : IntervalIntegrable (fun u => -(Real.exp (-(K * Real.cos u)) * Real.cos u))
        MeasureTheory.volume 0 (Real.pi / 2) :=
      (by fun_prop : Continuous fun u => -(Real.exp (-(K * Real.cos u)) * Real.cos u)).intervalIntegrable _ _
    rw [← intervalIntegral.integral_add hg1 hg2]
    refine intervalIntegral.integral_congr fun θ _ => ?_
    dsimp only [f]
    ring
  rw [hcomb]
  have hcont_diff : ContinuousOn
      (fun θ => (Real.exp (K * Real.cos θ) - Real.exp (-(K * Real.cos θ))) * Real.cos θ)
      (Set.Icc 0 (Real.pi / 2)) :=
    (by fun_prop : Continuous fun θ =>
      (Real.exp (K * Real.cos θ) - Real.exp (-(K * Real.cos θ))) * Real.cos θ).continuousOn
  have hnn : ∀ θ ∈ Set.Icc (0 : ℝ) (Real.pi / 2),
      0 ≤ (Real.exp (K * Real.cos θ) - Real.exp (-(K * Real.cos θ))) * Real.cos θ := by
    intro θ hθ
    have hcos_nn : 0 ≤ Real.cos θ := Real.cos_nonneg_of_mem_Icc ⟨by linarith [hθ.1, Real.pi_pos], hθ.2⟩
    have hkc_nn : 0 ≤ K * Real.cos θ := mul_nonneg hK.le hcos_nn
    have hexp_ge : Real.exp (-(K * Real.cos θ)) ≤ Real.exp (K * Real.cos θ) :=
      Real.exp_le_exp.mpr (by linarith)
    exact mul_nonneg (by linarith) hcos_nn
  have hpos0 : 0 < (Real.exp (K * Real.cos 0) - Real.exp (-(K * Real.cos 0))) * Real.cos 0 := by
    rw [Real.cos_zero, mul_one, mul_one]
    have hexp_lt : Real.exp (-K) < Real.exp K := Real.exp_lt_exp.mpr (by linarith)
    linarith
  exact intervalIntegral.integral_pos (by linarith [Real.pi_pos]) hcont_diff
    (fun θ hθ => hnn θ ⟨hθ.1.le, hθ.2⟩)
    ⟨0, ⟨le_rfl, by linarith [Real.pi_pos]⟩, hpos0⟩

/-- Discrete causal exponential tracking state `m_{t+1} = (1 - λ) m_t + λ θ_{t+1}` under
    noiseless linear drift `θ_t = Δ t`. -/
def causalEmaDrift (lam Δ : ℝ) : ℕ → ℝ
  | 0 => 0
  | t + 1 => (1 - lam) * causalEmaDrift lam Δ t + lam * (Δ * ((t + 1 : ℕ) : ℝ))

private lemma causalEmaDrift_lag_exact (lam Δ : ℝ) (hlam : lam ≠ 0) (t : ℕ) :
    Δ * (t : ℝ) - causalEmaDrift lam Δ t =
      ((1 - lam) / lam) * Δ * (1 - (1 - lam) ^ t) := by
  induction t with
  | zero =>
    simp [causalEmaDrift]
  | succ k ih =>
    simp only [causalEmaDrift, Nat.cast_add, Nat.cast_one, pow_succ]
    have hrec : Δ * ((k : ℝ) + 1) - ((1 - lam) * causalEmaDrift lam Δ k + lam * (Δ * ((k : ℝ) + 1))) =
        (1 - lam) * (Δ * (k : ℝ) - causalEmaDrift lam Δ k) + (1 - lam) * Δ := by ring
    rw [hrec, ih]
    field_simp [hlam]
    ring

private lemma geom_lag_lt_step {lam : ℝ} (hlam0 : 0 < lam) (hlam1 : lam < 1) :
    ∀ t : ℕ, 1 ≤ t → ((1 - lam) / lam) * (1 - (1 - lam) ^ t) < (t : ℝ) := by
  intro t ht
  have h1m0 : 0 < 1 - lam := by linarith
  have h1m1 : 1 - lam < 1 := by linarith
  have hkey : ∀ n : ℕ, 1 ≤ n → (1 - lam) * (1 - (1 - lam) ^ n) < lam * (n : ℝ) := by
    intro n hn
    induction n with
    | zero => omega
    | succ k ih =>
      rcases k with _ | m
      · simp only [zero_add, Nat.cast_one, pow_one, mul_one]
        have : (1 - lam) * lam < lam := by nlinarith
        linarith
      · have hk1 : 1 ≤ m + 1 := Nat.succ_le_succ (Nat.zero_le m)
        have ih' := ih hk1
        have hpow_succ : (1 - lam) ^ (m + 2) = (1 - lam) ^ (m + 1) * (1 - lam) := pow_succ _ _
        have hcast : ((m + 2 : ℕ) : ℝ) = ((m + 1 : ℕ) : ℝ) + 1 := by push_cast; ring
        rw [hcast]
        have hpow_m2_lt1 : (1 - lam) ^ (m + 2) < 1 :=
          pow_lt_one₀ h1m0.le h1m1 (Nat.succ_ne_zero (m + 1))
        nlinarith
  have h := hkey t ht
  rw [div_mul_eq_mul_div, div_lt_iff₀ hlam0]
  linarith

/-- **Edge 24b — Phase-Tracked Canonical `CLR` Coupling Survival (`dK/dt ≠ 0`) vs. Frozen Bridge (`dK/dt = 0`).**
    Couples `PacemakerCycle.adlerField` phase-bridge tracking directly to canonical `Foundation.Rung0.clrDrift`:
    1. **Frozen Bridge Collapse & Canonical `CLR` Pruning (`η_φ = 0`):**
       `PacemakerCycle.adlerField Ω 0 δ = Ω`; under nonzero drift `Ω ≠ 0`, alignment cosine hits `0` at
       `π / (2 |Ω|)` and `-1` at `π / |Ω|`; at ANY misaligned state `c ≤ 0` and any `η_K, r, K > 0`,
       canonical `Foundation.Rung0.clrDrift η_K r c K < 0` strictly (automatic CLR pruning);
    2. **Phase-Tracked Lock, Positive-Hemisphere ODE Lyapunov Descent & Canonical `CLR` Survival (`η_φ > |Ω|`):**
       Reusing `PacemakerCycle.adler_arcsin_root`, `δ* = arcsin(Ω / η_φ) ∈ (-π/2, π/2)` satisfies
       `adlerField Ω η_φ δ* = 0` with strictly positive alignment floor `c* = cos δ* = √(1 - (Ω / η_φ)²) > 0`,
       exact ODE Lyapunov derivative `HasDerivAt (fun s => 1 - cos(δ s - δ*)) (sin(δ t - δ*) * adlerField ...) t`,
       and strict pointwise negative drift `sin(δ - δ*) * adlerField Ω η_φ δ < 0` on the positive-cosine
       hemisphere `(-π/2, π/2) \ {δ*}` (strict subset of full `S¹` basin `(-π - δ*, π - δ*)`).
       Whenever `2 K / (c* R₀(K)) < r`, canonical `Foundation.Rung0.clrDrift η_K r c* K > 0` strictly sustains
       living coupling (`dK/dt > 0`) and exceeds any frozen misaligned state `c_frozen ≤ 0` by exact positive
       gap `η_K (c* - c_frozen) R₀(K) > 0`;
    3. **Discrete Causal Tracking Dominance (Noiseless Linear Drift):** Under `θ_t = Δ t` (`Δ ≠ 0`) with
       `0 < λ < 1`, living causal EMA lag stays strictly `< ((1 - λ) / λ) |Δ|` for ALL `t : ℕ`, strictly beats
       the frozen bridge lag `|Δ t|` for **ALL `t ≥ 1`**, and at `t > (1 - λ) / λ` frozen lag exceeds even
       the asymptotic steady-state ceiling `((1 - λ) / λ) |Δ|`. -/
theorem phase_tracked_clr_coupling_survival_over_frozen_bridge :
    (∀ (Ω : ℝ), Ω ≠ 0 →
      (∀ δ : ℝ, PacemakerCycle.adlerField Ω 0 δ = Ω) ∧
      Real.cos (Ω * (Real.pi / (2 * |Ω|))) = 0 ∧
      Real.cos (Ω * (Real.pi / |Ω|)) = -1 ∧
      ∀ (η_K r c K : ℝ), 0 < η_K → 0 < r → 0 < K → c ≤ 0 →
        Foundation.Rung0.clrDrift η_K r c K < 0) ∧
    (∀ (Ω η_φ : ℝ), |Ω| < η_φ →
      let δs := Real.arcsin (Ω / η_φ);
      let c_star := Real.cos δs;
      -Real.pi / 2 < δs ∧ δs < Real.pi / 2 ∧
      PacemakerCycle.adlerField Ω η_φ δs = 0 ∧
      c_star = Real.sqrt (1 - (Ω / η_φ) ^ 2) ∧
      0 < c_star ∧
      (∀ (δ : ℝ → ℝ) (t : ℝ),
        HasDerivAt δ (PacemakerCycle.adlerField Ω η_φ (δ t)) t →
        HasDerivAt (fun s => 1 - Real.cos (δ s - δs))
          (Real.sin (δ t - δs) * PacemakerCycle.adlerField Ω η_φ (δ t)) t) ∧
      (∀ δ : ℝ, -Real.pi / 2 < δ → δ < Real.pi / 2 → δ ≠ δs →
        Real.sin (δ - δs) * PacemakerCycle.adlerField Ω η_φ δ < 0) ∧
      (∀ (η_K r K c_frz : ℝ), 0 < η_K → 0 < r → 0 < K → c_frz ≤ 0 →
        Foundation.Rung0.clrDrift η_K r c_star K - Foundation.Rung0.clrDrift η_K r c_frz K =
          η_K * (c_star - c_frz) * Foundation.Bessel.R0 K ∧
        0 < Foundation.Rung0.clrDrift η_K r c_star K - Foundation.Rung0.clrDrift η_K r c_frz K ∧
        (2 * K / (c_star * Foundation.Bessel.R0 K) < r →
          0 < Foundation.Rung0.clrDrift η_K r c_star K))) ∧
    (∀ (lam Δ : ℝ), 0 < lam → lam < 1 → Δ ≠ 0 →
      (∀ t : ℕ, |Δ * (t : ℝ) - causalEmaDrift lam Δ t| < ((1 - lam) / lam) * |Δ|) ∧
      (∀ t : ℕ, 1 ≤ t → |Δ * (t : ℝ) - causalEmaDrift lam Δ t| < |Δ * (t : ℝ)|) ∧
      (∀ t : ℕ, (1 - lam) / lam < (t : ℝ) → ((1 - lam) / lam) * |Δ| < |Δ * (t : ℝ)|)) := by
  have hpart1 : ∀ (Ω : ℝ), Ω ≠ 0 →
      (∀ δ : ℝ, PacemakerCycle.adlerField Ω 0 δ = Ω) ∧
      Real.cos (Ω * (Real.pi / (2 * |Ω|))) = 0 ∧
      Real.cos (Ω * (Real.pi / |Ω|)) = -1 ∧
      ∀ (η_K r c K : ℝ), 0 < η_K → 0 < r → 0 < K → c ≤ 0 →
        Foundation.Rung0.clrDrift η_K r c K < 0 := by
    intro Ω hΩ
    have hzero : ∀ δ : ℝ, PacemakerCycle.adlerField Ω 0 δ = Ω := fun δ => by
      unfold PacemakerCycle.adlerField
      ring
    have hcos : Real.cos (Ω * (Real.pi / (2 * |Ω|))) = 0 ∧
        Real.cos (Ω * (Real.pi / |Ω|)) = -1 := by
      rcases lt_or_gt_of_ne hΩ with hneg | hpos
      · have habs : |Ω| = -Ω := abs_of_neg hneg
        have h1 : Ω * (Real.pi / (2 * |Ω|)) = -(Real.pi / 2) := by
          rw [habs]; field_simp [hΩ]
        have h2 : Ω * (Real.pi / |Ω|) = -Real.pi := by
          rw [habs]; field_simp [hΩ]
        rw [h1, h2, Real.cos_neg, Real.cos_pi_div_two, Real.cos_neg, Real.cos_pi]
        exact ⟨rfl, rfl⟩
      · have habs : |Ω| = Ω := abs_of_pos hpos
        have h1 : Ω * (Real.pi / (2 * |Ω|)) = Real.pi / 2 := by
          rw [habs]; field_simp [hΩ]
        have h2 : Ω * (Real.pi / |Ω|) = Real.pi := by
          rw [habs]; field_simp [hΩ]
        rw [h1, h2, Real.cos_pi_div_two, Real.cos_pi]
        exact ⟨rfl, rfl⟩
    have hprune : ∀ (η_K r c K : ℝ), 0 < η_K → 0 < r → 0 < K → c ≤ 0 →
        Foundation.Rung0.clrDrift η_K r c K < 0 := by
      intro η_K r c K hηK hr hK hc
      unfold Foundation.Rung0.clrDrift
      have hR0 : 0 < Foundation.Bessel.R0 K := bessel_R0_pos_of_pos hK
      have hcR : c * Foundation.Bessel.R0 K ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hc hR0.le
      have hdec : 0 < 2 * K / r := div_pos (by linarith) hr
      nlinarith
    exact ⟨hzero, hcos.1, hcos.2, hprune⟩
  have hpart2 : ∀ (Ω η_φ : ℝ), |Ω| < η_φ →
      let δs := Real.arcsin (Ω / η_φ);
      let c_star := Real.cos δs;
      -Real.pi / 2 < δs ∧ δs < Real.pi / 2 ∧
      PacemakerCycle.adlerField Ω η_φ δs = 0 ∧
      c_star = Real.sqrt (1 - (Ω / η_φ) ^ 2) ∧
      0 < c_star ∧
      (∀ (δ : ℝ → ℝ) (t : ℝ),
        HasDerivAt δ (PacemakerCycle.adlerField Ω η_φ (δ t)) t →
        HasDerivAt (fun s => 1 - Real.cos (δ s - δs))
          (Real.sin (δ t - δs) * PacemakerCycle.adlerField Ω η_φ (δ t)) t) ∧
      (∀ δ : ℝ, -Real.pi / 2 < δ → δ < Real.pi / 2 → δ ≠ δs →
        Real.sin (δ - δs) * PacemakerCycle.adlerField Ω η_φ δ < 0) ∧
      (∀ (η_K r K c_frz : ℝ), 0 < η_K → 0 < r → 0 < K → c_frz ≤ 0 →
        Foundation.Rung0.clrDrift η_K r c_star K - Foundation.Rung0.clrDrift η_K r c_frz K =
          η_K * (c_star - c_frz) * Foundation.Bessel.R0 K ∧
        0 < Foundation.Rung0.clrDrift η_K r c_star K - Foundation.Rung0.clrDrift η_K r c_frz K ∧
        (2 * K / (c_star * Foundation.Bessel.R0 K) < r →
          0 < Foundation.Rung0.clrDrift η_K r c_star K)) := by
    intro Ω η_φ hη
    have hη_pos : 0 < η_φ := lt_of_le_of_lt (abs_nonneg Ω) hη
    have hratio_abs : |Ω / η_φ| < 1 := by
      rw [abs_div, abs_of_pos hη_pos, div_lt_one hη_pos]
      exact hη
    have hratio_gt : -1 < Ω / η_φ := (abs_lt.mp hratio_abs).1
    have hratio_lt : Ω / η_φ < 1 := (abs_lt.mp hratio_abs).2
    set δs := Real.arcsin (Ω / η_φ)
    set c_star := Real.cos δs
    have hlo : -(Real.pi / 2) < δs := by
      have h := Real.strictMonoOn_arcsin (show (-1 : ℝ) ∈ Set.Icc (-1) 1 by norm_num)
        ⟨hratio_gt.le, hratio_lt.le⟩ hratio_gt
      rwa [Real.arcsin_neg_one] at h
    have hhi : δs < Real.pi / 2 := by
      have h := Real.strictMonoOn_arcsin ⟨hratio_gt.le, hratio_lt.le⟩
        (show (1 : ℝ) ∈ Set.Icc (-1) 1 by norm_num) hratio_lt
      rwa [Real.arcsin_one] at h
    have hfix : PacemakerCycle.adlerField Ω η_φ δs = 0 :=
      PacemakerCycle.adler_arcsin_root hη_pos hη.le
    have hsin : Real.sin δs = Ω / η_φ := Real.sin_arcsin hratio_gt.le hratio_lt.le
    have hcos_eq : c_star = Real.sqrt (1 - (Ω / η_φ) ^ 2) := Real.cos_arcsin (Ω / η_φ)
    have hcos_pos : 0 < c_star := by
      rw [hcos_eq]
      exact Real.sqrt_pos.mpr (by nlinarith [sq_abs (Ω / η_φ)])
    have hode : ∀ (δ : ℝ → ℝ) (t : ℝ),
        HasDerivAt δ (PacemakerCycle.adlerField Ω η_φ (δ t)) t →
        HasDerivAt (fun s => 1 - Real.cos (δ s - δs))
          (Real.sin (δ t - δs) * PacemakerCycle.adlerField Ω η_φ (δ t)) t := by
      intro δ t hδ
      have hsub : HasDerivAt (fun s => δ s - δs) (PacemakerCycle.adlerField Ω η_φ (δ t)) t := by
        simpa using hδ.sub_const δs
      have hcos_d : HasDerivAt (fun s => Real.cos (δ s - δs))
          (-Real.sin (δ t - δs) * PacemakerCycle.adlerField Ω η_φ (δ t)) t := by
        simpa only [Function.comp_def] using (Real.hasDerivAt_cos (δ t - δs)).comp t hsub
      convert hcos_d.const_sub (1 : ℝ) using 1
      ring
    have hlyap : ∀ δ : ℝ, -Real.pi / 2 < δ → δ < Real.pi / 2 → δ ≠ δs →
        Real.sin (δ - δs) * PacemakerCycle.adlerField Ω η_φ δ < 0 := by
      intro δ hδlo hδhi hne
      have hfld : PacemakerCycle.adlerField Ω η_φ δ = -η_φ * (Real.sin δ - Real.sin δs) := by
        unfold PacemakerCycle.adlerField
        rw [hsin]
        field_simp [hη_pos.ne']
        ring
      rw [hfld]
      have hsin_diff_sgn : 0 < Real.sin (δ - δs) * (Real.sin δ - Real.sin δs) := by
        rcases lt_or_gt_of_ne hne with hlt | hgt
        · have hs1 : Real.sin (δ - δs) < 0 := by
            have hpos := Real.sin_pos_of_pos_of_lt_pi (by linarith : 0 < -(δ - δs))
              (by linarith : -(δ - δs) < Real.pi)
            rw [Real.sin_neg] at hpos
            linarith
          have hs2 : Real.sin δ < Real.sin δs :=
            Real.strictMonoOn_sin ⟨by linarith, by linarith⟩ ⟨by linarith, by linarith⟩ hlt
          nlinarith
        · have hs1 : 0 < Real.sin (δ - δs) :=
            Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
          have hs2 : Real.sin δs < Real.sin δ :=
            Real.strictMonoOn_sin ⟨by linarith, by linarith⟩ ⟨by linarith, by linarith⟩ hgt
          nlinarith
      nlinarith
    have hclr : ∀ (η_K r K c_frz : ℝ), 0 < η_K → 0 < r → 0 < K → c_frz ≤ 0 →
        Foundation.Rung0.clrDrift η_K r c_star K - Foundation.Rung0.clrDrift η_K r c_frz K =
          η_K * (c_star - c_frz) * Foundation.Bessel.R0 K ∧
        0 < Foundation.Rung0.clrDrift η_K r c_star K - Foundation.Rung0.clrDrift η_K r c_frz K ∧
        (2 * K / (c_star * Foundation.Bessel.R0 K) < r →
          0 < Foundation.Rung0.clrDrift η_K r c_star K) := by
      intro η_K r K c_frz hηK hr hK hcfrz
      have hR0 : 0 < Foundation.Bessel.R0 K := bessel_R0_pos_of_pos hK
      have hgap : Foundation.Rung0.clrDrift η_K r c_star K -
          Foundation.Rung0.clrDrift η_K r c_frz K =
          η_K * (c_star - c_frz) * Foundation.Bessel.R0 K := by
        unfold Foundation.Rung0.clrDrift
        ring
      have hgap_pos : 0 < Foundation.Rung0.clrDrift η_K r c_star K -
          Foundation.Rung0.clrDrift η_K r c_frz K := by
        rw [hgap]
        exact mul_pos (mul_pos hηK (by linarith)) hR0
      refine ⟨hgap, hgap_pos, fun hrcrit => ?_⟩
      unfold Foundation.Rung0.clrDrift
      have hcR_pos : 0 < c_star * Foundation.Bessel.R0 K := mul_pos hcos_pos hR0
      have hmul : 2 * K < r * (c_star * Foundation.Bessel.R0 K) := by
        have h := (div_lt_iff₀ hcR_pos).mp hrcrit
        linarith
      have hdiv : 2 * K / r < c_star * Foundation.Bessel.R0 K := by
        rw [div_lt_iff₀ hr]
        linarith
      nlinarith
    exact ⟨by linarith, hhi, hfix, hcos_eq, hcos_pos, hode, hlyap, hclr⟩
  have hpart3 : ∀ (lam Δ : ℝ), 0 < lam → lam < 1 → Δ ≠ 0 →
      (∀ t : ℕ, |Δ * (t : ℝ) - causalEmaDrift lam Δ t| < ((1 - lam) / lam) * |Δ|) ∧
      (∀ t : ℕ, 1 ≤ t → |Δ * (t : ℝ) - causalEmaDrift lam Δ t| < |Δ * (t : ℝ)|) ∧
      (∀ t : ℕ, (1 - lam) / lam < (t : ℝ) → ((1 - lam) / lam) * |Δ| < |Δ * (t : ℝ)|) := by
    intro lam Δ hlam0 hlam1 hΔ
    have h1m_pos : 0 < 1 - lam := by linarith
    have hfrac_pos : 0 < (1 - lam) / lam := div_pos h1m_pos hlam0
    have hΔ_pos : 0 < |Δ| := abs_pos.mpr hΔ
    have hlag_abs : ∀ t : ℕ,
        |Δ * (t : ℝ) - causalEmaDrift lam Δ t| =
          ((1 - lam) / lam) * (1 - (1 - lam) ^ t) * |Δ| := by
      intro t
      rw [causalEmaDrift_lag_exact lam Δ hlam0.ne' t, abs_mul, abs_mul, abs_of_pos hfrac_pos]
      have hpow_le : (1 - lam) ^ t ≤ 1 := pow_le_one₀ h1m_pos.le (by linarith)
      rw [abs_of_nonneg (by linarith : 0 ≤ 1 - (1 - lam) ^ t)]
      ring
    have hbound : ∀ t : ℕ, |Δ * (t : ℝ) - causalEmaDrift lam Δ t| < ((1 - lam) / lam) * |Δ| := by
      intro t
      rw [hlag_abs]
      have hpow_pos : 0 < (1 - lam) ^ t := pow_pos h1m_pos t
      have hcoeff_pos : 0 < ((1 - lam) / lam) * |Δ| := mul_pos hfrac_pos hΔ_pos
      nlinarith
    have hbeat_all : ∀ t : ℕ, 1 ≤ t → |Δ * (t : ℝ) - causalEmaDrift lam Δ t| < |Δ * (t : ℝ)| := by
      intro t ht
      rw [hlag_abs, abs_mul, show |(t : ℝ)| = (t : ℝ) from abs_of_nonneg (Nat.cast_nonneg t)]
      have hgeom := geom_lag_lt_step hlam0 hlam1 t ht
      nlinarith
    have hceil : ∀ t : ℕ, (1 - lam) / lam < (t : ℝ) → ((1 - lam) / lam) * |Δ| < |Δ * (t : ℝ)| := by
      intro t ht
      rw [abs_mul, show |(t : ℝ)| = (t : ℝ) from abs_of_nonneg (Nat.cast_nonneg t)]
      nlinarith
    exact ⟨hbound, hbeat_all, hceil⟩
  exact ⟨hpart1, hpart2, hpart3⟩

/-! ## Edge 24c: Bidirectional Closed-Loop Linear Efference-Copy Stability & Self-Echo Elimination -/

/-- One step of a 1D zero-delay bidirectional Brain <-> Living-Mind closed loop on `ℂ`:
    human EEG returns `y_t = s_t + g * u_t` (internal thought `s_t` + sensory reafferent echo `g * u_t`),
    Living Mind applies online linear subtractive efference-copy cancellation (`y_t - g_hat * u_t`,
    distinct from `ReafferentCut.lean`'s rank-1 coupling-matrix directional weight erasure) and
    updates `u_{t+1} = a * u_t + b * (y_t - g_hat * u_t)`. -/
def closedLoopStep (a b g g_hat u s : ℂ) : ℂ :=
  a * u + b * ((s + g * u) - g_hat * u)

/-- Iterated closed-loop Living Mind state trajectory driven by internal human thought stream `s : ℕ → ℂ`. -/
def closedLoopTraj (a b g g_hat u₀ : ℂ) (s : ℕ → ℂ) : ℕ → ℂ
  | 0 => u₀
  | t + 1 => closedLoopStep a b g g_hat (closedLoopTraj a b g g_hat u₀ s t) (s t)

private lemma closedLoopStep_eq (a b g g_hat u s : ℂ) :
    closedLoopStep a b g g_hat u s = (a + b * (g - g_hat)) * u + b * s := by
  unfold closedLoopStep
  ring

private lemma closedLoopTraj_zero_thought (a b g g_hat u₀ : ℂ) (t : ℕ) :
    closedLoopTraj a b g g_hat u₀ (fun _ => 0) t = (a + b * (g - g_hat)) ^ t * u₀ := by
  induction t with
  | zero =>
    simp [closedLoopTraj]
  | succ k ih =>
    simp only [closedLoopTraj, closedLoopStep_eq, mul_zero, add_zero, ih, pow_succ']
    ring

private lemma closedLoopTraj_exact_cut (a b g u₀ : ℂ) (s : ℕ → ℂ) (t : ℕ) :
    closedLoopTraj a b g g u₀ s t =
      a ^ t * u₀ + ∑ k ∈ Finset.range t, a ^ (t - 1 - k) * (b * s k) := by
  induction t with
  | zero =>
    simp [closedLoopTraj]
  | succ n ih =>
    simp only [closedLoopTraj, closedLoopStep_eq, sub_self, mul_zero, add_zero, ih,
      Finset.sum_range_succ, Nat.add_sub_cancel, Nat.sub_self, pow_zero, one_mul]
    rw [mul_add, Finset.mul_sum]
    have hsum : ∑ k ∈ Finset.range n, a * (a ^ (n - 1 - k) * (b * s k)) =
        ∑ k ∈ Finset.range n, a ^ (n - k) * (b * s k) := by
      refine Finset.sum_congr rfl fun k hk => ?_
      have hklt : k < n := Finset.mem_range.mp hk
      have hexp : n - k = (n - 1 - k) + 1 := by omega
      rw [hexp, pow_succ']
      ring
    rw [hsum, ← mul_assoc, ← pow_succ']
    ring

/-- **Edge 24c — Bidirectional Closed-Loop Linear Efference-Copy Stability, Self-Echo Runaway & Imperfect-Cut Margin.**
    1. **Exact Closed-Loop Pole:** `closedLoopStep a b g g_hat u s = (a + b (g - g_hat)) u + b s`;
    2. **Uncut Self-Echo Norm & Runaway (`g_hat = 0`, `s ≡ 0`):** Exact norm
       `‖u_t‖ = ‖a + b g‖^t ‖u_0‖`; whenever `1 ≤ ‖a + b g‖`, the uncut loop never decays
       (`‖u_0‖ ≤ ‖u_t‖`), and whenever `1 < ‖a + b g‖` and `u_0 ≠ 0`, `‖u_t‖ → +∞` exponentially
       (even when open-loop `‖a‖ < 1` and human thought `s ≡ 0`);
    3. **Exact Efference-Copy Echo Elimination (`g_hat = g`):** For ANY sensory feedback gain `g`,
       the response to genuine human thought `s` is exact `a^t u_0 + ∑_{k<t} a^(t-1-k) b s_k`
       (zero `g`-dependence!), and zero-thought self-echo decays exponentially to `0` when `‖a‖ < 1`;
    4. **Imperfect-Cut Stability Margin:** Whenever `‖b‖ * ‖g - g_hat‖ < 1 - ‖a‖`, the closed-loop
       pole remains strictly contractive (`‖a + b (g - g_hat)‖ < 1`) and zero-thought self-echo
       decays exponentially to `0`. -/
theorem bidirectional_closed_loop_reafferent_cut_stability_and_echo_elimination :
    (∀ (a b g g_hat u s : ℂ),
      closedLoopStep a b g g_hat u s = (a + b * (g - g_hat)) * u + b * s) ∧
    (∀ (a b g u₀ : ℂ),
      (∀ t : ℕ, ‖closedLoopTraj a b g 0 u₀ (fun _ => 0) t‖ = ‖a + b * g‖ ^ t * ‖u₀‖) ∧
      (1 ≤ ‖a + b * g‖ → ∀ t : ℕ, ‖u₀‖ ≤ ‖closedLoopTraj a b g 0 u₀ (fun _ => 0) t‖) ∧
      (1 < ‖a + b * g‖ → u₀ ≠ 0 →
        Tendsto (fun t => ‖closedLoopTraj a b g 0 u₀ (fun _ => 0) t‖) atTop atTop)) ∧
    (∀ (a b g u₀ : ℂ),
      (∀ (s : ℕ → ℂ) (t : ℕ), closedLoopTraj a b g g u₀ s t =
        a ^ t * u₀ + ∑ k ∈ Finset.range t, a ^ (t - 1 - k) * (b * s k)) ∧
      (‖a‖ < 1 →
        Tendsto (fun t => ‖closedLoopTraj a b g g u₀ (fun _ => 0) t‖) atTop (nhds 0))) ∧
    (∀ (a b g g_hat u₀ : ℂ), ‖b‖ * ‖g - g_hat‖ < 1 - ‖a‖ →
      ‖a + b * (g - g_hat)‖ < 1 ∧
      Tendsto (fun t => ‖closedLoopTraj a b g g_hat u₀ (fun _ => 0) t‖) atTop (nhds 0)) := by
  have hpart1 : ∀ a b g g_hat u s,
      closedLoopStep a b g g_hat u s = (a + b * (g - g_hat)) * u + b * s := closedLoopStep_eq
  have hpart2 : ∀ (a b g u₀ : ℂ),
      (∀ t : ℕ, ‖closedLoopTraj a b g 0 u₀ (fun _ => 0) t‖ = ‖a + b * g‖ ^ t * ‖u₀‖) ∧
      (1 ≤ ‖a + b * g‖ → ∀ t : ℕ, ‖u₀‖ ≤ ‖closedLoopTraj a b g 0 u₀ (fun _ => 0) t‖) ∧
      (1 < ‖a + b * g‖ → u₀ ≠ 0 →
        Tendsto (fun t => ‖closedLoopTraj a b g 0 u₀ (fun _ => 0) t‖) atTop atTop) := by
    intro a b g u₀
    have hnorm : ∀ t : ℕ,
        ‖closedLoopTraj a b g 0 u₀ (fun _ => 0) t‖ = ‖a + b * g‖ ^ t * ‖u₀‖ := by
      intro t
      rw [closedLoopTraj_zero_thought, sub_zero, norm_mul, norm_pow]
    refine ⟨hnorm, fun hge t => ?_, fun hgt hu0 => ?_⟩
    · rw [hnorm]
      have hpow : 1 ≤ ‖a + b * g‖ ^ t := one_le_pow₀ hge
      nlinarith [norm_nonneg u₀]
    · simp_rw [hnorm]
      exact (tendsto_pow_atTop_atTop_of_one_lt hgt).atTop_mul_const (norm_pos_iff.mpr hu0)
  have hpart3 : ∀ (a b g u₀ : ℂ),
      (∀ (s : ℕ → ℂ) (t : ℕ), closedLoopTraj a b g g u₀ s t =
        a ^ t * u₀ + ∑ k ∈ Finset.range t, a ^ (t - 1 - k) * (b * s k)) ∧
      (‖a‖ < 1 →
        Tendsto (fun t => ‖closedLoopTraj a b g g u₀ (fun _ => 0) t‖) atTop (nhds 0)) := by
    intro a b g u₀
    refine ⟨fun s t => closedLoopTraj_exact_cut a b g u₀ s t, fun ha => ?_⟩
    have hnorm : ∀ t : ℕ, ‖closedLoopTraj a b g g u₀ (fun _ => 0) t‖ = ‖a‖ ^ t * ‖u₀‖ := by
      intro t
      rw [closedLoopTraj_zero_thought, sub_self, mul_zero, add_zero, norm_mul, norm_pow]
    simp_rw [hnorm]
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (norm_nonneg a) ha).mul_const ‖u₀‖
  have hpart4 : ∀ (a b g g_hat u₀ : ℂ), ‖b‖ * ‖g - g_hat‖ < 1 - ‖a‖ →
      ‖a + b * (g - g_hat)‖ < 1 ∧
      Tendsto (fun t => ‖closedLoopTraj a b g g_hat u₀ (fun _ => 0) t‖) atTop (nhds 0) := by
    intro a b g g_hat u₀ hmarg
    have hpole : ‖a + b * (g - g_hat)‖ < 1 := by
      calc ‖a + b * (g - g_hat)‖
          ≤ ‖a‖ + ‖b * (g - g_hat)‖ := norm_add_le _ _
        _ = ‖a‖ + ‖b‖ * ‖g - g_hat‖ := by rw [norm_mul]
        _ < 1 := by linarith
    refine ⟨hpole, ?_⟩
    have hnorm : ∀ t : ℕ,
        ‖closedLoopTraj a b g g_hat u₀ (fun _ => 0) t‖ = ‖a + b * (g - g_hat)‖ ^ t * ‖u₀‖ := by
      intro t
      rw [closedLoopTraj_zero_thought, norm_mul, norm_pow]
    simp_rw [hnorm]
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (norm_nonneg _) hpole).mul_const ‖u₀‖
  exact ⟨hpart1, hpart2, hpart3, hpart4⟩

/-! ## Edge 24d: Active Perturbational Interferometry Fisher Information Gain Over Passive EEG -/

/-- Scalar linear-Gaussian Fisher information `h² / σ²` for homoscedastic observation `y = c + h θ + ε`
    with `Var(ε) = σ²`. -/
def gaussianFisher (h σ2 : ℝ) : ℝ :=
  h ^ 2 / σ2

/-- Total Fisher information from a balanced differential probe pair `(+u, -u)` with bilinear
    state-dependent sensitivity `g` and baseline passive gain `h₀`:
    `I_pair = ((h₀ + g u)² + (h₀ - g u)²) / σ² = 2 h₀² / σ² + 2 (g u)² / σ²`. -/
def differentialProbePairFisher (h₀ g u σ2 : ℝ) : ℝ :=
  gaussianFisher (h₀ + g * u) σ2 + gaussianFisher (h₀ - g * u) σ2

/-- Exact differential estimator Fisher information from
    `d = (y_+ - y_-) / 2 = g u θ + (ε_+ - ε_-) / 2` (noise variance `σ² / 2`), completely invariant
    to BOTH additive static drift `c` AND multiplicative passive baseline gain `h₀`:
    `I_diff = (g u)² / (σ² / 2) = 2 (g u)² / σ²`. -/
def driftCanceledDiffFisher (g u σ2 : ℝ) : ℝ :=
  (g * u) ^ 2 / (σ2 / 2)

/-- **Edge 24d — Active Perturbational Interferometry Strictly Beats Passive Open-Loop EEG (Linear-Gaussian Bilinear Regime).**
    1. **Single Constructively Aligned Probe Gain:** For `σ² > 0`, `g u ≠ 0`, and `0 ≤ h₀ * (g u)`,
       `gaussianFisher (h₀ + g u) σ² = gaussianFisher h₀ σ² + (2 h₀ g u + (g u)²) / σ² > gaussianFisher h₀ σ²`,
       with strict Cramér–Rao variance reduction `1 / I_active < 1 / I_passive` (when `h₀ ≠ 0`);
    2. **Balanced Differential Probe Pair (`+u, -u`):**
       - Exact 2-measurement Fisher decomposition
         `differentialProbePairFisher h₀ g u σ² = 2 * gaussianFisher h₀ σ² + 2 * (g u)² / σ²`,
         strictly exceeding two passive snapshots `2 * gaussianFisher h₀ σ²` for ANY `h₀ : ℝ` (regardless of sign!)
         whenever `g u ≠ 0`;
       - Exact static-drift AND baseline-gain cancellation: for ANY additive static drift `c : ℝ`,
         `((c + (h₀ + g u) θ) - (c + (h₀ - g u) θ)) / 2 = g u θ`, yielding
         `driftCanceledDiffFisher g u σ² = 2 (g u)² / σ² > 0` EVEN AT THE PASSIVE BLIND SPOT `h₀ = 0`!
    3. **Strict Prefix-Monotone Multi-Probe Accumulation & Cramér–Rao Contraction:** For any probe
       sequence `u : ℕ → ℝ` with informative probes `∀ k, g * u k ≠ 0`, cumulative differential Fisher
       information equals `∑ k ∈ range n, 2 (g u_k)² / σ²`, increases strictly for every `m < n`, and
       strictly lowers the Cramér–Rao variance floor `(I_prior + ∑_{k<n} I_k)⁻¹ < (I_prior + ∑_{k<m} I_k)⁻¹`. -/
theorem active_perturbational_interferometry_fisher_gain_over_passive_eeg :
    (∀ (h₀ g u σ2 : ℝ), 0 < σ2 → g * u ≠ 0 → 0 ≤ h₀ * (g * u) →
      gaussianFisher (h₀ + g * u) σ2 =
        gaussianFisher h₀ σ2 + (2 * h₀ * (g * u) + (g * u) ^ 2) / σ2 ∧
      gaussianFisher h₀ σ2 < gaussianFisher (h₀ + g * u) σ2 ∧
      (h₀ ≠ 0 → (gaussianFisher (h₀ + g * u) σ2)⁻¹ < (gaussianFisher h₀ σ2)⁻¹)) ∧
    (∀ (c h₀ g u θ σ2 : ℝ), 0 < σ2 → g * u ≠ 0 →
      differentialProbePairFisher h₀ g u σ2 =
        2 * gaussianFisher h₀ σ2 + 2 * (g * u) ^ 2 / σ2 ∧
      2 * gaussianFisher h₀ σ2 < differentialProbePairFisher h₀ g u σ2 ∧
      ((c + (h₀ + g * u) * θ) - (c + (h₀ - g * u) * θ)) / 2 = g * u * θ ∧
      driftCanceledDiffFisher g u σ2 = 2 * (g * u) ^ 2 / σ2 ∧
      0 < driftCanceledDiffFisher g u σ2) ∧
    (∀ (I_prior g σ2 : ℝ) (u : ℕ → ℝ),
      0 < I_prior → 0 < σ2 → (∀ k : ℕ, g * u k ≠ 0) →
      (∀ n : ℕ,
        ∑ k ∈ Finset.range n, driftCanceledDiffFisher g (u k) σ2 =
          ∑ k ∈ Finset.range n, 2 * (g * u k) ^ 2 / σ2) ∧
      (∀ m n : ℕ, m < n →
        I_prior + ∑ k ∈ Finset.range m, driftCanceledDiffFisher g (u k) σ2 <
          I_prior + ∑ k ∈ Finset.range n, driftCanceledDiffFisher g (u k) σ2 ∧
        (I_prior + ∑ k ∈ Finset.range n, driftCanceledDiffFisher g (u k) σ2)⁻¹ <
          (I_prior + ∑ k ∈ Finset.range m, driftCanceledDiffFisher g (u k) σ2)⁻¹)) := by
  have hpart1 : ∀ (h₀ g u σ2 : ℝ), 0 < σ2 → g * u ≠ 0 → 0 ≤ h₀ * (g * u) →
      gaussianFisher (h₀ + g * u) σ2 =
        gaussianFisher h₀ σ2 + (2 * h₀ * (g * u) + (g * u) ^ 2) / σ2 ∧
      gaussianFisher h₀ σ2 < gaussianFisher (h₀ + g * u) σ2 ∧
      (h₀ ≠ 0 → (gaussianFisher (h₀ + g * u) σ2)⁻¹ < (gaussianFisher h₀ σ2)⁻¹) := by
    intro h₀ g u σ2 hσ hgu halign
    have hid : gaussianFisher (h₀ + g * u) σ2 =
        gaussianFisher h₀ σ2 + (2 * h₀ * (g * u) + (g * u) ^ 2) / σ2 := by
      unfold gaussianFisher
      field_simp [hσ.ne']
      ring
    have hgain : 0 < (2 * h₀ * (g * u) + (g * u) ^ 2) / σ2 :=
      div_pos (by nlinarith [sq_pos_of_ne_zero hgu]) hσ
    have hlt : gaussianFisher h₀ σ2 < gaussianFisher (h₀ + g * u) σ2 := by linarith
    refine ⟨hid, hlt, fun hh0 => ?_⟩
    have hpass_pos : 0 < gaussianFisher h₀ σ2 :=
      div_pos (sq_pos_of_ne_zero hh0) hσ
    exact inv_strictAnti₀ hpass_pos hlt
  have hpart2 : ∀ (c h₀ g u θ σ2 : ℝ), 0 < σ2 → g * u ≠ 0 →
      differentialProbePairFisher h₀ g u σ2 =
        2 * gaussianFisher h₀ σ2 + 2 * (g * u) ^ 2 / σ2 ∧
      2 * gaussianFisher h₀ σ2 < differentialProbePairFisher h₀ g u σ2 ∧
      ((c + (h₀ + g * u) * θ) - (c + (h₀ - g * u) * θ)) / 2 = g * u * θ ∧
      driftCanceledDiffFisher g u σ2 = 2 * (g * u) ^ 2 / σ2 ∧
      0 < driftCanceledDiffFisher g u σ2 := by
    intro c h₀ g u θ σ2 hσ hgu
    have hdecomp : differentialProbePairFisher h₀ g u σ2 =
        2 * gaussianFisher h₀ σ2 + 2 * (g * u) ^ 2 / σ2 := by
      unfold differentialProbePairFisher gaussianFisher
      field_simp [hσ.ne']
      ring
    have hpos_term : 0 < 2 * (g * u) ^ 2 / σ2 :=
      div_pos (mul_pos (by norm_num) (sq_pos_of_ne_zero hgu)) hσ
    have hdiff_eq : driftCanceledDiffFisher g u σ2 = 2 * (g * u) ^ 2 / σ2 := by
      unfold driftCanceledDiffFisher
      field_simp [hσ.ne']
    exact ⟨hdecomp, by linarith, by ring, hdiff_eq, by linarith⟩
  have hpart3 : ∀ (I_prior g σ2 : ℝ) (u : ℕ → ℝ),
      0 < I_prior → 0 < σ2 → (∀ k : ℕ, g * u k ≠ 0) →
      (∀ n : ℕ,
        ∑ k ∈ Finset.range n, driftCanceledDiffFisher g (u k) σ2 =
          ∑ k ∈ Finset.range n, 2 * (g * u k) ^ 2 / σ2) ∧
      (∀ m n : ℕ, m < n →
        I_prior + ∑ k ∈ Finset.range m, driftCanceledDiffFisher g (u k) σ2 <
          I_prior + ∑ k ∈ Finset.range n, driftCanceledDiffFisher g (u k) σ2 ∧
        (I_prior + ∑ k ∈ Finset.range n, driftCanceledDiffFisher g (u k) σ2)⁻¹ <
          (I_prior + ∑ k ∈ Finset.range m, driftCanceledDiffFisher g (u k) σ2)⁻¹) := by
    intro I_prior g σ2 u hIp hσ hgu
    have hterm_eq : ∀ k : ℕ, driftCanceledDiffFisher g (u k) σ2 = 2 * (g * u k) ^ 2 / σ2 := by
      intro k
      unfold driftCanceledDiffFisher
      field_simp [hσ.ne']
    have hterm_pos : ∀ k : ℕ, 0 < driftCanceledDiffFisher g (u k) σ2 := fun k =>
      div_pos (sq_pos_of_ne_zero (hgu k)) (by linarith)
    have hsum_eq : ∀ n : ℕ,
        ∑ k ∈ Finset.range n, driftCanceledDiffFisher g (u k) σ2 =
          ∑ k ∈ Finset.range n, 2 * (g * u k) ^ 2 / σ2 := fun n =>
      Finset.sum_congr rfl fun k _ => hterm_eq k
    refine ⟨hsum_eq, fun m n hmn => ?_⟩
    have hsub : Finset.range m ⊆ Finset.range n := Finset.range_mono hmn.le
    have hsum_lt : ∑ k ∈ Finset.range m, driftCanceledDiffFisher g (u k) σ2 <
        ∑ k ∈ Finset.range n, driftCanceledDiffFisher g (u k) σ2 :=
      Finset.sum_lt_sum_of_subset hsub (Finset.mem_range.mpr hmn)
        (by simp [Finset.mem_range]) (hterm_pos m) (fun k _ _ => (hterm_pos k).le)
    have hm_nn : 0 ≤ ∑ k ∈ Finset.range m, driftCanceledDiffFisher g (u k) σ2 :=
      Finset.sum_nonneg fun k _ => (hterm_pos k).le
    have hm_pos : 0 < I_prior + ∑ k ∈ Finset.range m, driftCanceledDiffFisher g (u k) σ2 := by
      linarith
    have hlt : I_prior + ∑ k ∈ Finset.range m, driftCanceledDiffFisher g (u k) σ2 <
        I_prior + ∑ k ∈ Finset.range n, driftCanceledDiffFisher g (u k) σ2 := by
      linarith
    exact ⟨hlt, inv_strictAnti₀ hm_pos hlt⟩
  exact ⟨hpart1, hpart2, hpart3⟩

end

/-! ## Registered `Foundation.Meta` Nodes (`rung := 0`, computable) -/

section RegisteredNodes

def node_coupled_phase_space_observer_contraction_and_dynamic_snr_gain : NodeMeta :=
  { decl := ``coupled_phase_space_observer_contraction_and_dynamic_snr_gain,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 24A (COUPLED PHASE-SPACE OBSERVER CONTRACTION & UNIQUE OPTIMAL DYNAMIC SNR GAIN): covariant complex observer contracts rotating orbits exponentially, eliminates static-EMA phase-lag bias with exact error norm, satisfies exact stationary variance fixed-point, and attains strict unique global Riccati-optimal pinning gain α* (P* = α* σ² < σ²)",
    paper := "Zero-NN Brain <-> Living-Mind Phase-Space Coupling, Phase-Tracked CLR Survival & Closed-Loop Efference-Copy Laws (Edge 24)" }

def node_phase_tracked_clr_coupling_survival_over_frozen_bridge : NodeMeta :=
  { decl := ``phase_tracked_clr_coupling_survival_over_frozen_bridge,
    rung := 0, kind := .proven, root := .rooted, imports := [],
    title := "EDGE 24B (PHASE-TRACKED CANONICAL CLR COUPLING SURVIVAL VS FROZEN BRIDGE): frozen bridge undergoes cosine collapse and automatic canonical CLR pruning (dK/dt < 0 at c ≤ 0), while Adler phase tracking (η_φ > |Ω|) locks on (-π/2, π/2) with c* = √(1 - (Ω/η_φ)²), positive-hemisphere ODE Lyapunov descent, supercritical canonical CLR reinforcement (dK/dt > 0), and discrete causal lag beating frozen drift for all t ≥ 1",
    paper := "Zero-NN Brain <-> Living-Mind Phase-Space Coupling, Phase-Tracked CLR Survival & Closed-Loop Efference-Copy Laws (Edge 24)" }

def node_bidirectional_closed_loop_reafferent_cut_stability_and_echo_elimination : NodeMeta :=
  { decl := ``bidirectional_closed_loop_reafferent_cut_stability_and_echo_elimination,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 24C (BIDIRECTIONAL CLOSED-LOOP LINEAR EFFERENCE-COPY STABILITY): uncut Brain <-> Living-Mind feedback suffers self-echo runaway whenever 1 < ‖a + b g‖ and u₀ ≠ 0, while exact linear efference-copy cancellation eliminates self-echo identically and imperfect cancellation preserves contraction whenever ‖b‖‖g - g_hat‖ < 1 - ‖a‖",
    paper := "Zero-NN Brain <-> Living-Mind Phase-Space Coupling, Phase-Tracked CLR Survival & Closed-Loop Efference-Copy Laws (Edge 24)" }

def node_active_perturbational_interferometry_fisher_gain_over_passive_eeg : NodeMeta :=
  { decl := ``active_perturbational_interferometry_fisher_gain_over_passive_eeg,
    rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "EDGE 24D (ACTIVE PERTURBATIONAL INTERFEROMETRY FISHER GAIN): constructively aligned bilinear probes strictly increase linear-Gaussian Fisher information over passive EEG, balanced (±u) differential probes cancel static additive drift c and passive gain h₀ to break the h₀ = 0 blind spot, and informative probes grow Fisher information strictly monotonically",
    paper := "Zero-NN Brain <-> Living-Mind Phase-Space Coupling, Phase-Tracked CLR Survival & Closed-Loop Efference-Copy Laws (Edge 24)" }

end RegisteredNodes

end Foundation.Rung0.ZeroNNPhaseSpaceBrainManifoldCouplingLaws

/-! ## Complete Axiom Verification Checks (ALL 4 Theorems Audited) -/

#print axioms Foundation.Rung0.ZeroNNPhaseSpaceBrainManifoldCouplingLaws.coupled_phase_space_observer_contraction_and_dynamic_snr_gain
#print axioms Foundation.Rung0.ZeroNNPhaseSpaceBrainManifoldCouplingLaws.phase_tracked_clr_coupling_survival_over_frozen_bridge
#print axioms Foundation.Rung0.ZeroNNPhaseSpaceBrainManifoldCouplingLaws.bidirectional_closed_loop_reafferent_cut_stability_and_echo_elimination
#print axioms Foundation.Rung0.ZeroNNPhaseSpaceBrainManifoldCouplingLaws.active_perturbational_interferometry_fisher_gain_over_passive_eeg
