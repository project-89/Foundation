/-
Rung 0 (substrate; roadmap step 2, continuous operation) — A PACEMAKER IS A LIMIT CYCLE OF THE SPINE'S STUART–LANDAU
FLOW: A UNIT WITH NO INPUT RINGS ON THE CIRCLE OF RADIUS √ρ₊ AT FREQUENCY ω − cρ₊; THE CUBIC CYCLE ATTRACTS EVERY
NONZERO START AT RATE 2μ; THE QUINTIC RESTS UNTIL IT IS STRUCK PAST ITS BARRIER ρ₋ AND THEN RINGS AT ρ₊ WITH NO DRIVE;
LOCKED TO A DRIVE (ADLER, |Δ| ≤ κ) ITS PERIOD IS THE DRIVE'S, UNLOCKED IT SLIPS ONE TURN EVERY 2π/√(Δ² − κ²); AND A BELL
OF DETUNING δ, SAMPLED AT THE PACEMAKER'S ONSETS, TURNS BY EXACTLY δT PER ONSET.

WHY. Roadmap step 2 is continuous operation: a pacemaker rhythm instead of the episode clock, and the self-loop as a
real limit cycle. The library's Lean atlas (docs/LEAN_ATLAS_2026-11-07.md, G12) found the rhythm pieces present
(SpineStuartLandau's quintic Landau law and canonical flow with rotation; NonreciprocalFlow; AdlerRelaxation's settling
under a constant drive; PhaseClock; BoundedNonsettling's NEUTRAL rotation orbit) but nothing on limit-cycle existence or
orbital stability, the hysteresis of the quintic law, entrainment (a locking range), or how a pacemaker turns the phase
bells. This file supplies those, rooted in SpineStuartLandau where it can be.

THE MODEL. One Stuart–Landau unit with no input (`K i j = 0` for every `j`; for one site, `K = zeroC`), as
SpineStuartLandau's `slCanonFlow` writes it: `ẇ = (μ + g a² − s a⁴) w + i (ω − c a²) w`, `a = |w|`. In `ρ = a²` the
amplitude follows the radial law `ρ̇ = radialRate μ g s ρ = 2ρ (μ + gρ − sρ²)` (twice `ρ` times `landauGain`), whatever
`ω` and `c` (`radial_law_of_flow`). The CUBIC (supercritical) case is `g = −1`, `s = 0` (`ρ̇ = 2ρ(μ − ρ)`, the logistic
law); the organism's QUINTIC is `s > 0`, whose gain has the roots `ρ± = (g ± √(g² + 4μs))/(2s)` (`rhoPlus`, `rhoMinus`;
these are LatchWindow's `rootPlus`, `rootMinus`: `rhoPlus_eq_rootPlus`, `rhoMinus_eq_rootMinus`, by `rfl`; and
`landauGain_factor` is LatchWindow's identity, restated over this file's roots). The cycle is the spine oscillator `cycleOsc ω c ρ φ₀ t` of
amplitude `√ρ` and phase `(ω − cρ) t + φ₀`. The unit's phase relative to a drive of frequency `Ω` and coupling `κ > 0`
follows Adler's law `ψ̇ = Δ − κ sin ψ` (`adlerField`; `Δ = ω_eff − Ω`, `ω_eff = ω − cρ₊` on the cycle). A pacemaker of
period `T` makes onsets at `t_k = t₀ + kT` (`onsetTime`). A solution on `[0, ∞)` is a curve with a derivative within
`[0, ∞)` at every `t ≥ 0` (one-sided at `0`).

WHAT IS PROVEN (kernel-checked; Mathlib + SpineStuartLandau; no new axiom, no sorry):
Part A — the cycle exists, and it is an orbit of the spine's flow.
* `cycle_orbit` (THE CYCLE): for the quintic (`s > 0`, `g² + 4μs ≥ 0`, and `μ > 0` or `g > 0`) the curve
  `w(t) = √ρ₊ e^{i((ω − cρ₊) t + φ₀)}` (`cart_cycleOsc`) satisfies the one-site canonical flow: `slCanonFlow zeroC …`
  evaluated on the orbit IS its derivative at every `t` (`HasDerivAt`, `ℝ → ℂ`). `cycle_orbit_of_root`: the same for
  every root `ρ ≥ 0` of the gain, at any site with no input in a network of any size; `cubic_cycle_orbit`: the cubic
  cycle `ρ* = μ` (`cubic_root`). `rhoPlus_root`, `rhoPlus_pos` (`ρ₊ > 0` when `s > 0` and `μ > 0`, or `g > 0` with
  `g² + 4μs ≥ 0`), `rhoMinus_root`, `landauGain_factor`, `slCanonFlow_isolated`.
* `cycle_periodic` (THE PERIOD), `cycle_period_min`, `cycle_returns_iff`: for `ω ≠ cρ` the cycle is periodic with period
  `2π/|ω − cρ|`, and for `ρ > 0` no shorter time returns it to its point: the nonisochronicity `c` shifts the frequency
  with the amplitude.
Part B — orbital stability (the radial law), with rates.
* `radial_law_of_flow` (ROOTING THE RADIAL LAW): along `slCanonFlow` a site with no input has `d/dt a² = radialRate a²`.
* `radial_deriv_at_plus`: the slope of the radial law at `ρ₊` is `−2ρ₊ √(g² + 4μs)`; `cycle_linearly_stable`: it is
  negative when `g² + 4μs > 0`. `cubic_deriv_at_cycle`: `−2μ` at the cubic cycle; `cubic_rest_unstable`: `2μ > 0` at
  rest (`μ > 0`). `radialRate_hasDerivAt`, `radial_slope_at_root`, `radial_deriv_at_minus`, `radial_deriv_at_zero`.
* `logistic_solution`: for `μ, ρ₀ > 0` the logistic `ρ(t) = μρ₀e^{2μt}/(μ + ρ₀(e^{2μt} − 1))` starts at `ρ₀`, solves
  `ρ̇ = 2ρ(μ − ρ)` at every `t ≥ 0`, stays positive, obeys `|ρ(t) − μ| ≤ (μ|ρ₀ − μ|/min(μ, ρ₀)) e^{−2μt}` and tends to
  `μ`. `logistic_hasDerivAt` (wherever the denominator is nonzero), `logistic_gap` (exactly
  `μ(ρ₀ − μ)/(μ + ρ₀(e^{2μt} − 1))`: the approach keeps its side), `logistic_eq`, `logistic_approach`,
  `logistic_tendsto`.
* `logistic_unique` (Gronwall on `H = ρ(ρ₀ + (μ − ρ₀)e^{−2μt}) − μρ₀`, which obeys `Ḣ = −2ρH`): every solution on
  `[0, ∞)` of the cubic radial law from `ρ₀ ≥ 0` IS the logistic.
* `cubic_attracts` (THE CUBIC CYCLE ATTRACTS EVERY NONZERO START, in the spine flow): a cubic site with no input
  following `slCanonFlow` on `[0, ∞)` from `a(0) > 0` has `a(t)² = logistic` (`cubic_normSq_eq_logistic`),
  `|a(t)² − μ| ≤ C e^{−2μt}` and `a(t) → √μ`; `cubic_attracts_one_site`: a curve `w : ℝ → ℂ` with `w(0) ≠ 0` has
  `|w(t)| → √μ`.
Part C — the quintic's hysteresis: a rhythm that keeps itself going.
* `quintic_bistable`: for `s, g > 0` and `−g²/(4s) < μ < 0` the radial law vanishes exactly at `0 < ρ₋ < ρ₊`; rest
  (slope `2μ < 0`) and the cycle (slope `−2ρ₊√(g² + 4μs) < 0`) are stable, the barrier (slope `+2ρ₋√(g² + 4μs) > 0`)
  unstable. `quintic_window`, `radialRate_factor`, `radialRate_eq_zero_iff`, `radialRate_sign`, `quintic_phase_line`
  (`ρ̇ < 0` on `(0, ρ₋)`, `ρ̇ > 0` on `(ρ₋, ρ₊)`, `ρ̇ < 0` above `ρ₊`).
* `quintic_fold`: at `μ = −g²/(4s)` the roots meet, `ρ₋ = ρ₊ = g/(2s)`, and the gain is `−s(ρ − g/(2s))²`; below it the
  gain is negative for every `ρ`: only rest. `below_fold_rests`: there every solution from `ρ(0) ≥ 0` decays as
  `ρ(0) e^{−2γt}`, `γ = −(μ + g²/(4s)) > 0`.
* GLOBALLY (beyond the local scope asked for): `radial_attracts_plus`: for `s > 0`, `g² + 4μs > 0`, `ρ₊ > 0`, every
  solution of the radial law from `ρ(0) > max(0, ρ₋)` obeys `|ρ(t) − ρ₊| ≤ |ρ(0) − ρ₊| e^{−ct}`,
  `c = 2s m (m − ρ₋) > 0`, `m = min(ρ(0), ρ₊)` (from above, `c` is the linear rate `2ρ₊√(g² + 4μs)`);
  `radial_rests_below`: every solution from `0 ≤ ρ(0) < ρ₋` decays to rest at rate `2s(ρ₋ − ρ(0))(ρ₊ − ρ(0))`. In the
  spine flow: `quintic_cycle_attracts` (a site with no input started past the barrier reaches amplitude `√ρ₊`,
  exponentially) and `quintic_hysteresis` (THE HYSTERESIS: in the window, started above `ρ₋` the amplitude tends to
  `√ρ₊`, started below it tends to `0`). Tools: `abs_le_of_abs_deriv_le` (backward Gronwall), `radialRate_sub_root`,
  `radial_factor_bound`, `radial_rest_holds`, `radial_no_cross` (a solution never reaches an equilibrium it did not
  start at), `radial_stays_below`, `radial_stays_above`, `le_mul_exp_of_deriv_le` (exponential comparison),
  `tendsto_of_exp_bound`, `solution_continuousOn`.
Part D — entrainment: the locking range (Adler).
* `adler_locks_iff` (THE LOCKING RANGE): for `κ > 0` Adler's law has a rest point iff `|Δ| ≤ κ`.
* `adler_stable_root`: for `|Δ| < κ`, `ψ* = arcsin(Δ/κ)` is a rest point with slope `−κ cos ψ* = −√(κ² − Δ²) < 0`
  (stable) and `π − ψ*` one with slope `+√(κ² − Δ²) > 0` (unstable). `adler_roots`: with their `2π` translates these are
  all the rest points. `adler_lock_holds`: a solution started at a rest point stays there (Gronwall).
  `adler_arcsin_root`, `kappa_cos_arcsin`, `adlerField_hasDerivAt`, `adlerField_bounds`.
* `adler_slips`: for `0 ≤ κ < |Δ|`, `ψ̇` keeps the sign of `Δ` with `|ψ̇| ≥ |Δ| − κ > 0`, and a solution on `[0, ∞)`
  moves by between `(|Δ| − κ) t` and `(|Δ| + κ) t` in time `t`: no lock.
* `adler_beat` (THE BEAT): for `0 ≤ κ < |Δ|` every solution slips by exactly one turn, in the direction of `Δ`, every
  `2π/√(Δ² − κ²)`: the beat frequency is `√(Δ² − κ²)`. Through `beat_integral`
  (`∫_{−π}^{π} dψ/(Δ − κ sin ψ) = 2π/√(Δ² − κ²)` for `0 ≤ κ < Δ`, from the half-angle primitive `beatPrimitive`:
  `beat_algebra`, `beatPrimitive_hasDerivAt`, `beatPrimitive_tendsto_left`, `beatPrimitive_tendsto_right`) and the slip
  clock `∫₀^{ψ(t)} dψ/(Δ − κ sin ψ) = ∫₀^{ψ(0)} dψ/(Δ − κ sin ψ) + t` (`adler_beat_pos`).
Part E — the pacemaker turns the phase bells (the per-onset tick as physics).
* `turn_per_onset`: a unit on its cycle, frequency `δ = ω − cρ` in the reference frame, sampled at the onsets, advances
  by exactly `δT` from onset `k` to onset `k + 1`, its coordinate multiplied by exactly `e^{iδT}`. `bell_at_onsets`:
  with `δ = θ/T`, at the `k`-th onset it has turned by exactly `kθ`; `ladder_from_period`: `δ_b = θ_b/T` reproduces the
  designed turns `θ_b = 3π/(4·3^b)` (DESIGN 11.198 (b)).
* `bell_is_flow` (ROOTING PhaseClock's bell): the struck bell `z(t) = z₀ e^{(−r + iδ)(t − t₀)}` (`bellCurve`) IS an
  orbit of the one-site `slCanonFlow` with linear gain `(μ, g, s) = (−r, 0, 0)` and `c = 0`; `bell_onsets`: at the
  onsets it is `(e^{−rT})^k e^{ikδT} z₀`, PhaseBellSeparation's `phaseRow Λ θ k z₀` with `Λ = e^{−rkT}`, `θ = δT`.
* `turn_drift`: a period `T'` in place of `T` (frequency error `ε = 2π/T' − 2π/T`) changes each turn by exactly
  `δT' − δT = −δεTT'/(2π) = −δεT²/(2π) + δε²T²T'/(4π²)`, and `δT' = (T'/T)(δT)`: every band's turn by the same factor.
* `locked_onsets`: a pacemaker whose phase relative to a drive of frequency `Ω > 0` follows Adler's law from the lock
  advances by exactly `2π` every `2π/Ω`, whatever its own detuning in the range: its onset period is the drive's.
  `unlocked_mean_frequency`: outside the range its phase advances by `(Ω ± √(Δ² − κ²)) T_b` over every beat period
  `T_b = 2π/√(Δ² − κ²)`: its frequency error is `ε = ±√(Δ² − κ²)`, which `turn_drift` turns into the bells' turns.

PLAIN READING. A cubic unit with `μ > 0` rings on its own at amplitude `√μ`, and any perturbation of rest brings it
there at rate `2μ`. In the quintic window `−g²/(4s) < μ < 0` a unit rests until it is struck past `ρ₋`, then rings on
its own at `ρ₊` with no drive: a pacemaker that keeps its rhythm once started, the self-loop as a real limit cycle; the
organism's adaptation fold (DESIGN 11.40-11.45, kappa* past a fold) is this geometry, and below the fold only rest is
left. A pacemaker locks to a rhythm within detuning `κ`, and its period is then the drive's, which replaces the episode
clock without retuning the windows (CueTimeWindow's recency is time-scale free); outside the range it slips one turn
every `2π/√(Δ² − κ²)`. Once the inputs are paced by a pacemaker, the per-onset tick of the phase bells is not a
scaffold: it is each bell's own detuning times the period, and a period error rescales every band's turn by the same
factor `T'/T`, keeping the ladder's ratios.

ROOTING (Part A's rooting in `slCanonFlow`, achieved). `cycle_orbit`, `cycle_orbit_of_root` and `cubic_cycle_orbit` are
stated in SpineStuartLandau's own definitions: spine `Oscillator`s (`cycleOsc`), `cart`, and `slCanonFlow` with
`K = zeroC` (one site) or a zero input row (a site of any network). `radial_law_of_flow` derives the radial law from
`slCanonFlow`, so Parts B and C are statements about the spine flow's amplitude, and `cubic_attracts`,
`cubic_attracts_one_site`, `quintic_cycle_attracts` and `quintic_hysteresis` state them for solutions of `slCanonFlow`.
`bell_is_flow` roots PhaseClock's bell as a linear one-site orbit. NOT rooted: Adler's law (Part D, `locked_onsets`,
`unlocked_mean_frequency`) is the phase-reduced model of a weakly forced unit, not derived from the flow.

SCOPE (what is NOT shown). One unit with no input (`K = 0` at that site) except where stated: nothing about coupled
units, the bell bank's back-action on the pacemaker, inhibition, or the `amp_max` clip. Deterministic (no thermal noise:
TraceInformation's Hopf floor and MemoryKernel's phase diffusion are the noisy side). The radial statements are the
cycle's orbital (amplitude) stability; the phase along the cycle is neutral and its asymptotic phase is not addressed.
The theorems are about any solution on `[0, ∞)`; that solutions exist is not proven here. Adler's equation is the
phase-reduced model: deriving it, and `κ`, from the full flow under weak forcing is not shown. Onsets are the times
`t₀ + kT`; how the organism would detect them from the pacemaker's phase is not modelled. Whether the organism runs on
such a pacemaker is roadmap step 2's experiment.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SpineStuartLandau
import Foundation.Rung0_Substrate.LatchWindow

namespace Foundation.Rung0.PacemakerCycle

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.Spine Foundation.Rung0.SpineStuartLandau
open Complex Filter
open scoped Topology

/-! ## Part A — the cycle exists, and it is an orbit of the spine's flow -/

/-- The radial law of one unit with no input, in `ρ = a²`: `ρ̇ = 2ρ (μ + gρ − sρ²)`, twice `ρ` times the spine's Landau
gain (`radial_law_of_flow` derives it from `slCanonFlow`). -/
noncomputable def radialRate (μ g s ρ : ℝ) : ℝ := 2 * ρ * landauGain μ g s ρ

theorem radialRate_eq (μ g s ρ : ℝ) : radialRate μ g s ρ = 2 * ρ * (μ + g * ρ - s * ρ ^ 2) := rfl

/-- The engaged root of the Landau gain (quintic, `s > 0`): `ρ₊ = (g + √(g² + 4μs))/(2s)`. -/
noncomputable def rhoPlus (μ g s : ℝ) : ℝ := (g + Real.sqrt (g ^ 2 + 4 * μ * s)) / (2 * s)

/-- The barrier root: `ρ₋ = (g − √(g² + 4μs))/(2s)`. -/
noncomputable def rhoMinus (μ g s : ℝ) : ℝ := (g - Real.sqrt (g ^ 2 + 4 * μ * s)) / (2 * s)

theorem rhoPlus_add_rhoMinus {μ g s : ℝ} (hs : s ≠ 0) : rhoPlus μ g s + rhoMinus μ g s = g / s := by
  unfold rhoPlus rhoMinus
  field_simp
  ring

theorem rhoPlus_sub_rhoMinus {μ g s : ℝ} (hs : s ≠ 0) :
    rhoPlus μ g s - rhoMinus μ g s = Real.sqrt (g ^ 2 + 4 * μ * s) / s := by
  unfold rhoPlus rhoMinus
  field_simp
  ring

theorem rhoPlus_mul_rhoMinus {μ g s : ℝ} (hs : s ≠ 0) (hD : 0 ≤ g ^ 2 + 4 * μ * s) :
    rhoPlus μ g s * rhoMinus μ g s = -μ / s := by
  have hr : Real.sqrt (g ^ 2 + 4 * μ * s) ^ 2 = g ^ 2 + 4 * μ * s := Real.sq_sqrt hD
  have hprod : (g + Real.sqrt (g ^ 2 + 4 * μ * s)) * (g - Real.sqrt (g ^ 2 + 4 * μ * s)) = -4 * μ * s := by
    linear_combination (-1 : ℝ) * hr
  unfold rhoPlus rhoMinus
  rw [div_mul_div_comm, hprod]
  field_simp
  ring

/-- `2s ρ₊ = g + √(g² + 4μs)` and `2s ρ₋ = g − √(g² + 4μs)`. -/
theorem two_s_rhoPlus {μ g s : ℝ} (hs : s ≠ 0) : 2 * s * rhoPlus μ g s = g + Real.sqrt (g ^ 2 + 4 * μ * s) := by
  unfold rhoPlus
  field_simp

theorem two_s_rhoMinus {μ g s : ℝ} (hs : s ≠ 0) : 2 * s * rhoMinus μ g s = g - Real.sqrt (g ^ 2 + 4 * μ * s) := by
  unfold rhoMinus
  field_simp

/-- The Landau gain factors through its two roots: `μ + gρ − sρ² = −s (ρ − ρ₋)(ρ − ρ₊)` (`s ≠ 0`,
`g² + 4μs ≥ 0`). The same identity as `LatchWindow.landauGain_factor`, restated here over this file's roots. -/
theorem landauGain_factor {μ g s : ℝ} (hs : s ≠ 0) (hD : 0 ≤ g ^ 2 + 4 * μ * s) (ρ : ℝ) :
    landauGain μ g s ρ = -s * (ρ - rhoMinus μ g s) * (ρ - rhoPlus μ g s) := by
  have e : -s * (ρ - rhoMinus μ g s) * (ρ - rhoPlus μ g s)
      = -s * ρ ^ 2 + s * (rhoPlus μ g s + rhoMinus μ g s) * ρ - s * (rhoPlus μ g s * rhoMinus μ g s) := by
    ring
  rw [e, rhoPlus_add_rhoMinus hs, rhoPlus_mul_rhoMinus hs hD]
  unfold landauGain
  field_simp
  ring

/-- **`ρ₊` IS A ROOT.** `μ + g ρ₊ − s ρ₊² = 0` (`s ≠ 0`, `g² + 4μs ≥ 0`). -/
theorem rhoPlus_root {μ g s : ℝ} (hs : s ≠ 0) (hD : 0 ≤ g ^ 2 + 4 * μ * s) : landauGain μ g s (rhoPlus μ g s) = 0 := by
  rw [landauGain_factor hs hD]
  ring

/-- `ρ₋` is a root. -/
theorem rhoMinus_root {μ g s : ℝ} (hs : s ≠ 0) (hD : 0 ≤ g ^ 2 + 4 * μ * s) :
    landauGain μ g s (rhoMinus μ g s) = 0 := by
  rw [landauGain_factor hs hD]
  ring

/-- **`ρ₊ > 0`** when `s > 0` and either `μ > 0`, or `g > 0` with `g² + 4μs ≥ 0`. -/
theorem rhoPlus_pos {μ g s : ℝ} (hs : 0 < s) (h : 0 < μ ∨ (0 < g ∧ 0 ≤ g ^ 2 + 4 * μ * s)) : 0 < rhoPlus μ g s := by
  unfold rhoPlus
  apply div_pos _ (by linarith)
  rcases h with hμ | ⟨hg, _⟩
  · have hlt : |g| < Real.sqrt (g ^ 2 + 4 * μ * s) := by
      rw [← Real.sqrt_sq_eq_abs]
      exact Real.sqrt_lt_sqrt (sq_nonneg g) (by nlinarith)
    linarith [neg_abs_le g]
  · linarith [Real.sqrt_nonneg (g ^ 2 + 4 * μ * s)]

/-- The cycle as a spine oscillator: amplitude `√ρ`, phase `(ω − cρ) t + φ₀`. -/
noncomputable def cycleOsc (ω c ρ φ₀ t : ℝ) : Oscillator :=
  ⟨(((ω - c * ρ) * t + φ₀ : ℝ) : Real.Angle), ⟨Real.sqrt ρ, Real.sqrt_nonneg ρ⟩⟩

theorem cycleOsc_amp (ω c ρ φ₀ t : ℝ) : ((cycleOsc ω c ρ φ₀ t).amp : ℝ) = Real.sqrt ρ := rfl

/-- The cycle in the Cartesian chart: `w(t) = √ρ · e^{i((ω − cρ) t + φ₀)}`. -/
theorem cart_cycleOsc (ω c ρ φ₀ t : ℝ) :
    cart (cycleOsc ω c ρ φ₀ t) = (Real.sqrt ρ : ℂ) * exp ((((ω - c * ρ) * t + φ₀ : ℝ) : ℂ) * I) := by
  apply Complex.ext
  · rw [cart_re, cycleOsc_amp, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, Complex.exp_ofReal_mul_I_re,
      zero_mul, sub_zero]
    show Real.sqrt ρ * Real.Angle.cos (((ω - c * ρ) * t + φ₀ : ℝ) : Real.Angle) = _
    rw [Real.Angle.cos_coe]
  · rw [cart_im, cycleOsc_amp, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.exp_ofReal_mul_I_im,
      zero_mul, add_zero]
    show Real.sqrt ρ * Real.Angle.sin (((ω - c * ρ) * t + φ₀ : ℝ) : Real.Angle) = _
    rw [Real.Angle.sin_coe]

/-- At a site that receives no input (`K i j = 0` for every `j`), the canonical flow is the site's own law
`(μ + g a² − s a⁴) w + i (ω − c a²) w`. -/
theorem slCanonFlow_isolated {n : ℕ} (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (st : State n) (i : Fin n)
    (hK : ∀ j, K i j = 0) :
    slCanonFlow K ω c μ g s st i = landauGain (μ i) (g i) (s i) (((st i).amp : ℝ) ^ 2) • cart (st i)
      + (ω i - c i * ((st i).amp : ℝ) ^ 2) • (I * cart (st i)) := by
  unfold slCanonFlow
  simp [Kr, hK]

/-- **A CYCLE AT EVERY NONNEGATIVE ROOT.** At a site with no input, for every root `ρ ≥ 0` of the site's Landau gain,
the curve of amplitude `√ρ` turning at `ω − cρ` satisfies the spine's canonical flow `slCanonFlow` at every time. -/
theorem cycle_orbit_of_root {n : ℕ} (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (i : Fin n)
    (hK : ∀ j, K i j = 0) {ρ : ℝ} (hρ : 0 ≤ ρ) (hroot : landauGain (μ i) (g i) (s i) ρ = 0) (φ₀ : ℝ)
    (st : ℝ → State n) (hst : ∀ τ, st τ i = cycleOsc (ω i) (c i) ρ φ₀ τ) (t : ℝ) :
    HasDerivAt (fun τ => cart (st τ i)) (slCanonFlow K ω c μ g s (st t) i) t := by
  have hfun : (fun τ => cart (st τ i))
      = fun τ => (Real.sqrt ρ : ℂ) * exp ((((ω i - c i * ρ) * τ + φ₀ : ℝ) : ℂ) * I) := by
    funext τ
    rw [hst, cart_cycleOsc]
  rw [hfun, slCanonFlow_isolated K ω c μ g s (st t) i hK, hst t, cycleOsc_amp, Real.sq_sqrt hρ, hroot,
    cart_cycleOsc]
  have h1 : HasDerivAt (fun τ : ℝ => ((((ω i - c i * ρ) * τ + φ₀ : ℝ)) : ℂ)) (((ω i - c i * ρ : ℝ)) : ℂ) t := by
    have h := ((hasDerivAt_id' t).const_mul (ω i - c i * ρ)).add_const φ₀
    rw [mul_one] at h
    exact h.ofReal_comp
  have h2 := ((h1.mul_const I).cexp).const_mul (Real.sqrt ρ : ℂ)
  convert h2 using 1
  rw [zero_smul, zero_add, Complex.real_smul]
  ring

/-- **THE CYCLE.** For the quintic (`s > 0`, `g² + 4μs ≥ 0`, and `μ > 0` or `g > 0`), the curve
`w(t) = √ρ₊ · e^{i((ω − cρ₊) t + φ₀)}` is an orbit of the spine's canonical Stuart–Landau flow: for one site with
`K = 0`, `slCanonFlow` evaluated on the orbit IS the orbit's derivative at every `t`. -/
theorem cycle_orbit {ω c μ g s : ℝ} (hs : 0 < s) (hD : 0 ≤ g ^ 2 + 4 * μ * s) (hcase : 0 < μ ∨ 0 < g)
    (φ₀ t : ℝ) :
    HasDerivAt (fun τ => cart (cycleOsc ω c (rhoPlus μ g s) φ₀ τ))
      (slCanonFlow zeroC (fun _ => ω) (fun _ => c) (fun _ => μ) (fun _ => g) (fun _ => s)
        (fun _ : Fin 1 => cycleOsc ω c (rhoPlus μ g s) φ₀ t) 0) t := by
  have hpos : 0 < rhoPlus μ g s := by
    rcases hcase with h | h
    · exact rhoPlus_pos hs (Or.inl h)
    · exact rhoPlus_pos hs (Or.inr ⟨h, hD⟩)
  exact cycle_orbit_of_root zeroC (fun _ => ω) (fun _ => c) (fun _ => μ) (fun _ => g) (fun _ => s) 0
    (fun _ => rfl) hpos.le (rhoPlus_root hs.ne' hD) φ₀ (fun τ _ => cycleOsc ω c (rhoPlus μ g s) φ₀ τ)
    (fun _ => rfl) t

/-- **WHEN THE CYCLE RETURNS.** For `ρ > 0` the cycle is back at its point exactly after the times `τ` with
`(ω − cρ) τ ∈ 2πℤ`. -/
theorem cycle_returns_iff {ω c ρ : ℝ} (hρ : 0 < ρ) (φ₀ t τ : ℝ) :
    cart (cycleOsc ω c ρ φ₀ (t + τ)) = cart (cycleOsc ω c ρ φ₀ t) ↔
      ∃ k : ℤ, (ω - c * ρ) * τ = 2 * Real.pi * k := by
  rw [cart_cycleOsc, cart_cycleOsc]
  have hA : (Real.sqrt ρ : ℂ) ≠ 0 := by exact_mod_cast (Real.sqrt_pos.mpr hρ).ne'
  rw [mul_right_inj' hA, Complex.exp_eq_exp_iff_exists_int]
  constructor
  · rintro ⟨k, hk⟩
    refine ⟨k, ?_⟩
    have h := congrArg Complex.im hk
    simp at h
    linarith
  · rintro ⟨k, hk⟩
    refine ⟨k, ?_⟩
    apply Complex.ext
    · simp
    · simp
      linarith

/-- **THE PERIOD.** For `ω ≠ cρ` the cycle (as a spine oscillator) is periodic with period `2π/|ω − cρ|`: the
nonisochronicity `c` shifts the frequency with the amplitude. -/
theorem cycle_periodic {ω c ρ : ℝ} (hΩ : ω - c * ρ ≠ 0) (φ₀ : ℝ) :
    Function.Periodic (cycleOsc ω c ρ φ₀) (2 * Real.pi / |ω - c * ρ|) := by
  intro t
  unfold cycleOsc
  congr 1
  rw [Real.Angle.angle_eq_iff_two_pi_dvd_sub]
  rcases lt_or_gt_of_ne hΩ with h | h
  · refine ⟨-1, ?_⟩
    rw [abs_of_neg h]
    field_simp
    push_cast
    ring
  · refine ⟨1, ?_⟩
    rw [abs_of_pos h]
    field_simp
    push_cast
    ring

/-- **NO SHORTER PERIOD.** For `ρ > 0` no time `0 < τ < 2π/|ω − cρ|` brings the cycle back to its point. -/
theorem cycle_period_min {ω c ρ : ℝ} (hρ : 0 < ρ) (φ₀ t : ℝ) {τ : ℝ} (hτ0 : 0 < τ)
    (hτ : τ < 2 * Real.pi / |ω - c * ρ|) :
    cart (cycleOsc ω c ρ φ₀ (t + τ)) ≠ cart (cycleOsc ω c ρ φ₀ t) := by
  rw [Ne, cycle_returns_iff hρ]
  rintro ⟨k, hk⟩
  have hΩ : ω - c * ρ ≠ 0 := by
    intro h
    rw [h, abs_zero, div_zero] at hτ
    linarith
  have habs : 0 < |ω - c * ρ| := abs_pos.mpr hΩ
  have h1 : |ω - c * ρ| * τ < 2 * Real.pi := by
    rw [lt_div_iff₀ habs] at hτ
    linarith
  have h2 : 0 < |ω - c * ρ| * τ := mul_pos habs hτ0
  have h3 : |ω - c * ρ| * τ = 2 * Real.pi * |(k : ℝ)| := by
    rw [← abs_of_pos hτ0, ← abs_mul, hk, abs_mul, abs_of_pos Real.two_pi_pos]
  have hk1 : |(k : ℝ)| < 1 := by nlinarith [Real.pi_pos]
  have hk0 : 0 < |(k : ℝ)| := by nlinarith [Real.pi_pos]
  have hk1' : |k| < 1 := by exact_mod_cast hk1
  have hk0' : 0 < |k| := by exact_mod_cast hk0
  omega

/-- The cubic (supercritical) gain `μ − ρ` vanishes at `ρ* = μ`. -/
theorem cubic_root (μ : ℝ) : landauGain μ (-1) 0 μ = 0 := by
  unfold landauGain
  ring

/-- **THE CUBIC CYCLE.** For `g = −1`, `s = 0` and `μ ≥ 0` the curve of amplitude `√μ` turning at `ω − cμ` is an orbit
of the one-site canonical flow with `K = 0`. -/
theorem cubic_cycle_orbit {μ : ℝ} (hμ : 0 ≤ μ) (ω c φ₀ t : ℝ) :
    HasDerivAt (fun τ => cart (cycleOsc ω c μ φ₀ τ))
      (slCanonFlow zeroC (fun _ => ω) (fun _ => c) (fun _ => μ) (fun _ => -1) (fun _ => 0)
        (fun _ : Fin 1 => cycleOsc ω c μ φ₀ t) 0) t :=
  cycle_orbit_of_root zeroC (fun _ => ω) (fun _ => c) (fun _ => μ) (fun _ => -1) (fun _ => 0) 0
    (fun _ => rfl) hμ (cubic_root μ) φ₀ (fun τ _ => cycleOsc ω c μ φ₀ τ) (fun _ => rfl) t

/-! ## Part B — orbital stability (the radial law), with rates -/

/-- `⟪z, i z⟫_ℝ = 0`: the rotation part of the flow does not change `|w|`. -/
theorem inner_I_mul_self (z : ℂ) : inner ℝ z (I * z) = 0 := by
  rw [Complex.inner]
  simp only [Complex.mul_re, Complex.mul_im, Complex.I_re, Complex.I_im, Complex.conj_re, Complex.conj_im]
  ring

/-- **ROOTING THE RADIAL LAW.** Along the spine's canonical flow, a site with no input has
`d/dt a² = radialRate μ g s a²` (any `ω`, `c`; within any set of times). -/
theorem radial_law_of_flow {n : ℕ} (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (i : Fin n)
    (hK : ∀ j, K i j = 0) (st : ℝ → State n) {S : Set ℝ} {t : ℝ}
    (hw : HasDerivWithinAt (fun τ => cart (st τ i)) (slCanonFlow K ω c μ g s (st t) i) S t) :
    HasDerivWithinAt (fun τ => ((st τ i).amp : ℝ) ^ 2)
      (radialRate (μ i) (g i) (s i) (((st t i).amp : ℝ) ^ 2)) S t := by
  have h := hw.norm_sq
  simp only [norm_cart] at h
  convert h using 1
  rw [slCanonFlow_isolated K ω c μ g s (st t) i hK, inner_add_right, real_inner_smul_right,
    real_inner_smul_right, real_inner_self_eq_norm_sq, norm_cart, inner_I_mul_self, radialRate]
  ring

/-- The slope of the radial law: `d/dρ [2ρ(μ + gρ − sρ²)] = 2μ + 4gρ − 6sρ²`. -/
theorem radialRate_hasDerivAt (μ g s ρ : ℝ) :
    HasDerivAt (radialRate μ g s) (2 * μ + 4 * g * ρ - 6 * s * ρ ^ 2) ρ := by
  have e : radialRate μ g s = fun x => 2 * μ * x + 2 * g * x ^ 2 - 2 * s * x ^ 3 := by
    funext x
    rw [radialRate_eq]
    ring
  rw [e]
  have h := (((hasDerivAt_id' ρ).const_mul (2 * μ)).add ((hasDerivAt_pow 2 ρ).const_mul (2 * g))).sub
    ((hasDerivAt_pow 3 ρ).const_mul (2 * s))
  convert h using 1
  push_cast
  ring

/-- At a root `ρ` of the gain the slope is `2ρ (g − 2sρ)`. -/
theorem radial_slope_at_root {μ g s ρ : ℝ} (h : landauGain μ g s ρ = 0) :
    2 * μ + 4 * g * ρ - 6 * s * ρ ^ 2 = 2 * ρ * (g - 2 * s * ρ) := by
  unfold landauGain at h
  linear_combination 2 * h

/-- **THE CYCLE'S RADIAL RATE.** For the quintic (`s > 0`, `g² + 4μs ≥ 0`) the slope of the radial law at `ρ₊` is
`−2ρ₊ √(g² + 4μs)`. -/
theorem radial_deriv_at_plus {μ g s : ℝ} (hs : 0 < s) (hD : 0 ≤ g ^ 2 + 4 * μ * s) :
    HasDerivAt (radialRate μ g s) (-2 * rhoPlus μ g s * Real.sqrt (g ^ 2 + 4 * μ * s)) (rhoPlus μ g s) := by
  have h := radialRate_hasDerivAt μ g s (rhoPlus μ g s)
  rw [radial_slope_at_root (rhoPlus_root hs.ne' hD)] at h
  convert h using 1
  linear_combination (2 * rhoPlus μ g s) * two_s_rhoPlus (μ := μ) (g := g) hs.ne'

/-- The slope at the barrier `ρ₋` is `+2ρ₋ √(g² + 4μs)`. -/
theorem radial_deriv_at_minus {μ g s : ℝ} (hs : 0 < s) (hD : 0 ≤ g ^ 2 + 4 * μ * s) :
    HasDerivAt (radialRate μ g s) (2 * rhoMinus μ g s * Real.sqrt (g ^ 2 + 4 * μ * s)) (rhoMinus μ g s) := by
  have h := radialRate_hasDerivAt μ g s (rhoMinus μ g s)
  rw [radial_slope_at_root (rhoMinus_root hs.ne' hD)] at h
  convert h using 1
  linear_combination (2 * rhoMinus μ g s) * two_s_rhoMinus (μ := μ) (g := g) hs.ne'

/-- The slope at rest `ρ = 0` is `2μ`. -/
theorem radial_deriv_at_zero (μ g s : ℝ) : HasDerivAt (radialRate μ g s) (2 * μ) 0 := by
  have h := radialRate_hasDerivAt μ g s 0
  convert h using 1
  ring

/-- **THE CYCLE IS LINEARLY ORBITALLY STABLE.** For `s > 0`, `g² + 4μs > 0` and `μ > 0` or `g > 0`, the slope
`−2ρ₊ √(g² + 4μs)` at the cycle is negative: radial perturbations decay at the rate `2ρ₊ √(g² + 4μs)`. -/
theorem cycle_linearly_stable {μ g s : ℝ} (hs : 0 < s) (hD : 0 < g ^ 2 + 4 * μ * s) (hcase : 0 < μ ∨ 0 < g) :
    -2 * rhoPlus μ g s * Real.sqrt (g ^ 2 + 4 * μ * s) < 0 := by
  have hpos : 0 < rhoPlus μ g s := by
    rcases hcase with h | h
    · exact rhoPlus_pos hs (Or.inl h)
    · exact rhoPlus_pos hs (Or.inr ⟨h, hD.le⟩)
  have := Real.sqrt_pos.mpr hD
  nlinarith

/-- **THE CUBIC CYCLE'S RATE.** For `g = −1`, `s = 0` the slope at `ρ = μ` is `−2μ`. -/
theorem cubic_deriv_at_cycle (μ : ℝ) : HasDerivAt (radialRate μ (-1) 0) (-2 * μ) μ := by
  have h := radialRate_hasDerivAt μ (-1) 0 μ
  convert h using 1
  ring

/-- **THE CUBIC REST IS UNSTABLE.** For `μ > 0` the slope at `ρ = 0` is `2μ > 0`. -/
theorem cubic_rest_unstable {μ : ℝ} (hμ : 0 < μ) : HasDerivAt (radialRate μ (-1) 0) (2 * μ) 0 ∧ 0 < 2 * μ :=
  ⟨radial_deriv_at_zero μ (-1) 0, by linarith⟩

/-- The logistic curve: `ρ(t) = μ ρ₀ e^{2μt} / (μ + ρ₀ (e^{2μt} − 1))`. -/
noncomputable def logistic (μ ρ₀ t : ℝ) : ℝ :=
  μ * ρ₀ * Real.exp (2 * μ * t) / (μ + ρ₀ * (Real.exp (2 * μ * t) - 1))

theorem logistic_zero {μ : ℝ} (hμ : μ ≠ 0) (ρ₀ : ℝ) : logistic μ ρ₀ 0 = ρ₀ := by
  unfold logistic
  simp only [mul_zero, Real.exp_zero, sub_self, add_zero, mul_one]
  field_simp

/-- The logistic solves the cubic radial law `ρ̇ = 2ρ(μ − ρ)` wherever its denominator is nonzero. -/
theorem logistic_hasDerivAt (μ ρ₀ t : ℝ) (hden : μ + ρ₀ * (Real.exp (2 * μ * t) - 1) ≠ 0) :
    HasDerivAt (logistic μ ρ₀) (radialRate μ (-1) 0 (logistic μ ρ₀ t)) t := by
  have hE : HasDerivAt (fun τ => Real.exp (2 * μ * τ)) (Real.exp (2 * μ * t) * (2 * μ)) t := by
    have h := ((hasDerivAt_id' t).const_mul (2 * μ)).exp
    rw [mul_one] at h
    exact h
  have hN := hE.const_mul (μ * ρ₀)
  have hD := ((hE.sub_const 1).const_mul ρ₀).const_add μ
  have h := hN.div hD hden
  unfold logistic
  convert h using 1
  rw [radialRate_eq]
  field_simp
  ring

/-- For `μ > 0`, `ρ₀ ≥ 0` the denominator is at least `μ` for `t ≥ 0`. -/
theorem logistic_den_pos {μ ρ₀ t : ℝ} (hμ : 0 < μ) (hρ₀ : 0 ≤ ρ₀) (ht : 0 ≤ t) :
    0 < μ + ρ₀ * (Real.exp (2 * μ * t) - 1) := by
  have : 1 ≤ Real.exp (2 * μ * t) := Real.one_le_exp (by positivity)
  nlinarith

theorem logistic_pos {μ ρ₀ t : ℝ} (hμ : 0 < μ) (hρ₀ : 0 < ρ₀) (ht : 0 ≤ t) : 0 < logistic μ ρ₀ t :=
  div_pos (by positivity) (logistic_den_pos hμ hρ₀.le ht)

/-- The other form: `ρ(t) = μ ρ₀ / (ρ₀ + (μ − ρ₀) e^{−2μt})` (for every `t`). -/
theorem logistic_eq (μ ρ₀ t : ℝ) :
    logistic μ ρ₀ t = μ * ρ₀ / (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * t))) := by
  unfold logistic
  have hE : Real.exp (2 * μ * t) ≠ 0 := (Real.exp_pos _).ne'
  have h1 : ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * t))
      = (μ + ρ₀ * (Real.exp (2 * μ * t) - 1)) / Real.exp (2 * μ * t) := by
    rw [Real.exp_neg]
    field_simp
    ring
  rw [h1, div_div_eq_mul_div]

/-- **THE EXACT GAP.** `ρ(t) − μ = μ (ρ₀ − μ)/(μ + ρ₀ (e^{2μt} − 1))`: the approach keeps the side it started on. -/
theorem logistic_gap {μ ρ₀ t : ℝ} (hden : μ + ρ₀ * (Real.exp (2 * μ * t) - 1) ≠ 0) :
    logistic μ ρ₀ t - μ = μ * (ρ₀ - μ) / (μ + ρ₀ * (Real.exp (2 * μ * t) - 1)) := by
  unfold logistic
  rw [eq_div_iff hden, sub_mul, div_mul_cancel₀ _ hden]
  ring

/-- **EXPONENTIAL APPROACH.** For `μ, ρ₀ > 0` and `t ≥ 0`: `|ρ(t) − μ| ≤ (μ |ρ₀ − μ| / min μ ρ₀) e^{−2μt}`. -/
theorem logistic_approach {μ ρ₀ t : ℝ} (hμ : 0 < μ) (hρ₀ : 0 < ρ₀) (ht : 0 ≤ t) :
    |logistic μ ρ₀ t - μ| ≤ μ * |ρ₀ - μ| / min μ ρ₀ * Real.exp (-(2 * μ * t)) := by
  have hden := logistic_den_pos hμ hρ₀.le ht
  rw [logistic_gap hden.ne', abs_div, abs_mul, abs_of_pos hμ, abs_of_pos hden]
  have hE1 : 1 ≤ Real.exp (2 * μ * t) := Real.one_le_exp (by positivity)
  have hm : 0 < min μ ρ₀ := lt_min hμ hρ₀
  have hlow : min μ ρ₀ * Real.exp (2 * μ * t) ≤ μ + ρ₀ * (Real.exp (2 * μ * t) - 1) := by
    rcases le_total μ ρ₀ with h | h
    · rw [min_eq_left h]
      nlinarith
    · rw [min_eq_right h]
      nlinarith
  calc μ * |ρ₀ - μ| / (μ + ρ₀ * (Real.exp (2 * μ * t) - 1))
      ≤ μ * |ρ₀ - μ| / (min μ ρ₀ * Real.exp (2 * μ * t)) :=
        div_le_div_of_nonneg_left (by positivity) (by positivity) hlow
    _ = μ * |ρ₀ - μ| / min μ ρ₀ * Real.exp (-(2 * μ * t)) := by
        rw [Real.exp_neg]
        field_simp

/-- **THE LOGISTIC TENDS TO THE CYCLE.** For `μ > 0` and `ρ₀ > 0`, `ρ(t) → μ`. -/
theorem logistic_tendsto {μ ρ₀ : ℝ} (hμ : 0 < μ) (hρ₀ : 0 < ρ₀) : Tendsto (logistic μ ρ₀) atTop (𝓝 μ) := by
  have he : Tendsto (fun t => Real.exp (-(2 * μ * t))) atTop (𝓝 0) :=
    Real.tendsto_exp_neg_atTop_nhds_zero.comp (tendsto_id.const_mul_atTop (by positivity))
  have hden : Tendsto (fun t => ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * t))) atTop (𝓝 (ρ₀ + (μ - ρ₀) * 0)) :=
    tendsto_const_nhds.add (tendsto_const_nhds.mul he)
  rw [mul_zero, add_zero] at hden
  have h := (tendsto_const_nhds (x := μ * ρ₀)).div hden hρ₀.ne'
  rw [mul_div_assoc, div_self hρ₀.ne', mul_one] at h
  exact h.congr (fun t => (logistic_eq μ ρ₀ t).symm)

/-- **THE LOGISTIC SOLUTION: THE CUBIC CYCLE ATTRACTS EVERY NONZERO START.** For `μ > 0` and `ρ₀ > 0` the logistic
`ρ(t) = μ ρ₀ e^{2μt} / (μ + ρ₀ (e^{2μt} − 1))` starts at `ρ₀`, solves `ρ̇ = 2ρ(μ − ρ)` at every `t ≥ 0`, stays
positive, approaches the cycle as `|ρ(t) − μ| ≤ (μ |ρ₀ − μ| / min μ ρ₀) e^{−2μt}`, and tends to `μ`
(`logistic_unique`: it is the only solution). -/
theorem logistic_solution {μ ρ₀ : ℝ} (hμ : 0 < μ) (hρ₀ : 0 < ρ₀) :
    logistic μ ρ₀ 0 = ρ₀ ∧
      (∀ t, 0 ≤ t → HasDerivAt (logistic μ ρ₀) (radialRate μ (-1) 0 (logistic μ ρ₀ t)) t ∧
        0 < logistic μ ρ₀ t ∧ |logistic μ ρ₀ t - μ| ≤ μ * |ρ₀ - μ| / min μ ρ₀ * Real.exp (-(2 * μ * t))) ∧
      Tendsto (logistic μ ρ₀) atTop (𝓝 μ) :=
  ⟨logistic_zero hμ.ne' ρ₀, fun t ht => ⟨logistic_hasDerivAt μ ρ₀ t (logistic_den_pos hμ hρ₀.le ht).ne',
    logistic_pos hμ hρ₀ ht, logistic_approach hμ hρ₀ ht⟩, logistic_tendsto hμ hρ₀⟩

/-- A solution on `[0, ∞)` (derivative within `[0, ∞)` at every `t ≥ 0`) is continuous on every `[0, T]`. -/
theorem solution_continuousOn {F ρ : ℝ → ℝ} (hρ : ∀ t, 0 ≤ t → HasDerivWithinAt ρ (F t) (Set.Ici 0) t) (T : ℝ) :
    ContinuousOn ρ (Set.Icc 0 T) := fun τ hτ =>
  ((hρ τ hτ.1).continuousWithinAt).mono Set.Icc_subset_Ici_self

/-- **EVERY SOLUTION OF THE CUBIC RADIAL LAW IS THE LOGISTIC.** For `μ > 0`, a solution on `[0, ∞)` of
`ρ̇ = 2ρ(μ − ρ)` with `ρ(0) = ρ₀ ≥ 0` equals `logistic μ ρ₀` at every `t ≥ 0`. (Gronwall on
`H = ρ (ρ₀ + (μ − ρ₀) e^{−2μt}) − μρ₀`, which obeys `Ḣ = −2ρH` and starts at `0`.) -/
theorem logistic_unique {μ ρ₀ : ℝ} (hμ : 0 < μ) (hρ₀ : 0 ≤ ρ₀) {ρ : ℝ → ℝ} (h0 : ρ 0 = ρ₀)
    (hρ : ∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ (-1) 0 (ρ t)) (Set.Ici 0) t) :
    ∀ t, 0 ≤ t → ρ t = logistic μ ρ₀ t := by
  intro T hT
  have hB' : ∀ τ, HasDerivAt (fun τ => ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * τ)))
      ((μ - ρ₀) * (Real.exp (-(2 * μ * τ)) * (-(2 * μ)))) τ := by
    intro τ
    have hlin : HasDerivAt (fun τ : ℝ => -(2 * μ * τ)) (-(2 * μ)) τ := by
      have h := (hasDerivAt_id' τ).const_mul (-(2 * μ))
      convert h using 1
      · funext x
        ring
      · ring
    exact (hlin.exp.const_mul (μ - ρ₀)).const_add ρ₀
  have hcont := solution_continuousOn hρ T
  obtain ⟨M, hM⟩ := isCompact_Icc.exists_bound_of_continuousOn hcont
  have hHcont : ContinuousOn (fun τ => ρ τ * (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * τ))) - μ * ρ₀)
      (Set.Icc 0 T) :=
    (hcont.mul (Continuous.continuousOn (by fun_prop))).sub continuousOn_const
  have hH' : ∀ τ ∈ Set.Ico (0 : ℝ) T,
      HasDerivWithinAt (fun τ => ρ τ * (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * τ))) - μ * ρ₀)
        (radialRate μ (-1) 0 (ρ τ) * (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * τ)))
          + ρ τ * ((μ - ρ₀) * (Real.exp (-(2 * μ * τ)) * (-(2 * μ))))) (Set.Ici τ) τ := by
    intro τ hτ
    have h1 := (hρ τ hτ.1).mono (Set.Ici_subset_Ici.mpr hτ.1)
    exact (h1.mul (hB' τ).hasDerivWithinAt).sub_const (μ * ρ₀)
  have hbound : ∀ τ ∈ Set.Ico (0 : ℝ) T,
      ‖radialRate μ (-1) 0 (ρ τ) * (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * τ)))
          + ρ τ * ((μ - ρ₀) * (Real.exp (-(2 * μ * τ)) * (-(2 * μ))))‖
        ≤ 2 * M * ‖ρ τ * (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * τ))) - μ * ρ₀‖ + 0 := by
    intro τ hτ
    have hid : radialRate μ (-1) 0 (ρ τ) * (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * τ)))
          + ρ τ * ((μ - ρ₀) * (Real.exp (-(2 * μ * τ)) * (-(2 * μ))))
        = -2 * ρ τ * (ρ τ * (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * τ))) - μ * ρ₀) := by
      rw [radialRate_eq]
      ring
    have hMτ := hM τ (Set.Ico_subset_Icc_self hτ)
    rw [Real.norm_eq_abs] at hMτ
    rw [hid, add_zero, Real.norm_eq_abs, Real.norm_eq_abs, abs_mul, abs_mul,
      show |(-2 : ℝ)| = 2 by norm_num]
    have := abs_nonneg (ρ τ * (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * τ))) - μ * ρ₀)
    nlinarith
  have hstart : ‖ρ 0 * (ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * 0))) - μ * ρ₀‖ ≤ 0 := by
    rw [h0, mul_zero, neg_zero, Real.exp_zero, mul_one,
      show ρ₀ * (ρ₀ + (μ - ρ₀)) - μ * ρ₀ = 0 by ring, norm_zero]
  have hG := norm_le_gronwallBound_of_norm_deriv_right_le hHcont hH' hstart hbound T ⟨hT, le_rfl⟩
  rw [gronwallBound_ε0_δ0] at hG
  have hHT := norm_le_zero_iff.mp hG
  have he1 : Real.exp (-(2 * μ * T)) ≤ 1 := Real.exp_le_one_iff.mpr (by nlinarith)
  have he0 : 0 < Real.exp (-(2 * μ * T)) := Real.exp_pos _
  have hBpos : 0 < ρ₀ + (μ - ρ₀) * Real.exp (-(2 * μ * T)) := by nlinarith
  rw [logistic_eq, eq_div_iff hBpos.ne']
  linarith

/-- Along the spine flow, the squared amplitude of a cubic site with no input IS the logistic of its start. -/
theorem cubic_normSq_eq_logistic {n : ℕ} (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (i : Fin n)
    (hK : ∀ j, K i j = 0) (hμ : 0 < μ i) (hg : g i = -1) (hs : s i = 0) (st : ℝ → State n)
    (hw : ∀ t, 0 ≤ t →
      HasDerivWithinAt (fun τ => cart (st τ i)) (slCanonFlow K ω c μ g s (st t) i) (Set.Ici 0) t) :
    ∀ t, 0 ≤ t → ((st t i).amp : ℝ) ^ 2 = logistic (μ i) (((st 0 i).amp : ℝ) ^ 2) t := by
  refine logistic_unique hμ (sq_nonneg _) rfl (fun t ht => ?_)
  have h := radial_law_of_flow K ω c μ g s i hK st (hw t ht)
  rw [hg, hs] at h
  exact h

/-- **THE CUBIC CYCLE ATTRACTS EVERY NONZERO START (in the spine flow).** A cubic site (`g = −1`, `s = 0`, `μ > 0`)
with no input, following `slCanonFlow` on `[0, ∞)` from a nonzero amplitude, has
`|a(t)² − μ| ≤ (μ |a(0)² − μ| / min μ a(0)²) e^{−2μt}` and `a(t) → √μ`: it reaches the cycle, at rate `2μ`. -/
theorem cubic_attracts {n : ℕ} (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (i : Fin n)
    (hK : ∀ j, K i j = 0) (hμ : 0 < μ i) (hg : g i = -1) (hs : s i = 0) (st : ℝ → State n)
    (hw : ∀ t, 0 ≤ t →
      HasDerivWithinAt (fun τ => cart (st τ i)) (slCanonFlow K ω c μ g s (st t) i) (Set.Ici 0) t)
    (h0 : 0 < ((st 0 i).amp : ℝ)) :
    (∀ t, 0 ≤ t → |((st t i).amp : ℝ) ^ 2 - μ i| ≤
        μ i * |((st 0 i).amp : ℝ) ^ 2 - μ i| / min (μ i) (((st 0 i).amp : ℝ) ^ 2) * Real.exp (-(2 * μ i * t))) ∧
      Tendsto (fun t => ((st t i).amp : ℝ)) atTop (𝓝 (Real.sqrt (μ i))) := by
  have hρ₀ : 0 < ((st 0 i).amp : ℝ) ^ 2 := pow_pos h0 2
  have heq := cubic_normSq_eq_logistic K ω c μ g s i hK hμ hg hs st hw
  refine ⟨fun t ht => ?_, ?_⟩
  · rw [heq t ht]
    exact logistic_approach hμ hρ₀ ht
  · refine ((logistic_tendsto hμ hρ₀).sqrt).congr' ?_
    filter_upwards [eventually_ge_atTop 0] with t ht
    rw [← heq t ht, Real.sqrt_sq (NNReal.coe_nonneg _)]

/-- **ONE CUBIC UNIT, IN ITS OWN COORDINATE.** A curve `w` following the one-site canonical flow (`K = 0`, `g = −1`,
`s = 0`, `μ > 0`) on `[0, ∞)` from `w(0) ≠ 0` has `|w(t)| → √μ`. -/
theorem cubic_attracts_one_site {ω c μ : ℝ} (hμ : 0 < μ) (w : ℝ → ℂ)
    (hw : ∀ t, 0 ≤ t → HasDerivWithinAt w
      (slCanonFlow zeroC (fun _ => ω) (fun _ => c) (fun _ => μ) (fun _ => -1) (fun _ => 0)
        (fun _ : Fin 1 => ofCart (w t)) 0) (Set.Ici 0) t)
    (h0 : w 0 ≠ 0) : Tendsto (fun t => ‖w t‖) atTop (𝓝 (Real.sqrt μ)) := by
  have hfun : (fun τ => cart ((fun τ (_ : Fin 1) => ofCart (w τ)) τ 0)) = w := funext fun τ => cart_ofCart (w τ)
  have h := (cubic_attracts zeroC (fun _ => ω) (fun _ => c) (fun _ => μ) (fun _ => -1) (fun _ => 0) 0
    (fun _ => rfl) hμ rfl rfl (fun τ _ => ofCart (w τ)) (fun t ht => by rw [hfun]; exact hw t ht)
    (by rw [ofCart_amp]; exact norm_pos_iff.mpr h0)).2
  simpa only [ofCart_amp] using h

/-! ## Part C — the quintic's hysteresis: a rhythm that keeps itself going -/

/-- The radial law factors: `2ρ(μ + gρ − sρ²) = −2s ρ (ρ − ρ₋)(ρ − ρ₊)`. -/
theorem radialRate_factor {μ g s : ℝ} (hs : s ≠ 0) (hD : 0 ≤ g ^ 2 + 4 * μ * s) (ρ : ℝ) :
    radialRate μ g s ρ = -2 * s * ρ * (ρ - rhoMinus μ g s) * (ρ - rhoPlus μ g s) := by
  rw [radialRate, landauGain_factor hs hD]
  ring

/-- In the window `−g²/(4s) < μ < 0` (`s, g > 0`): `g² + 4μs > 0` and `0 < ρ₋ < ρ₊`. -/
theorem quintic_window {μ g s : ℝ} (hs : 0 < s) (hg : 0 < g) (hlo : -(g ^ 2 / (4 * s)) < μ) (hhi : μ < 0) :
    0 < g ^ 2 + 4 * μ * s ∧ 0 < rhoMinus μ g s ∧ rhoMinus μ g s < rhoPlus μ g s := by
  rw [← neg_div, div_lt_iff₀ (by positivity)] at hlo
  have hD : 0 < g ^ 2 + 4 * μ * s := by linarith
  have hlt : Real.sqrt (g ^ 2 + 4 * μ * s) < g := (Real.sqrt_lt' hg).mpr (by nlinarith)
  have hsq : 0 < Real.sqrt (g ^ 2 + 4 * μ * s) := Real.sqrt_pos.mpr hD
  refine ⟨hD, ?_, ?_⟩
  · unfold rhoMinus
    apply div_pos <;> linarith
  · unfold rhoMinus rhoPlus
    apply div_lt_div_of_pos_right _ (by linarith)
    linarith

/-- The radial law vanishes exactly at `0`, `ρ₋` and `ρ₊` (`s ≠ 0`, `g² + 4μs ≥ 0`). -/
theorem radialRate_eq_zero_iff {μ g s : ℝ} (hs : s ≠ 0) (hD : 0 ≤ g ^ 2 + 4 * μ * s) (ρ : ℝ) :
    radialRate μ g s ρ = 0 ↔ ρ = 0 ∨ ρ = rhoMinus μ g s ∨ ρ = rhoPlus μ g s := by
  rw [radialRate_factor hs hD]
  simp only [mul_eq_zero, sub_eq_zero, neg_eq_zero, two_ne_zero, hs, false_or, or_assoc]

/-- **THE QUINTIC IS BISTABLE.** For `s, g > 0` and `−g²/(4s) < μ < 0` the radial law has exactly three equilibria,
`0 < ρ₋ < ρ₊`: rest (slope `2μ < 0`) and the cycle `ρ₊` (slope `−2ρ₊ √(g² + 4μs) < 0`) are stable, the barrier `ρ₋`
(slope `+2ρ₋ √(g² + 4μs) > 0`) is unstable. -/
theorem quintic_bistable {μ g s : ℝ} (hs : 0 < s) (hg : 0 < g) (hlo : -(g ^ 2 / (4 * s)) < μ) (hhi : μ < 0) :
    (0 < rhoMinus μ g s ∧ rhoMinus μ g s < rhoPlus μ g s) ∧
      (∀ ρ, radialRate μ g s ρ = 0 ↔ ρ = 0 ∨ ρ = rhoMinus μ g s ∨ ρ = rhoPlus μ g s) ∧
      (HasDerivAt (radialRate μ g s) (2 * μ) 0 ∧ 2 * μ < 0) ∧
      (HasDerivAt (radialRate μ g s) (2 * rhoMinus μ g s * Real.sqrt (g ^ 2 + 4 * μ * s)) (rhoMinus μ g s) ∧
        0 < 2 * rhoMinus μ g s * Real.sqrt (g ^ 2 + 4 * μ * s)) ∧
      (HasDerivAt (radialRate μ g s) (-2 * rhoPlus μ g s * Real.sqrt (g ^ 2 + 4 * μ * s)) (rhoPlus μ g s) ∧
        -2 * rhoPlus μ g s * Real.sqrt (g ^ 2 + 4 * μ * s) < 0) := by
  obtain ⟨hD, hm, hmp⟩ := quintic_window hs hg hlo hhi
  have hsq : 0 < Real.sqrt (g ^ 2 + 4 * μ * s) := Real.sqrt_pos.mpr hD
  refine ⟨⟨hm, hmp⟩, radialRate_eq_zero_iff hs.ne' hD.le, ⟨radial_deriv_at_zero μ g s, by linarith⟩,
    ⟨radial_deriv_at_minus hs hD.le, by positivity⟩, ⟨radial_deriv_at_plus hs hD.le, ?_⟩⟩
  have : 0 < rhoPlus μ g s := hm.trans hmp
  nlinarith

/-- **THE SIGN OF THE RADIAL LAW** (`s > 0`, `g² + 4μs ≥ 0`, `ρ > 0`): negative above `ρ₊`, positive between `ρ₋`
and `ρ₊`, negative below `ρ₋`. -/
theorem radialRate_sign {μ g s : ℝ} (hs : 0 < s) (hD : 0 ≤ g ^ 2 + 4 * μ * s) {ρ : ℝ} (hρ : 0 < ρ) :
    (rhoPlus μ g s < ρ → radialRate μ g s ρ < 0) ∧
      (rhoMinus μ g s < ρ → ρ < rhoPlus μ g s → 0 < radialRate μ g s ρ) ∧
      (ρ < rhoMinus μ g s → radialRate μ g s ρ < 0) := by
  have hmp : rhoMinus μ g s ≤ rhoPlus μ g s := by
    have h1 := rhoPlus_sub_rhoMinus (μ := μ) (g := g) hs.ne'
    have h2 : 0 ≤ Real.sqrt (g ^ 2 + 4 * μ * s) / s := div_nonneg (Real.sqrt_nonneg _) hs.le
    linarith
  have hf := radialRate_factor hs.ne' hD ρ
  refine ⟨fun h1 => ?_, fun h1 h2 => ?_, fun h1 => ?_⟩
  · have h2 : 0 < ρ * ((ρ - rhoMinus μ g s) * (ρ - rhoPlus μ g s)) :=
      mul_pos hρ (mul_pos (by linarith) (by linarith))
    rw [hf]
    nlinarith
  · have h3 : 0 < ρ * ((ρ - rhoMinus μ g s) * (rhoPlus μ g s - ρ)) :=
      mul_pos hρ (mul_pos (by linarith) (by linarith))
    rw [hf]
    nlinarith
  · have h2 : 0 < ρ * ((rhoMinus μ g s - ρ) * (rhoPlus μ g s - ρ)) :=
      mul_pos hρ (mul_pos (by linarith) (by linarith))
    rw [hf]
    nlinarith

/-- **THE PHASE LINE.** In the window, below the barrier the amplitude falls (`ρ̇ < 0` on `(0, ρ₋)`), between the
barrier and the cycle it rises (`ρ̇ > 0` on `(ρ₋, ρ₊)`), and above the cycle it falls (`ρ̇ < 0` on `(ρ₊, ∞)`). -/
theorem quintic_phase_line {μ g s : ℝ} (hs : 0 < s) (hg : 0 < g) (hlo : -(g ^ 2 / (4 * s)) < μ) (hhi : μ < 0) :
    (∀ ρ, 0 < ρ → ρ < rhoMinus μ g s → radialRate μ g s ρ < 0) ∧
      (∀ ρ, rhoMinus μ g s < ρ → ρ < rhoPlus μ g s → 0 < radialRate μ g s ρ) ∧
      (∀ ρ, rhoPlus μ g s < ρ → radialRate μ g s ρ < 0) := by
  obtain ⟨hD, hm, hmp⟩ := quintic_window hs hg hlo hhi
  exact ⟨fun ρ h0 h1 => (radialRate_sign hs hD.le h0).2.2 h1,
    fun ρ h0 h1 => (radialRate_sign hs hD.le (hm.trans h0)).2.1 h0 h1,
    fun ρ h0 => (radialRate_sign hs hD.le ((hm.trans hmp).trans h0)).1 h0⟩

/-- **THE FOLD.** At `μ = −g²/(4s)` the two roots meet at `g/(2s)` and the gain is `−s (ρ − g/(2s))² ≤ 0` (a
saddle-node); below it the gain is negative for every `ρ`, so every nonzero amplitude falls: only rest. -/
theorem quintic_fold {μ g s : ℝ} (hs : 0 < s) :
    (μ = -(g ^ 2 / (4 * s)) →
      rhoMinus μ g s = g / (2 * s) ∧ rhoPlus μ g s = g / (2 * s) ∧
        ∀ ρ, landauGain μ g s ρ = -s * (ρ - g / (2 * s)) ^ 2) ∧
      (μ < -(g ^ 2 / (4 * s)) → ∀ ρ, landauGain μ g s ρ < 0 ∧ (0 < ρ → radialRate μ g s ρ < 0)) := by
  have hs' : s ≠ 0 := hs.ne'
  refine ⟨fun hμ => ?_, fun hμ ρ => ?_⟩
  · have hD : g ^ 2 + 4 * μ * s = 0 := by
      rw [hμ]
      field_simp
      ring
    refine ⟨?_, ?_, fun ρ => ?_⟩
    · unfold rhoMinus
      rw [hD, Real.sqrt_zero, sub_zero]
    · unfold rhoPlus
      rw [hD, Real.sqrt_zero, add_zero]
    · unfold landauGain
      rw [hμ]
      field_simp
      ring
  · have hneg : μ + g ^ 2 / (4 * s) < 0 := by linarith
    have hsplit : landauGain μ g s ρ = -s * (ρ - g / (2 * s)) ^ 2 + (μ + g ^ 2 / (4 * s)) := by
      unfold landauGain
      field_simp
      ring
    have hg0 : landauGain μ g s ρ < 0 := by
      rw [hsplit]
      nlinarith [sq_nonneg (ρ - g / (2 * s))]
    refine ⟨hg0, fun hρ => ?_⟩
    rw [radialRate]
    nlinarith

/-! ### The hysteresis, globally: above the barrier the unit rings at `ρ₊`, below it the unit rests -/

/-- **BACKWARD GRONWALL.** If `h` is continuous on `[0, T]` and on `(0, T]` has derivative `h'` with `|h'| ≤ L |h|`,
then `|h 0| ≤ |h T| e^{LT}`: a solution of a linear law that vanishes at `T` vanished at `0`. -/
theorem abs_le_of_abs_deriv_le {h h' : ℝ → ℝ} {L T : ℝ} (hT : 0 ≤ T) (hc : ContinuousOn h (Set.Icc 0 T))
    (hd : ∀ t ∈ Set.Ioc 0 T, HasDerivAt h (h' t) t) (hb : ∀ t ∈ Set.Ioc 0 T, |h' t| ≤ L * |h t|) :
    |h 0| ≤ |h T| * Real.exp (L * T) := by
  have hkc : ContinuousOn (fun τ => h (T - τ)) (Set.Icc 0 T) := by
    refine hc.comp (continuousOn_const.sub continuousOn_id) ?_
    intro τ hτ
    exact ⟨by linarith [hτ.2], by linarith [hτ.1]⟩
  have hmem : ∀ τ ∈ Set.Ico (0 : ℝ) T, T - τ ∈ Set.Ioc 0 T := fun τ hτ =>
    ⟨by linarith [hτ.2], by linarith [hτ.1]⟩
  have hkd : ∀ τ ∈ Set.Ico (0 : ℝ) T,
      HasDerivWithinAt (fun τ => h (T - τ)) (-h' (T - τ)) (Set.Ici τ) τ :=
    fun τ hτ => (HasDerivAt.comp_const_sub T τ (hd (T - τ) (hmem τ hτ))).hasDerivWithinAt
  have hkb : ∀ τ ∈ Set.Ico (0 : ℝ) T, ‖-h' (T - τ)‖ ≤ L * ‖h (T - τ)‖ + 0 := by
    intro τ hτ
    rw [norm_neg, Real.norm_eq_abs, Real.norm_eq_abs, add_zero]
    exact hb (T - τ) (hmem τ hτ)
  have hG := norm_le_gronwallBound_of_norm_deriv_right_le hkc hkd (le_refl ‖h (T - 0)‖) hkb T ⟨hT, le_rfl⟩
  simp only [gronwallBound_ε0, sub_self, sub_zero, Real.norm_eq_abs] at hG
  exact hG

/-- The radial law at an equilibrium `e` factors as `(ρ − e)` times a polynomial. -/
theorem radialRate_sub_root {μ g s e : ℝ} (he : radialRate μ g s e = 0) (x : ℝ) :
    radialRate μ g s x = (x - e) * (2 * μ + 2 * g * (x + e) - 2 * s * (x ^ 2 + x * e + e ^ 2)) := by
  have h : radialRate μ g s x - radialRate μ g s e
      = (x - e) * (2 * μ + 2 * g * (x + e) - 2 * s * (x ^ 2 + x * e + e ^ 2)) := by
    rw [radialRate_eq, radialRate_eq]
    ring
  rw [he, sub_zero] at h
  exact h

/-- Along a solution, the factor of `radialRate_sub_root` is bounded on every `[0, T]`. -/
theorem radial_factor_bound {μ g s e T : ℝ} {ρ : ℝ → ℝ} (hc : ContinuousOn ρ (Set.Icc 0 T)) :
    ∃ L, ∀ t ∈ Set.Icc 0 T, |2 * μ + 2 * g * (ρ t + e) - 2 * s * (ρ t ^ 2 + ρ t * e + e ^ 2)| ≤ L := by
  have hq : ContinuousOn (fun t => 2 * μ + 2 * g * (ρ t + e) - 2 * s * (ρ t ^ 2 + ρ t * e + e ^ 2))
      (Set.Icc 0 T) := by
    fun_prop
  obtain ⟨L, hL⟩ := isCompact_Icc.exists_bound_of_continuousOn hq
  exact ⟨L, fun t ht => by simpa [Real.norm_eq_abs] using hL t ht⟩

/-- **AN EQUILIBRIUM HOLDS.** A solution on `[0, ∞)` of the radial law started at an equilibrium stays there. -/
theorem radial_rest_holds {μ g s e : ℝ} (he : radialRate μ g s e = 0) {ρ : ℝ → ℝ}
    (hρ : ∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ g s (ρ t)) (Set.Ici 0) t) (h0 : ρ 0 = e) :
    ∀ t, 0 ≤ t → ρ t = e := by
  intro T hT
  have hc := solution_continuousOn hρ T
  obtain ⟨L, hL⟩ := radial_factor_bound (μ := μ) (g := g) (s := s) (e := e) hc
  have hcont : ContinuousOn (fun t => ρ t - e) (Set.Icc 0 T) := hc.sub continuousOn_const
  have hder : ∀ τ ∈ Set.Ico (0 : ℝ) T,
      HasDerivWithinAt (fun t => ρ t - e) (radialRate μ g s (ρ τ)) (Set.Ici τ) τ :=
    fun τ hτ => ((hρ τ hτ.1).mono (Set.Ici_subset_Ici.mpr hτ.1)).sub_const e
  have hbound : ∀ τ ∈ Set.Ico (0 : ℝ) T, ‖radialRate μ g s (ρ τ)‖ ≤ L * ‖ρ τ - e‖ + 0 := by
    intro τ hτ
    rw [radialRate_sub_root he, Real.norm_eq_abs, Real.norm_eq_abs, add_zero, abs_mul, mul_comm L]
    exact mul_le_mul_of_nonneg_left (hL τ (Set.Ico_subset_Icc_self hτ)) (abs_nonneg _)
  have hstart : ‖ρ 0 - e‖ ≤ 0 := by rw [h0, sub_self, norm_zero]
  have hG := norm_le_gronwallBound_of_norm_deriv_right_le hcont hder hstart hbound T ⟨hT, le_rfl⟩
  rw [gronwallBound_ε0_δ0] at hG
  have h : ρ T - e = 0 := norm_le_zero_iff.mp hG
  linarith

/-- **NO CROSSING.** A solution on `[0, ∞)` of the radial law that does not start at an equilibrium `e` never reaches
it (backward Gronwall: `ρ − e` obeys a linear law). -/
theorem radial_no_cross {μ g s e : ℝ} (he : radialRate μ g s e = 0) {ρ : ℝ → ℝ}
    (hρ : ∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ g s (ρ t)) (Set.Ici 0) t) (h0 : ρ 0 ≠ e) :
    ∀ t, 0 ≤ t → ρ t ≠ e := by
  intro T hT hTe
  have hc := solution_continuousOn hρ T
  obtain ⟨L, hL⟩ := radial_factor_bound (μ := μ) (g := g) (s := s) (e := e) hc
  have hb := abs_le_of_abs_deriv_le (h := fun t => ρ t - e) (h' := fun t => radialRate μ g s (ρ t)) (L := L) hT
    (hc.sub continuousOn_const)
    (fun t ht => ((hρ t ht.1.le).hasDerivAt (Ici_mem_nhds ht.1)).sub_const e)
    (fun t ht => by
      rw [radialRate_sub_root he, abs_mul, mul_comm L]
      exact mul_le_mul_of_nonneg_left (hL t (Set.Ioc_subset_Icc_self ht)) (abs_nonneg _))
  simp only [hTe, sub_self, abs_zero, zero_mul] at hb
  exact h0 (sub_eq_zero.mp (abs_nonpos_iff.mp hb))

/-- A solution that starts below an equilibrium stays below it. -/
theorem radial_stays_below {μ g s e : ℝ} (he : radialRate μ g s e = 0) {ρ : ℝ → ℝ}
    (hρ : ∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ g s (ρ t)) (Set.Ici 0) t) (h0 : ρ 0 < e) :
    ∀ t, 0 ≤ t → ρ t < e := by
  intro T hT
  by_contra hcon
  obtain ⟨τ, hτ, hτe⟩ := intermediate_value_Icc hT (solution_continuousOn hρ T) ⟨h0.le, not_lt.mp hcon⟩
  exact radial_no_cross he hρ h0.ne τ hτ.1 hτe

/-- A solution that starts above an equilibrium stays above it. -/
theorem radial_stays_above {μ g s e : ℝ} (he : radialRate μ g s e = 0) {ρ : ℝ → ℝ}
    (hρ : ∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ g s (ρ t)) (Set.Ici 0) t) (h0 : e < ρ 0) :
    ∀ t, 0 ≤ t → e < ρ t := by
  intro T hT
  by_contra hcon
  obtain ⟨τ, hτ, hτe⟩ := intermediate_value_Icc' hT (solution_continuousOn hρ T) ⟨not_lt.mp hcon, h0.le⟩
  exact radial_no_cross he hρ h0.ne' τ hτ.1 hτe

/-- **EXPONENTIAL COMPARISON.** If `u̇ ≤ −c u` on `(0, ∞)` for a solution on `[0, ∞)`, then `u(t) ≤ u(0) e^{−ct}`. -/
theorem le_mul_exp_of_deriv_le {u u' : ℝ → ℝ} {c : ℝ}
    (hu : ∀ t, 0 ≤ t → HasDerivWithinAt u (u' t) (Set.Ici 0) t) (hle : ∀ t, 0 < t → u' t ≤ -c * u t) :
    ∀ t, 0 ≤ t → u t ≤ u 0 * Real.exp (-(c * t)) := by
  have hv : ∀ t, 0 ≤ t → HasDerivWithinAt (fun t => u t * Real.exp (c * t))
      (u' t * Real.exp (c * t) + u t * (Real.exp (c * t) * c)) (Set.Ici 0) t := by
    intro t ht
    have hexp : HasDerivAt (fun t => Real.exp (c * t)) (Real.exp (c * t) * c) t := by
      have h := ((hasDerivAt_id' t).const_mul c).exp
      rw [mul_one] at h
      exact h
    exact (hu t ht).mul hexp.hasDerivWithinAt
  have hcont : ContinuousOn (fun t => u t * Real.exp (c * t)) (Set.Ici 0) := fun t ht =>
    (hv t ht).continuousWithinAt
  have hder : ∀ x ∈ interior (Set.Ici (0 : ℝ)), HasDerivAt (fun t => u t * Real.exp (c * t))
      (u' x * Real.exp (c * x) + u x * (Real.exp (c * x) * c)) x := by
    rw [interior_Ici]
    intro x hx
    exact (hv x (le_of_lt hx)).hasDerivAt (Ici_mem_nhds hx)
  have hanti := antitoneOn_of_deriv_nonpos (convex_Ici 0) hcont
    (fun x hx => (hder x hx).differentiableAt.differentiableWithinAt)
    (fun x hx => by
      rw [(hder x hx).deriv]
      rw [interior_Ici] at hx
      have h1 := hle x hx
      have he := Real.exp_pos (c * x)
      nlinarith)
  intro t ht
  have h := hanti Set.self_mem_Ici ht ht
  simp only [mul_zero, Real.exp_zero, mul_one] at h
  have he := Real.exp_pos (c * t)
  rw [Real.exp_neg, ← div_eq_mul_inv, le_div_iff₀ he]
  exact h

/-- **ABOVE THE BARRIER THE UNIT RINGS AT `ρ₊`.** For `s > 0`, `g² + 4μs > 0` and `ρ₊ > 0`, a solution on `[0, ∞)` of
the radial law that starts above rest and above the barrier (`ρ(0) > 0`, `ρ(0) > ρ₋`) converges to the cycle at least
exponentially: `|ρ(t) − ρ₊| ≤ |ρ(0) − ρ₊| e^{−ct}` with `c = 2s m (m − ρ₋) > 0`, `m = min(ρ(0), ρ₊)` (from above,
`c = 2ρ₊ √(g² + 4μs)`, the linear rate). -/
theorem radial_attracts_plus {μ g s : ℝ} (hs : 0 < s) (hD : 0 < g ^ 2 + 4 * μ * s) (hP : 0 < rhoPlus μ g s)
    {ρ : ℝ → ℝ} (hρ : ∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ g s (ρ t)) (Set.Ici 0) t)
    (h0 : 0 < ρ 0) (hm : rhoMinus μ g s < ρ 0) :
    0 < 2 * s * min (ρ 0) (rhoPlus μ g s) * (min (ρ 0) (rhoPlus μ g s) - rhoMinus μ g s) ∧
      ∀ t, 0 ≤ t → |ρ t - rhoPlus μ g s| ≤ |ρ 0 - rhoPlus μ g s| *
        Real.exp (-(2 * s * min (ρ 0) (rhoPlus μ g s) * (min (ρ 0) (rhoPlus μ g s) - rhoMinus μ g s) * t)) := by
  have hmp : rhoMinus μ g s < rhoPlus μ g s := by
    have h1 := rhoPlus_sub_rhoMinus (μ := μ) (g := g) hs.ne'
    have h2 : 0 < Real.sqrt (g ^ 2 + 4 * μ * s) / s := div_pos (Real.sqrt_pos.mpr hD) hs
    linarith
  have hrootP : radialRate μ g s (rhoPlus μ g s) = 0 := by rw [radialRate, rhoPlus_root hs.ne' hD.le, mul_zero]
  have hrootM : radialRate μ g s (rhoMinus μ g s) = 0 := by rw [radialRate, rhoMinus_root hs.ne' hD.le, mul_zero]
  have hroot0 : radialRate μ g s 0 = 0 := by rw [radialRate_eq]; ring
  have hm0 : 0 < min (ρ 0) (rhoPlus μ g s) := lt_min h0 hP
  have hmM : 0 < min (ρ 0) (rhoPlus μ g s) - rhoMinus μ g s := by
    rcases min_cases (ρ 0) (rhoPlus μ g s) with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;> linarith
  have hge : ∀ t, 0 ≤ t → min (ρ 0) (rhoPlus μ g s) ≤ ρ t := by
    rcases lt_trichotomy (ρ 0) (rhoPlus μ g s) with hlt | heq | hgt
    · have hbelow := radial_stays_below hrootP hρ hlt
      have habove0 := radial_stays_above hroot0 hρ h0
      have haboveM := radial_stays_above hrootM hρ hm
      have hcont : ContinuousOn ρ (Set.Ici 0) := fun x hx => (hρ x hx).continuousWithinAt
      have hder : ∀ x ∈ interior (Set.Ici (0 : ℝ)), HasDerivAt ρ (radialRate μ g s (ρ x)) x := by
        rw [interior_Ici]
        intro x hx
        exact (hρ x (le_of_lt hx)).hasDerivAt (Ici_mem_nhds hx)
      have hmono := monotoneOn_of_deriv_nonneg (convex_Ici 0) hcont
        (fun x hx => (hder x hx).differentiableAt.differentiableWithinAt)
        (fun x hx => by
          rw [(hder x hx).deriv]
          rw [interior_Ici] at hx
          exact ((radialRate_sign hs hD.le (habove0 x hx.le)).2.1 (haboveM x hx.le) (hbelow x hx.le)).le)
      intro t ht
      exact (min_le_left _ _).trans (hmono Set.self_mem_Ici ht ht)
    · intro t ht
      rw [radial_rest_holds hrootP hρ heq t ht]
      exact min_le_right _ _
    · intro t ht
      exact (min_le_right _ _).trans (radial_stays_above hrootP hρ hgt t ht).le
  refine ⟨by positivity, fun t ht => ?_⟩
  have hu : ∀ t, 0 ≤ t → HasDerivWithinAt (fun t => (ρ t - rhoPlus μ g s) * (ρ t - rhoPlus μ g s))
      (radialRate μ g s (ρ t) * (ρ t - rhoPlus μ g s) + (ρ t - rhoPlus μ g s) * radialRate μ g s (ρ t))
      (Set.Ici 0) t :=
    fun t ht => ((hρ t ht).sub_const _).mul ((hρ t ht).sub_const _)
  have hle : ∀ t, 0 < t →
      radialRate μ g s (ρ t) * (ρ t - rhoPlus μ g s) + (ρ t - rhoPlus μ g s) * radialRate μ g s (ρ t)
        ≤ -(2 * (2 * s * min (ρ 0) (rhoPlus μ g s) * (min (ρ 0) (rhoPlus μ g s) - rhoMinus μ g s)))
          * ((ρ t - rhoPlus μ g s) * (ρ t - rhoPlus μ g s)) := by
    intro t ht
    have hρm := hge t ht.le
    have hprod : min (ρ 0) (rhoPlus μ g s) * (min (ρ 0) (rhoPlus μ g s) - rhoMinus μ g s)
        ≤ ρ t * (ρ t - rhoMinus μ g s) := by
      have h1 : 0 ≤ (ρ t - min (ρ 0) (rhoPlus μ g s)) * (ρ t + min (ρ 0) (rhoPlus μ g s) - rhoMinus μ g s) :=
        mul_nonneg (by linarith) (by linarith)
      nlinarith
    have h2 : 0 ≤ s * ((ρ t - rhoPlus μ g s) * (ρ t - rhoPlus μ g s)) := mul_nonneg hs.le (mul_self_nonneg _)
    rw [radialRate_factor hs.ne' hD.le]
    nlinarith
  have hcmp := le_mul_exp_of_deriv_le hu hle t ht
  have hexp : Real.exp (-(2 * (2 * s * min (ρ 0) (rhoPlus μ g s) * (min (ρ 0) (rhoPlus μ g s) - rhoMinus μ g s))
      * t)) = Real.exp (-(2 * s * min (ρ 0) (rhoPlus μ g s) * (min (ρ 0) (rhoPlus μ g s) - rhoMinus μ g s) * t))
        ^ 2 := by
    rw [← Real.exp_nat_mul]
    congr 1
    push_cast
    ring
  rw [hexp] at hcmp
  have h2 : (ρ t - rhoPlus μ g s) ^ 2 ≤ ((ρ 0 - rhoPlus μ g s) *
      Real.exp (-(2 * s * min (ρ 0) (rhoPlus μ g s) * (min (ρ 0) (rhoPlus μ g s) - rhoMinus μ g s) * t))) ^ 2 := by
    nlinarith [hcmp]
  have h3 := sq_le_sq.mp h2
  rwa [abs_mul, abs_of_pos (Real.exp_pos _)] at h3

/-- **BELOW THE BARRIER THE UNIT RESTS.** For `s > 0`, `g² + 4μs > 0`, a solution on `[0, ∞)` of the radial law that
starts at or above rest and below the barrier (`0 ≤ ρ(0) < ρ₋`) stays nonnegative and decays at least exponentially:
`ρ(t) ≤ ρ(0) e^{−c't}` with `c' = 2s (ρ₋ − ρ(0))(ρ₊ − ρ(0)) > 0`. -/
theorem radial_rests_below {μ g s : ℝ} (hs : 0 < s) (hD : 0 < g ^ 2 + 4 * μ * s) {ρ : ℝ → ℝ}
    (hρ : ∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ g s (ρ t)) (Set.Ici 0) t)
    (h0 : 0 ≤ ρ 0) (hm : ρ 0 < rhoMinus μ g s) :
    0 < 2 * s * (rhoMinus μ g s - ρ 0) * (rhoPlus μ g s - ρ 0) ∧
      ∀ t, 0 ≤ t → 0 ≤ ρ t ∧
        ρ t ≤ ρ 0 * Real.exp (-(2 * s * (rhoMinus μ g s - ρ 0) * (rhoPlus μ g s - ρ 0) * t)) := by
  have hmp : rhoMinus μ g s < rhoPlus μ g s := by
    have h1 := rhoPlus_sub_rhoMinus (μ := μ) (g := g) hs.ne'
    have h2 : 0 < Real.sqrt (g ^ 2 + 4 * μ * s) / s := div_pos (Real.sqrt_pos.mpr hD) hs
    linarith
  have hrootM : radialRate μ g s (rhoMinus μ g s) = 0 := by rw [radialRate, rhoMinus_root hs.ne' hD.le, mul_zero]
  have hroot0 : radialRate μ g s 0 = 0 := by rw [radialRate_eq]; ring
  have hc' : 0 < 2 * s * (rhoMinus μ g s - ρ 0) * (rhoPlus μ g s - ρ 0) := by
    have h1 : 0 < rhoMinus μ g s - ρ 0 := by linarith
    have h2 : 0 < rhoPlus μ g s - ρ 0 := by linarith
    positivity
  refine ⟨hc', ?_⟩
  rcases h0.lt_or_eq with hpos | hzero
  · have habove0 := radial_stays_above hroot0 hρ hpos
    have hbelowM := radial_stays_below hrootM hρ hm
    have hcont : ContinuousOn ρ (Set.Ici 0) := fun x hx => (hρ x hx).continuousWithinAt
    have hder : ∀ x ∈ interior (Set.Ici (0 : ℝ)), HasDerivAt ρ (radialRate μ g s (ρ x)) x := by
      rw [interior_Ici]
      intro x hx
      exact (hρ x (le_of_lt hx)).hasDerivAt (Ici_mem_nhds hx)
    have hanti := antitoneOn_of_deriv_nonpos (convex_Ici 0) hcont
      (fun x hx => (hder x hx).differentiableAt.differentiableWithinAt)
      (fun x hx => by
        rw [(hder x hx).deriv]
        rw [interior_Ici] at hx
        exact ((radialRate_sign hs hD.le (habove0 x hx.le)).2.2 (hbelowM x hx.le)).le)
    have hle : ∀ t, 0 < t →
        radialRate μ g s (ρ t) ≤ -(2 * s * (rhoMinus μ g s - ρ 0) * (rhoPlus μ g s - ρ 0)) * ρ t := by
      intro t ht
      have hρle : ρ t ≤ ρ 0 := hanti Set.self_mem_Ici ht.le ht.le
      have hρ0 := habove0 t ht.le
      have hprod : (rhoMinus μ g s - ρ 0) * (rhoPlus μ g s - ρ 0)
          ≤ (rhoMinus μ g s - ρ t) * (rhoPlus μ g s - ρ t) := by
        have h1 : 0 ≤ (rhoMinus μ g s - ρ t) * (ρ 0 - ρ t) := mul_nonneg (by linarith) (by linarith)
        have h2 : 0 ≤ (rhoPlus μ g s - ρ 0) * (ρ 0 - ρ t) := mul_nonneg (by linarith) (by linarith)
        nlinarith
      have hsρ : 0 < s * ρ t := mul_pos hs hρ0
      rw [radialRate_factor hs.ne' hD.le]
      nlinarith
    intro t ht
    exact ⟨(habove0 t ht).le, le_mul_exp_of_deriv_le hρ hle t ht⟩
  · intro t ht
    rw [radial_rest_holds hroot0 hρ hzero.symm t ht, ← hzero, zero_mul]
    exact ⟨le_rfl, le_rfl⟩

/-- An exponential bound gives the limit. -/
theorem tendsto_of_exp_bound {f : ℝ → ℝ} {L C c : ℝ} (hc : 0 < c)
    (h : ∀ t, 0 ≤ t → |f t - L| ≤ C * Real.exp (-(c * t))) : Tendsto f atTop (𝓝 L) := by
  have he : Tendsto (fun t => C * Real.exp (-(c * t))) atTop (𝓝 0) := by
    have h1 := (Real.tendsto_exp_neg_atTop_nhds_zero.comp (tendsto_id.const_mul_atTop hc)).const_mul C
    rw [mul_zero] at h1
    exact h1
  rw [tendsto_iff_norm_sub_tendsto_zero]
  refine squeeze_zero' (Eventually.of_forall fun t => norm_nonneg _) ?_ he
  filter_upwards [eventually_ge_atTop 0] with t ht
  rw [Real.norm_eq_abs]
  exact h t ht

/-- **THE QUINTIC CYCLE ATTRACTS EVERY START PAST THE BARRIER (in the spine flow).** A quintic site with no input
(`s > 0`, `g² + 4μs > 0`, `ρ₊ > 0`) following `slCanonFlow` on `[0, ∞)` from `a(0) > 0` with `a(0)² > ρ₋` reaches the
cycle at least exponentially: `|a(t)² − ρ₊| ≤ |a(0)² − ρ₊| e^{−ct}` for some `c > 0` (`radial_attracts_plus` gives
`c`), and `a(t) → √ρ₊`. -/
theorem quintic_cycle_attracts {n : ℕ} (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (i : Fin n)
    (hK : ∀ j, K i j = 0) (hs : 0 < s i) (hD : 0 < g i ^ 2 + 4 * μ i * s i) (hP : 0 < rhoPlus (μ i) (g i) (s i))
    (st : ℝ → State n)
    (hw : ∀ t, 0 ≤ t →
      HasDerivWithinAt (fun τ => cart (st τ i)) (slCanonFlow K ω c μ g s (st t) i) (Set.Ici 0) t)
    (h0 : 0 < ((st 0 i).amp : ℝ)) (hm : rhoMinus (μ i) (g i) (s i) < ((st 0 i).amp : ℝ) ^ 2) :
    (∃ r, 0 < r ∧ ∀ t, 0 ≤ t → |((st t i).amp : ℝ) ^ 2 - rhoPlus (μ i) (g i) (s i)|
        ≤ |((st 0 i).amp : ℝ) ^ 2 - rhoPlus (μ i) (g i) (s i)| * Real.exp (-(r * t))) ∧
      Tendsto (fun t => ((st t i).amp : ℝ)) atTop (𝓝 (Real.sqrt (rhoPlus (μ i) (g i) (s i)))) := by
  have hρ : ∀ t, 0 ≤ t → HasDerivWithinAt (fun τ => ((st τ i).amp : ℝ) ^ 2)
      (radialRate (μ i) (g i) (s i) (((st t i).amp : ℝ) ^ 2)) (Set.Ici 0) t :=
    fun t ht => radial_law_of_flow K ω c μ g s i hK st (hw t ht)
  obtain ⟨hr, hb⟩ := radial_attracts_plus hs hD hP hρ (pow_pos h0 2) hm
  refine ⟨⟨_, hr, hb⟩, ?_⟩
  refine ((tendsto_of_exp_bound hr hb).sqrt).congr (fun t => ?_)
  exact Real.sqrt_sq (NNReal.coe_nonneg _)

/-- **BELOW THE FOLD EVERY START RESTS.** For `s > 0` and `μ < −g²/(4s)`, the rate `γ = −(μ + g²/(4s))` is positive
and a solution on `[0, ∞)` of the radial law from `ρ(0) ≥ 0` stays nonnegative and decays as `ρ(t) ≤ ρ(0) e^{−2γt}`. -/
theorem below_fold_rests {μ g s : ℝ} (hs : 0 < s) (hμ : μ < -(g ^ 2 / (4 * s))) {ρ : ℝ → ℝ}
    (hρ : ∀ t, 0 ≤ t → HasDerivWithinAt ρ (radialRate μ g s (ρ t)) (Set.Ici 0) t) (h0 : 0 ≤ ρ 0) :
    0 < -(μ + g ^ 2 / (4 * s)) ∧
      ∀ t, 0 ≤ t → 0 ≤ ρ t ∧ ρ t ≤ ρ 0 * Real.exp (-(2 * (-(μ + g ^ 2 / (4 * s))) * t)) := by
  refine ⟨by linarith, ?_⟩
  have hroot0 : radialRate μ g s 0 = 0 := by rw [radialRate_eq]; ring
  have hgain : ∀ x, landauGain μ g s x ≤ μ + g ^ 2 / (4 * s) := by
    intro x
    have hsplit : landauGain μ g s x = -s * (x - g / (2 * s)) ^ 2 + (μ + g ^ 2 / (4 * s)) := by
      unfold landauGain
      field_simp
      ring
    rw [hsplit]
    nlinarith [sq_nonneg (x - g / (2 * s))]
  rcases h0.lt_or_eq with hpos | hzero
  · have habove0 := radial_stays_above hroot0 hρ hpos
    have hle : ∀ t, 0 < t → radialRate μ g s (ρ t) ≤ -(2 * (-(μ + g ^ 2 / (4 * s)))) * ρ t := by
      intro t ht
      have h1 := habove0 t ht.le
      have h2 := hgain (ρ t)
      rw [radialRate]
      nlinarith
    intro t ht
    exact ⟨(habove0 t ht).le, le_mul_exp_of_deriv_le hρ hle t ht⟩
  · intro t ht
    rw [radial_rest_holds hroot0 hρ hzero.symm t ht, ← hzero, zero_mul]
    exact ⟨le_rfl, le_rfl⟩

/-- **THE HYSTERESIS IN THE SPINE FLOW.** A quintic site with no input (`s, g > 0`, `−g²/(4s) < μ < 0`) following
`slCanonFlow` on `[0, ∞)`: if its squared amplitude starts above the barrier `ρ₋` its amplitude tends to `√ρ₊` (it
rings on its own at the cycle, with no drive), and if it starts below `ρ₋` its amplitude tends to `0` (it rests). -/
theorem quintic_hysteresis {n : ℕ} (K : Coupling (Fin n)) (ω c μ g s : Fin n → ℝ) (i : Fin n)
    (hK : ∀ j, K i j = 0) (hs : 0 < s i) (hg : 0 < g i) (hlo : -(g i ^ 2 / (4 * s i)) < μ i) (hhi : μ i < 0)
    (st : ℝ → State n)
    (hw : ∀ t, 0 ≤ t →
      HasDerivWithinAt (fun τ => cart (st τ i)) (slCanonFlow K ω c μ g s (st t) i) (Set.Ici 0) t) :
    (rhoMinus (μ i) (g i) (s i) < ((st 0 i).amp : ℝ) ^ 2 →
        Tendsto (fun t => ((st t i).amp : ℝ)) atTop (𝓝 (Real.sqrt (rhoPlus (μ i) (g i) (s i))))) ∧
      (((st 0 i).amp : ℝ) ^ 2 < rhoMinus (μ i) (g i) (s i) →
        Tendsto (fun t => ((st t i).amp : ℝ)) atTop (𝓝 0)) := by
  obtain ⟨hD, hm, hmp⟩ := quintic_window hs hg hlo hhi
  have hρ : ∀ t, 0 ≤ t → HasDerivWithinAt (fun τ => ((st τ i).amp : ℝ) ^ 2)
      (radialRate (μ i) (g i) (s i) (((st t i).amp : ℝ) ^ 2)) (Set.Ici 0) t :=
    fun t ht => radial_law_of_flow K ω c μ g s i hK st (hw t ht)
  have hamp : ∀ t, ((st t i).amp : ℝ) = Real.sqrt (((st t i).amp : ℝ) ^ 2) := fun t =>
    (Real.sqrt_sq (NNReal.coe_nonneg _)).symm
  constructor
  · intro habove
    have h0 : 0 < ((st 0 i).amp : ℝ) := by
      rcases (NNReal.coe_nonneg (st 0 i).amp).lt_or_eq with h | h
      · exact h
      · rw [← h] at habove
        linarith
    exact (quintic_cycle_attracts K ω c μ g s i hK hs hD (hm.trans hmp) st hw h0 habove).2
  · intro hbelow
    obtain ⟨hc, hb⟩ := radial_rests_below hs hD hρ (sq_nonneg _) hbelow
    have hlim := (tendsto_of_exp_bound (L := 0) hc (fun t ht => by
      rw [sub_zero, abs_of_nonneg (hb t ht).1]
      exact (hb t ht).2)).sqrt
    rw [Real.sqrt_zero] at hlim
    exact hlim.congr (fun t => (hamp t).symm)

/-! ## Part D — entrainment: the locking range (Adler) -/

/-- Adler's law for the phase `ψ` of the unit relative to a drive: `ψ̇ = Δ − κ sin ψ` (`Δ` the detuning, `κ` the
coupling). -/
noncomputable def adlerField (Δ κ ψ : ℝ) : ℝ := Δ - κ * Real.sin ψ

theorem adlerField_hasDerivAt (Δ κ ψ : ℝ) : HasDerivAt (adlerField Δ κ) (-κ * Real.cos ψ) ψ := by
  have h := ((Real.hasDerivAt_sin ψ).const_mul κ).const_sub Δ
  convert h using 1
  ring

/-- For `κ > 0` and `|Δ| ≤ κ`, `ψ* = arcsin(Δ/κ)` is a rest point. -/
theorem adler_arcsin_root {Δ κ : ℝ} (hκ : 0 < κ) (hΔ : |Δ| ≤ κ) : adlerField Δ κ (Real.arcsin (Δ / κ)) = 0 := by
  have h1 : -1 ≤ Δ / κ := by
    rw [le_div_iff₀ hκ]
    linarith [neg_abs_le Δ]
  have h2 : Δ / κ ≤ 1 := by
    rw [div_le_iff₀ hκ]
    linarith [le_abs_self Δ]
  have h3 : κ * (Δ / κ) = Δ := by field_simp
  unfold adlerField
  rw [Real.sin_arcsin h1 h2, h3, sub_self]

/-- **THE LOCKING RANGE.** For `κ > 0`, Adler's law has a rest point (a lock) iff `|Δ| ≤ κ`. -/
theorem adler_locks_iff {Δ κ : ℝ} (hκ : 0 < κ) : (∃ ψ, adlerField Δ κ ψ = 0) ↔ |Δ| ≤ κ := by
  constructor
  · rintro ⟨ψ, hψ⟩
    unfold adlerField at hψ
    have hΔ : Δ = κ * Real.sin ψ := by linarith
    rw [hΔ, abs_mul, abs_of_pos hκ]
    exact mul_le_of_le_one_right hκ.le (Real.abs_sin_le_one ψ)
  · exact fun h => ⟨_, adler_arcsin_root hκ h⟩

/-- `κ cos(arcsin(Δ/κ)) = √(κ² − Δ²)` for `κ > 0`. -/
theorem kappa_cos_arcsin {Δ κ : ℝ} (hκ : 0 < κ) :
    κ * Real.cos (Real.arcsin (Δ / κ)) = Real.sqrt (κ ^ 2 - Δ ^ 2) := by
  have hκ0 : κ ≠ 0 := hκ.ne'
  have hκ2 : Real.sqrt (κ ^ 2) = κ := Real.sqrt_sq hκ.le
  rw [Real.cos_arcsin]
  calc κ * Real.sqrt (1 - (Δ / κ) ^ 2) = Real.sqrt (κ ^ 2) * Real.sqrt (1 - (Δ / κ) ^ 2) := by rw [hκ2]
    _ = Real.sqrt (κ ^ 2 * (1 - (Δ / κ) ^ 2)) := (Real.sqrt_mul (sq_nonneg κ) _).symm
    _ = Real.sqrt (κ ^ 2 - Δ ^ 2) := by
        congr 1
        field_simp

/-- **THE LOCK IS STABLE, ITS MIRROR UNSTABLE.** For `κ > 0` and `|Δ| < κ`: `ψ* = arcsin(Δ/κ)` is a rest point where
the slope of the law is `−κ cos ψ* = −√(κ² − Δ²) < 0` (stable; the lock relaxes at `√(κ² − Δ²)`, which closes at the
edge of the range); `π − ψ*` is a rest point with slope `+√(κ² − Δ²) > 0` (unstable). -/
theorem adler_stable_root {Δ κ : ℝ} (hκ : 0 < κ) (hΔ : |Δ| < κ) :
    adlerField Δ κ (Real.arcsin (Δ / κ)) = 0 ∧
      HasDerivAt (adlerField Δ κ) (-κ * Real.cos (Real.arcsin (Δ / κ))) (Real.arcsin (Δ / κ)) ∧
      -κ * Real.cos (Real.arcsin (Δ / κ)) = -Real.sqrt (κ ^ 2 - Δ ^ 2) ∧
      -Real.sqrt (κ ^ 2 - Δ ^ 2) < 0 ∧
      adlerField Δ κ (Real.pi - Real.arcsin (Δ / κ)) = 0 ∧
      HasDerivAt (adlerField Δ κ) (Real.sqrt (κ ^ 2 - Δ ^ 2)) (Real.pi - Real.arcsin (Δ / κ)) := by
  have hr := adler_arcsin_root hκ hΔ.le
  have hc := kappa_cos_arcsin (Δ := Δ) hκ
  have hpos : 0 < Real.sqrt (κ ^ 2 - Δ ^ 2) := by
    apply Real.sqrt_pos.mpr
    nlinarith [abs_nonneg Δ, sq_abs Δ]
  refine ⟨hr, adlerField_hasDerivAt _ _ _, by rw [neg_mul, hc], by linarith, ?_, ?_⟩
  · unfold adlerField at hr ⊢
    rw [Real.sin_pi_sub]
    exact hr
  · have h := adlerField_hasDerivAt Δ κ (Real.pi - Real.arcsin (Δ / κ))
    rw [Real.cos_pi_sub] at h
    convert h using 1
    rw [← hc]
    ring

/-- **ALL THE LOCKS.** For `κ > 0` and `|Δ| ≤ κ`, the rest points of Adler's law are exactly `ψ* + 2πk` and
`π − ψ* + 2πk` (`k ∈ ℤ`). -/
theorem adler_roots {Δ κ : ℝ} (hκ : 0 < κ) (hΔ : |Δ| ≤ κ) (ψ : ℝ) :
    adlerField Δ κ ψ = 0 ↔ ∃ k : ℤ, ψ = Real.arcsin (Δ / κ) + 2 * Real.pi * k ∨
      ψ = Real.pi - Real.arcsin (Δ / κ) + 2 * Real.pi * k := by
  have hr := adler_arcsin_root hκ hΔ
  have key : adlerField Δ κ ψ = 0 ↔ Real.sin (Real.arcsin (Δ / κ)) = Real.sin ψ := by
    unfold adlerField at hr ⊢
    constructor
    · intro h
      have h' : κ * Real.sin ψ = κ * Real.sin (Real.arcsin (Δ / κ)) := by linarith
      exact (mul_left_cancel₀ hκ.ne' h').symm
    · intro h
      rw [← h]
      exact hr
  rw [key, Real.sin_eq_sin_iff]
  constructor
  · rintro ⟨k, h | h⟩
    · exact ⟨k, Or.inl (by rw [h]; ring)⟩
    · exact ⟨k, Or.inr (by rw [h]; ring)⟩
  · rintro ⟨k, h | h⟩
    · exact ⟨k, Or.inl (by rw [h]; ring)⟩
    · exact ⟨k, Or.inr (by rw [h]; ring)⟩

/-- The law stays within `κ` of the detuning: `Δ − κ ≤ ψ̇ ≤ Δ + κ` (`κ ≥ 0`). -/
theorem adlerField_bounds (Δ κ ψ : ℝ) (hκ : 0 ≤ κ) : Δ - κ ≤ adlerField Δ κ ψ ∧ adlerField Δ κ ψ ≤ Δ + κ := by
  unfold adlerField
  have h1 := Real.neg_one_le_sin ψ
  have h2 := Real.sin_le_one ψ
  constructor <;> nlinarith

/-- **OUTSIDE THE RANGE THE PHASE SLIPS.** For `0 ≤ κ < |Δ|`: at every phase `ψ̇` has the sign of `Δ` and
`|ψ̇| ≥ |Δ| − κ > 0`, so a solution on `[0, ∞)` advances by at least `(|Δ| − κ) t` (and at most `(|Δ| + κ) t`) in
time `t`: it never locks. -/
theorem adler_slips {Δ κ : ℝ} (hκ : 0 ≤ κ) (hΔ : κ < |Δ|) {ψ : ℝ → ℝ}
    (hψ : ∀ t, 0 ≤ t → HasDerivWithinAt ψ (adlerField Δ κ (ψ t)) (Set.Ici 0) t) :
    (∀ x, 0 < Δ * adlerField Δ κ x ∧ |Δ| - κ ≤ |adlerField Δ κ x|) ∧
      ∀ t, 0 ≤ t → (|Δ| - κ) * t ≤ |ψ t - ψ 0| ∧ |ψ t - ψ 0| ≤ (|Δ| + κ) * t := by
  have hpt : ∀ x, 0 < Δ * adlerField Δ κ x ∧ |Δ| - κ ≤ |adlerField Δ κ x| := by
    intro x
    obtain ⟨hl, hu⟩ := adlerField_bounds Δ κ x hκ
    rcases le_or_gt 0 Δ with h | h
    · rw [abs_of_nonneg h] at hΔ ⊢
      have hpos : 0 < adlerField Δ κ x := by linarith
      exact ⟨mul_pos (by linarith) hpos, by rw [abs_of_pos hpos]; linarith⟩
    · rw [abs_of_neg h] at hΔ ⊢
      have hneg : adlerField Δ κ x < 0 := by linarith
      exact ⟨mul_pos_of_neg_of_neg h hneg, by rw [abs_of_neg hneg]; linarith⟩
  refine ⟨hpt, fun t ht => ?_⟩
  have hcont : ContinuousOn ψ (Set.Ici 0) := fun x hx => (hψ x hx).continuousWithinAt
  have hder : ∀ x ∈ interior (Set.Ici (0 : ℝ)), HasDerivAt ψ (adlerField Δ κ (ψ x)) x := by
    rw [interior_Ici]
    intro x hx
    exact (hψ x (le_of_lt hx)).hasDerivAt (Ici_mem_nhds hx)
  have hdiff : DifferentiableOn ℝ ψ (interior (Set.Ici 0)) := fun x hx =>
    (hder x hx).differentiableAt.differentiableWithinAt
  have hlow := (convex_Ici (0 : ℝ)).mul_sub_le_image_sub_of_le_deriv hcont hdiff (C := Δ - κ)
    (fun x hx => by rw [(hder x hx).deriv]; exact (adlerField_bounds Δ κ _ hκ).1) 0 Set.self_mem_Ici t ht ht
  have hupp := (convex_Ici (0 : ℝ)).image_sub_le_mul_sub_of_deriv_le hcont hdiff (C := Δ + κ)
    (fun x hx => by rw [(hder x hx).deriv]; exact (adlerField_bounds Δ κ _ hκ).2) 0 Set.self_mem_Ici t ht ht
  rw [sub_zero] at hlow hupp
  rcases le_or_gt 0 Δ with h | h
  · rw [abs_of_nonneg h] at hΔ ⊢
    rw [abs_of_nonneg (by nlinarith)]
    constructor <;> linarith
  · rw [abs_of_neg h] at hΔ ⊢
    rw [abs_of_nonpos (by nlinarith)]
    constructor <;> linarith

/-- **A LOCK HOLDS.** A solution of Adler's law on `[0, ∞)` started at a rest point stays there (Gronwall:
`|ψ̇ − 0| = κ |sin ψ − sin ψ*| ≤ κ |ψ − ψ*|`). -/
theorem adler_lock_holds {Δ κ ψs : ℝ} (hκ : 0 ≤ κ) (hroot : adlerField Δ κ ψs = 0) {ψ : ℝ → ℝ} (h0 : ψ 0 = ψs)
    (hψ : ∀ t, 0 ≤ t → HasDerivWithinAt ψ (adlerField Δ κ (ψ t)) (Set.Ici 0) t) :
    ∀ t, 0 ≤ t → ψ t = ψs := by
  intro T hT
  have hcont : ContinuousOn (fun t => ψ t - ψs) (Set.Icc 0 T) := fun τ hτ =>
    (((hψ τ hτ.1).continuousWithinAt).mono Set.Icc_subset_Ici_self).sub continuousWithinAt_const
  have hder : ∀ τ ∈ Set.Ico (0 : ℝ) T,
      HasDerivWithinAt (fun t => ψ t - ψs) (adlerField Δ κ (ψ τ)) (Set.Ici τ) τ :=
    fun τ hτ => ((hψ τ hτ.1).mono (Set.Ici_subset_Ici.mpr hτ.1)).sub_const ψs
  have hbound : ∀ τ ∈ Set.Ico (0 : ℝ) T, ‖adlerField Δ κ (ψ τ)‖ ≤ κ * ‖ψ τ - ψs‖ + 0 := by
    intro τ _
    have e : adlerField Δ κ (ψ τ) = -κ * (Real.sin (ψ τ) - Real.sin ψs) := by
      unfold adlerField at hroot ⊢
      linear_combination hroot
    rw [e, add_zero, Real.norm_eq_abs, Real.norm_eq_abs, abs_mul, abs_neg, abs_of_nonneg hκ]
    exact mul_le_mul_of_nonneg_left (Real.abs_sin_sub_sin_le _ _) hκ
  have hstart : ‖ψ 0 - ψs‖ ≤ 0 := by rw [h0, sub_self, norm_zero]
  have hG := norm_le_gronwallBound_of_norm_deriv_right_le hcont hder hstart hbound T ⟨hT, le_rfl⟩
  rw [gronwallBound_ε0_δ0] at hG
  have h := norm_le_zero_iff.mp hG
  linarith

/-! ### The beat: outside the range the phase slips one turn every `2π/√(Δ² − κ²)` -/

/-- The half-angle primitive of `1/(Δ − κ sin ψ)` on `(−π, π)`: `(2/ν) arctan((Δ tan(ψ/2) − κ)/ν)`,
`ν = √(Δ² − κ²)`. -/
noncomputable def beatPrimitive (Δ κ ψ : ℝ) : ℝ :=
  2 / Real.sqrt (Δ ^ 2 - κ ^ 2) * Real.arctan ((Δ * Real.tan (ψ / 2) - κ) / Real.sqrt (Δ ^ 2 - κ ^ 2))

/-- The algebra behind the primitive (half-angle variables `sn = sin(ψ/2)`, `c = cos(ψ/2)`). -/
theorem beat_algebra {Δ κ ν sn c : ℝ} (hc : c ≠ 0) (hν : 0 < ν) (hΔ : Δ ≠ 0) (hpyth : sn ^ 2 + c ^ 2 = 1)
    (hν2 : ν ^ 2 = Δ ^ 2 - κ ^ 2) :
    2 / ν * (1 / (1 + ((Δ * (sn / c) - κ) / ν) ^ 2) * (Δ * (1 / c ^ 2 * (1 / 2)) / ν))
      = 1 / (Δ - κ * (2 * sn * c)) := by
  have key : ν ^ 2 * c ^ 2 + (Δ * sn - κ * c) ^ 2 = Δ * (Δ - κ * (2 * sn * c)) := by
    rw [hν2]
    linear_combination Δ ^ 2 * hpyth
  have hpos : 0 < ν ^ 2 * c ^ 2 + (Δ * sn - κ * c) ^ 2 := by positivity
  have h1 : 1 + ((Δ * (sn / c) - κ) / ν) ^ 2 = (ν ^ 2 * c ^ 2 + (Δ * sn - κ * c) ^ 2) / (ν ^ 2 * c ^ 2) := by
    field_simp
  rw [h1, key]
  field_simp

/-- On `(−π, π)` the primitive has derivative `1/(Δ − κ sin ψ)` (`0 ≤ κ < Δ`). -/
theorem beatPrimitive_hasDerivAt {Δ κ ψ : ℝ} (hκ : 0 ≤ κ) (hΔ : κ < Δ) (hψ : ψ ∈ Set.Ioo (-Real.pi) Real.pi) :
    HasDerivAt (beatPrimitive Δ κ) (1 / adlerField Δ κ ψ) ψ := by
  have hD : 0 < Δ ^ 2 - κ ^ 2 := by nlinarith
  have hν2 : Real.sqrt (Δ ^ 2 - κ ^ 2) ^ 2 = Δ ^ 2 - κ ^ 2 := Real.sq_sqrt hD.le
  have hνpos : 0 < Real.sqrt (Δ ^ 2 - κ ^ 2) := Real.sqrt_pos.mpr hD
  have hΔpos : 0 < Δ := by linarith
  have hhalf : ψ / 2 ∈ Set.Ioo (-(Real.pi / 2)) (Real.pi / 2) := ⟨by linarith [hψ.1], by linarith [hψ.2]⟩
  have hc : 0 < Real.cos (ψ / 2) := Real.cos_pos_of_mem_Ioo hhalf
  have h1 : HasDerivAt (fun ψ => Real.tan (ψ / 2)) (1 / Real.cos (ψ / 2) ^ 2 * (1 / 2)) ψ := by
    have h := (Real.hasDerivAt_tan hc.ne').comp ψ ((hasDerivAt_id' ψ).div_const 2)
    exact h
  have h2 := ((((h1.const_mul Δ).sub_const κ).div_const (Real.sqrt (Δ ^ 2 - κ ^ 2))).arctan).const_mul
    (2 / Real.sqrt (Δ ^ 2 - κ ^ 2))
  have hsin : Real.sin ψ = 2 * Real.sin (ψ / 2) * Real.cos (ψ / 2) := by
    rw [← Real.sin_two_mul]
    ring_nf
  have hden : 0 < adlerField Δ κ ψ := by
    unfold adlerField
    nlinarith [Real.sin_le_one ψ]
  unfold beatPrimitive
  refine h2.congr_deriv ?_
  unfold adlerField at hden ⊢
  rw [Real.tan_eq_sin_div_cos, hsin]
  rw [hsin] at hden
  exact beat_algebra hc.ne' hνpos hΔpos.ne' (Real.sin_sq_add_cos_sq _) hν2

/-- As `ψ → π⁻` the primitive tends to `π/√(Δ² − κ²)`. -/
theorem beatPrimitive_tendsto_right {Δ κ : ℝ} (hκ : 0 ≤ κ) (hΔ : κ < Δ) :
    Tendsto (beatPrimitive Δ κ) (𝓝[<] Real.pi) (𝓝 (Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2))) := by
  have hνpos : 0 < Real.sqrt (Δ ^ 2 - κ ^ 2) := Real.sqrt_pos.mpr (by nlinarith)
  have hΔpos : 0 < Δ := by linarith
  have h1 : Tendsto (fun ψ : ℝ => ψ / 2) (𝓝[<] Real.pi) (𝓝[<] (Real.pi / 2)) := by
    apply tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within
    · exact ((continuous_id.div_const 2).tendsto Real.pi).mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with ψ hψ
      exact (by linarith [Set.mem_Iio.mp hψ] : ψ / 2 < Real.pi / 2)
  have h2 : Tendsto (fun ψ : ℝ => Real.tan (ψ / 2)) (𝓝[<] Real.pi) atTop := Real.tendsto_tan_pi_div_two.comp h1
  have h3 : Tendsto (fun ψ : ℝ => (Δ * Real.tan (ψ / 2) - κ) / Real.sqrt (Δ ^ 2 - κ ^ 2)) (𝓝[<] Real.pi)
      atTop := by
    have h := (tendsto_atTop_add_const_right _ (-κ) (h2.const_mul_atTop hΔpos)).atTop_div_const hνpos
    refine h.congr (fun ψ => ?_)
    ring
  have h4 : Tendsto (fun ψ => Real.arctan ((Δ * Real.tan (ψ / 2) - κ) / Real.sqrt (Δ ^ 2 - κ ^ 2)))
      (𝓝[<] Real.pi) (𝓝 (Real.pi / 2)) := by
    have h := (Real.tendsto_arctan_atTop.mono_right nhdsWithin_le_nhds).comp h3
    exact h
  have h5 := h4.const_mul (2 / Real.sqrt (Δ ^ 2 - κ ^ 2))
  unfold beatPrimitive
  convert h5 using 2
  field_simp

/-- As `ψ → −π⁺` the primitive tends to `−π/√(Δ² − κ²)`. -/
theorem beatPrimitive_tendsto_left {Δ κ : ℝ} (hκ : 0 ≤ κ) (hΔ : κ < Δ) :
    Tendsto (beatPrimitive Δ κ) (𝓝[>] (-Real.pi)) (𝓝 (-(Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2)))) := by
  have hνpos : 0 < Real.sqrt (Δ ^ 2 - κ ^ 2) := Real.sqrt_pos.mpr (by nlinarith)
  have hΔpos : 0 < Δ := by linarith
  have h1 : Tendsto (fun ψ : ℝ => ψ / 2) (𝓝[>] (-Real.pi)) (𝓝[>] (-(Real.pi / 2))) := by
    apply tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within
    · have h := ((continuous_id.div_const 2).tendsto (-Real.pi)).mono_left
        (nhdsWithin_le_nhds (s := Set.Ioi (-Real.pi)))
      rw [show (id (-Real.pi) / 2 : ℝ) = -(Real.pi / 2) by simp [neg_div]] at h
      exact h
    · filter_upwards [self_mem_nhdsWithin] with ψ hψ
      exact (by linarith [Set.mem_Ioi.mp hψ] : -(Real.pi / 2) < ψ / 2)
  have h2 : Tendsto (fun ψ : ℝ => Real.tan (ψ / 2)) (𝓝[>] (-Real.pi)) atBot :=
    Real.tendsto_tan_neg_pi_div_two.comp h1
  have h3 : Tendsto (fun ψ : ℝ => (Δ * Real.tan (ψ / 2) - κ) / Real.sqrt (Δ ^ 2 - κ ^ 2)) (𝓝[>] (-Real.pi))
      atBot := by
    have h := (tendsto_atBot_add_const_right _ (-κ) (h2.const_mul_atBot hΔpos)).atBot_div_const hνpos
    refine h.congr (fun ψ => ?_)
    ring
  have h4 : Tendsto (fun ψ => Real.arctan ((Δ * Real.tan (ψ / 2) - κ) / Real.sqrt (Δ ^ 2 - κ ^ 2)))
      (𝓝[>] (-Real.pi)) (𝓝 (-(Real.pi / 2))) := by
    have h := (Real.tendsto_arctan_atBot.mono_right nhdsWithin_le_nhds).comp h3
    exact h
  have h5 := h4.const_mul (2 / Real.sqrt (Δ ^ 2 - κ ^ 2))
  unfold beatPrimitive
  convert h5 using 2
  field_simp

/-- **THE SLIP INTEGRAL.** For `0 ≤ κ < Δ`: `∫_{−π}^{π} dψ/(Δ − κ sin ψ) = 2π/√(Δ² − κ²)`. -/
theorem beat_integral {Δ κ : ℝ} (hκ : 0 ≤ κ) (hΔ : κ < Δ) :
    ∫ ψ in -Real.pi..Real.pi, 1 / adlerField Δ κ ψ = 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2) := by
  have hcont : Continuous (fun ψ => 1 / adlerField Δ κ ψ) := by
    unfold adlerField
    exact continuous_const.div (continuous_const.sub (continuous_const.mul Real.continuous_sin))
      (fun ψ => (by nlinarith [Real.sin_le_one ψ] : 0 < Δ - κ * Real.sin ψ).ne')
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt_of_tendsto (by linarith [Real.pi_pos] : -Real.pi < Real.pi)
    (fun ψ hψ => beatPrimitive_hasDerivAt hκ hΔ hψ) (hcont.intervalIntegrable _ _)
    (beatPrimitive_tendsto_left hκ hΔ) (beatPrimitive_tendsto_right hκ hΔ)]
  ring

/-- **THE BEAT (positive detuning).** For `0 ≤ κ < Δ`, every solution of Adler's law on `[0, ∞)` advances by exactly
one turn every `2π/√(Δ² − κ²)`. -/
theorem adler_beat_pos {Δ κ : ℝ} (hκ : 0 ≤ κ) (hΔ : κ < Δ) {ψ : ℝ → ℝ}
    (hψ : ∀ t, 0 ≤ t → HasDerivWithinAt ψ (adlerField Δ κ (ψ t)) (Set.Ici 0) t) {t : ℝ} (ht : 0 ≤ t) :
    ψ (t + 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2)) = ψ t + 2 * Real.pi := by
  have hpos : ∀ x, 0 < adlerField Δ κ x := fun x => by
    unfold adlerField
    nlinarith [Real.sin_le_one x, Real.neg_one_le_sin x]
  have hcont : Continuous (fun x => 1 / adlerField Δ κ x) := by
    unfold adlerField
    exact continuous_const.div (continuous_const.sub (continuous_const.mul Real.continuous_sin))
      (fun x => (by nlinarith [Real.sin_le_one x] : 0 < Δ - κ * Real.sin x).ne')
  have hΦ : ∀ x, HasDerivAt (fun u => ∫ y in (0 : ℝ)..u, 1 / adlerField Δ κ y) (1 / adlerField Δ κ x) x :=
    fun x => (hcont.integral_hasStrictDerivAt 0 x).hasDerivAt
  have hΦc : Continuous (fun u => ∫ y in (0 : ℝ)..u, 1 / adlerField Δ κ y) :=
    continuous_iff_continuousAt.2 fun x => (hΦ x).continuousAt
  have hmono : StrictMono (fun u => ∫ y in (0 : ℝ)..u, 1 / adlerField Δ κ y) :=
    strictMono_of_deriv_pos (fun x => by rw [(hΦ x).deriv]; exact one_div_pos.mpr (hpos x))
  have hper : ∀ x, (∫ y in (0 : ℝ)..(x + 2 * Real.pi), 1 / adlerField Δ κ y)
      = (∫ y in (0 : ℝ)..x, 1 / adlerField Δ κ y) + 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2) := by
    intro x
    have hP : Function.Periodic (fun y => 1 / adlerField Δ κ y) (2 * Real.pi) := fun y => by
      simp only [adlerField, Real.sin_add_two_pi]
    have h1 := intervalIntegral.integral_interval_sub_left
      (hcont.intervalIntegrable (μ := MeasureTheory.volume) 0 (x + 2 * Real.pi))
      (hcont.intervalIntegrable (μ := MeasureTheory.volume) 0 x)
    have h2 := hP.intervalIntegral_add_eq x (-Real.pi)
    rw [show -Real.pi + 2 * Real.pi = Real.pi by ring, beat_integral hκ hΔ] at h2
    linarith
  have hclock : ∀ T, 0 ≤ T → (∫ y in (0 : ℝ)..ψ T, 1 / adlerField Δ κ y)
      = (∫ y in (0 : ℝ)..ψ 0, 1 / adlerField Δ κ y) + T := by
    intro T hT
    have hd : ∀ τ ∈ Set.Ico (0 : ℝ) T, HasDerivWithinAt
        (fun τ => (∫ y in (0 : ℝ)..ψ τ, 1 / adlerField Δ κ y) - τ) 0 (Set.Ici τ) τ := by
      intro τ hτ
      have h1 := (hΦ (ψ τ)).comp_hasDerivWithinAt τ ((hψ τ hτ.1).mono (Set.Ici_subset_Ici.mpr hτ.1))
      have h2 := h1.sub (hasDerivWithinAt_id τ (Set.Ici τ))
      convert h2 using 1
      rw [one_div_mul_cancel (hpos (ψ τ)).ne', sub_self]
    have hc : ContinuousOn (fun τ => (∫ y in (0 : ℝ)..ψ τ, 1 / adlerField Δ κ y) - τ) (Set.Icc 0 T) :=
      (hΦc.comp_continuousOn (solution_continuousOn hψ T)).sub continuousOn_id
    have h := constant_of_has_deriv_right_zero hc hd T ⟨hT, le_rfl⟩
    simp only [sub_zero] at h
    linarith
  have hT0 : 0 ≤ 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2) := by positivity
  apply hmono.injective
  show (∫ y in (0 : ℝ)..ψ (t + 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2)), 1 / adlerField Δ κ y)
    = ∫ y in (0 : ℝ)..(ψ t + 2 * Real.pi), 1 / adlerField Δ κ y
  rw [hclock _ (by linarith), hper, hclock t ht]
  ring

/-- **THE BEAT.** For `0 ≤ κ < |Δ|`, every solution of Adler's law on `[0, ∞)` slips by exactly one turn, in the
direction of `Δ`, every `2π/√(Δ² − κ²)`: the beat frequency is `√(Δ² − κ²)`. -/
theorem adler_beat {Δ κ : ℝ} (hκ : 0 ≤ κ) (hΔ : κ < |Δ|) {ψ : ℝ → ℝ}
    (hψ : ∀ t, 0 ≤ t → HasDerivWithinAt ψ (adlerField Δ κ (ψ t)) (Set.Ici 0) t) {t : ℝ} (ht : 0 ≤ t) :
    (0 < Δ → ψ (t + 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2)) = ψ t + 2 * Real.pi) ∧
      (Δ < 0 → ψ (t + 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2)) = ψ t - 2 * Real.pi) := by
  refine ⟨fun h => ?_, fun h => ?_⟩
  · rw [abs_of_pos h] at hΔ
    exact adler_beat_pos hκ hΔ hψ ht
  · rw [abs_of_neg h] at hΔ
    have hχ : ∀ t, 0 ≤ t → HasDerivWithinAt (fun t => -ψ t) (adlerField (-Δ) κ (-ψ t)) (Set.Ici 0) t := by
      intro t ht
      have h1 := (hψ t ht).neg
      convert h1 using 1
      simp only [adlerField, Real.sin_neg]
      ring
    have h2 := adler_beat_pos hκ hΔ hχ ht
    rw [neg_sq] at h2
    linarith

/-! ## Part E — the pacemaker turns the phase bells (the per-onset tick as physics) -/

/-- The pacemaker's onsets: `t_k = t₀ + kT`, one per cycle of period `T`. -/
def onsetTime (t₀ T : ℝ) (k : ℕ) : ℝ := t₀ + k * T

/-- **THE TURN PER ONSET.** A unit on its cycle (Part A), whose frequency in the reference frame is `δ = ω − cρ`,
sampled at the pacemaker's onsets: its phase advances by exactly `δ T` from onset `k` to onset `k + 1`, and its
Cartesian coordinate is multiplied by exactly `e^{iδT}`, the phase bells' per-onset turn. -/
theorem turn_per_onset (ω c ρ φ₀ t₀ T : ℝ) (k : ℕ) :
    ((ω - c * ρ) * onsetTime t₀ T (k + 1) + φ₀) - ((ω - c * ρ) * onsetTime t₀ T k + φ₀) = (ω - c * ρ) * T ∧
      cart (cycleOsc ω c ρ φ₀ (onsetTime t₀ T (k + 1)))
        = exp ((((ω - c * ρ) * T : ℝ) : ℂ) * I) * cart (cycleOsc ω c ρ φ₀ (onsetTime t₀ T k)) := by
  constructor
  · unfold onsetTime
    push_cast
    ring
  · rw [cart_cycleOsc, cart_cycleOsc, mul_left_comm, ← Complex.exp_add]
    congr 2
    unfold onsetTime
    push_cast
    ring

/-- **THE DESIGNED TURNS, FROM THE PERIOD.** A bell whose frequency in the reference frame is `δ = θ/T` has, at the
`k`-th onset, turned by exactly `kθ`: `w(t_k) = e^{ikθ} w(t₀)`. -/
theorem bell_at_onsets {ω c ρ T θ : ℝ} (hT : T ≠ 0) (hδ : ω - c * ρ = θ / T) (φ₀ t₀ : ℝ) (k : ℕ) :
    cart (cycleOsc ω c ρ φ₀ (onsetTime t₀ T k))
      = exp ((((k : ℝ) * θ : ℝ) : ℂ) * I) * cart (cycleOsc ω c ρ φ₀ t₀) := by
  have hreal : (ω - c * ρ) * onsetTime t₀ T k + φ₀ = (k : ℝ) * θ + ((ω - c * ρ) * t₀ + φ₀) := by
    unfold onsetTime
    rw [hδ]
    field_simp
    ring
  rw [cart_cycleOsc, cart_cycleOsc, hreal, mul_left_comm, ← Complex.exp_add]
  congr 2
  push_cast
  ring

/-- **THE ORGANISM'S LADDER.** Detunings `δ_b = θ_b / T` with `θ_b = 3π/(4·3^b)` (DESIGN 11.198 (b)) make band `b` turn
by exactly `kθ_b` at the `k`-th onset. -/
theorem ladder_from_period {ω c ρ T : ℝ} (hT : T ≠ 0) (b : ℕ)
    (hδ : ω - c * ρ = 3 * Real.pi / (4 * 3 ^ b) / T) (φ₀ t₀ : ℝ) (k : ℕ) :
    cart (cycleOsc ω c ρ φ₀ (onsetTime t₀ T k))
      = exp ((((k : ℝ) * (3 * Real.pi / (4 * 3 ^ b)) : ℝ) : ℂ) * I) * cart (cycleOsc ω c ρ φ₀ t₀) :=
  bell_at_onsets hT hδ φ₀ t₀ k

/-- A struck bell between strikes in the reference frame, `z(t) = z₀ e^{(−r + iδ)(t − t₀)}` (PhaseClock's `bell`). -/
noncomputable def bellCurve (r δ t₀ : ℝ) (z₀ : ℂ) (t : ℝ) : ℂ :=
  z₀ * exp ((((-r : ℝ) : ℂ) + (δ : ℂ) * I) * ((t - t₀ : ℝ) : ℂ))

/-- **THE STRUCK BELL IS A UNIT OF THE SPINE FLOW.** It follows the one-site canonical flow with `K = 0`, the linear
Landau gain `(μ, g, s) = (−r, 0, 0)`, frequency `δ` and `c = 0`. -/
theorem bell_is_flow (r δ t₀ : ℝ) (z₀ : ℂ) (t : ℝ) :
    HasDerivAt (bellCurve r δ t₀ z₀)
      (slCanonFlow zeroC (fun _ => δ) (fun _ => 0) (fun _ => -r) (fun _ => 0) (fun _ => 0)
        (fun _ : Fin 1 => ofCart (bellCurve r δ t₀ z₀ t)) 0) t := by
  rw [slCanonFlow_isolated zeroC _ _ _ _ _ _ 0 (fun _ => rfl)]
  simp only [cart_ofCart, landauGain, Complex.real_smul]
  have h1 : HasDerivAt (fun τ : ℝ => (((τ - t₀ : ℝ)) : ℂ)) ((1 : ℝ) : ℂ) t :=
    ((hasDerivAt_id' t).sub_const t₀).ofReal_comp
  have h2 := ((h1.const_mul (((-r : ℝ) : ℂ) + (δ : ℂ) * I)).cexp).const_mul z₀
  unfold bellCurve
  convert h2 using 1
  push_cast
  ring

/-- **THE STRUCK BELL AT THE ONSETS.** Sampled at the pacemaker's onsets, the bell is
`z(t_k) = (e^{−rT})^k e^{ik δT} z₀`: decayed by a real factor and turned by exactly `k δT` (PhaseBellSeparation's
`phaseRow Λ θ k z₀` with `Λ = e^{−rkT}`, `θ = δT`). -/
theorem bell_onsets (r δ t₀ T : ℝ) (z₀ : ℂ) (k : ℕ) :
    bellCurve r δ t₀ z₀ (onsetTime t₀ T k)
      = ((Real.exp (-(r * T)) ^ k : ℝ) : ℂ) * exp ((((k : ℝ) * (δ * T) : ℝ) : ℂ) * I) * z₀ := by
  unfold bellCurve onsetTime
  rw [show t₀ + (k : ℝ) * T - t₀ = (k : ℝ) * T by ring, ← Real.exp_nat_mul, Complex.ofReal_exp,
    ← Complex.exp_add, mul_comm z₀]
  congr 2
  push_cast
  ring

/-- **A PERIOD ERROR SCALES EVERY TURN ALIKE.** A pacemaker meant to have period `T > 0` that runs with period
`T' > 0` (frequency error `ε = 2π/T' − 2π/T`) turns a bell of detuning `δ` by `δT'` per onset instead of `δT`:
exactly `δT' − δT = −δ ε T T'/(2π) = −δ ε T²/(2π) + δ ε² T² T'/(4π²)`, and `δT' = (T'/T)(δT)`: every band's turn is
multiplied by the same factor `T'/T`, so the ladder's ratios are kept. -/
theorem turn_drift {δ T T' ε : ℝ} (hT : 0 < T) (hT' : 0 < T') (hε : ε = 2 * Real.pi / T' - 2 * Real.pi / T) :
    δ * T' - δ * T = -(δ * ε * T * T') / (2 * Real.pi) ∧
      δ * T' - δ * T = -(δ * ε * T ^ 2) / (2 * Real.pi) + δ * ε ^ 2 * T ^ 2 * T' / (4 * Real.pi ^ 2) ∧
      δ * T' = T' / T * (δ * T) := by
  have hπ : Real.pi ≠ 0 := Real.pi_ne_zero
  have hT0 : T ≠ 0 := hT.ne'
  have hT0' : T' ≠ 0 := hT'.ne'
  subst hε
  refine ⟨?_, ?_, ?_⟩
  · field_simp
    ring
  · field_simp
    ring
  · field_simp

/-- **LOCKED, THE ONSETS KEEP THE DRIVE'S PERIOD.** Let the pacemaker's phase be `Ω t + ψ(t)`, `ψ` its phase relative
to a drive of frequency `Ω > 0`, following Adler's law from the lock `ψ* = arcsin(Δ/κ)` (`κ > 0`, `|Δ| ≤ κ`). Then the
phase advances by exactly `2π` over every drive period `2π/Ω`, whatever the pacemaker's own detuning `Δ` in the range:
the onsets come every `2π/Ω`, and a bell of detuning `δ` turns by `2πδ/Ω` per onset (`turn_per_onset`). -/
theorem locked_onsets {Δ κ Ω : ℝ} (hκ : 0 < κ) (hΔ : |Δ| ≤ κ) (hΩ : 0 < Ω) {ψ : ℝ → ℝ}
    (h0 : ψ 0 = Real.arcsin (Δ / κ))
    (hψ : ∀ t, 0 ≤ t → HasDerivWithinAt ψ (adlerField Δ κ (ψ t)) (Set.Ici 0) t) {t : ℝ} (ht : 0 ≤ t) :
    Ω * (t + 2 * Real.pi / Ω) + ψ (t + 2 * Real.pi / Ω) = (Ω * t + ψ t) + 2 * Real.pi := by
  have hlock := adler_lock_holds hκ.le (adler_arcsin_root hκ hΔ) h0 hψ
  have hT : 0 ≤ 2 * Real.pi / Ω := div_nonneg Real.two_pi_pos.le hΩ.le
  rw [hlock t ht, hlock _ (add_nonneg ht hT)]
  field_simp
  ring

/-- **UNLOCKED, THE PACEMAKER ERRS BY `±√(Δ² − κ²)`.** Outside the range (`0 ≤ κ < |Δ|`) the pacemaker's phase
`Ω t + ψ(t)` advances over every beat period `T_b = 2π/ν` (`ν = √(Δ² − κ²)`) by exactly `(Ω + ν) T_b` for `Δ > 0` and
`(Ω − ν) T_b` for `Δ < 0`: its mean frequency errs from the drive's by `ε = ±ν`, the error `turn_drift` turns into
every bell's turn. -/
theorem unlocked_mean_frequency {Δ κ Ω : ℝ} (hκ : 0 ≤ κ) (hΔ : κ < |Δ|) {ψ : ℝ → ℝ}
    (hψ : ∀ t, 0 ≤ t → HasDerivWithinAt ψ (adlerField Δ κ (ψ t)) (Set.Ici 0) t) {t : ℝ} (ht : 0 ≤ t) :
    (0 < Δ → (Ω * (t + 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2)) + ψ (t + 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2)))
        - (Ω * t + ψ t) = (Ω + Real.sqrt (Δ ^ 2 - κ ^ 2)) * (2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2))) ∧
      (Δ < 0 → (Ω * (t + 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2)) + ψ (t + 2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2)))
        - (Ω * t + ψ t) = (Ω - Real.sqrt (Δ ^ 2 - κ ^ 2)) * (2 * Real.pi / Real.sqrt (Δ ^ 2 - κ ^ 2))) := by
  have hνpos : 0 < Real.sqrt (Δ ^ 2 - κ ^ 2) := by
    apply Real.sqrt_pos.mpr
    nlinarith [abs_nonneg Δ, sq_abs Δ]
  have hν0 : Real.sqrt (Δ ^ 2 - κ ^ 2) ≠ 0 := hνpos.ne'
  obtain ⟨hp, hn⟩ := adler_beat hκ hΔ hψ ht
  refine ⟨fun h => ?_, fun h => ?_⟩
  · rw [hp h]
    field_simp
    ring
  · rw [hn h]
    field_simp
    ring


/-! ## Bridge to LatchWindow: the same two roots (integration, 2026-11-07) -/

/-- `rhoPlus` IS LatchWindow's `rootPlus` (`disc μ g s = g² + 4μs`): the same root, by definition. -/
theorem rhoPlus_eq_rootPlus (μ g s : ℝ) : rhoPlus μ g s = Foundation.Rung0.LatchWindow.rootPlus μ g s := rfl

/-- `rhoMinus` IS LatchWindow's `rootMinus`. -/
theorem rhoMinus_eq_rootMinus (μ g s : ℝ) : rhoMinus μ g s = Foundation.Rung0.LatchWindow.rootMinus μ g s := rfl

/-! ## Bounded theorem-graph surface -/

def node_cycle_orbit : NodeMeta :=
  { decl := ``cycle_orbit, rung := 0, kind := .proven, root := .rooted,
    title := "THE CYCLE: for the quintic Stuart-Landau unit (s > 0, g^2 + 4 mu s >= 0, mu > 0 or g > 0) the curve sqrt(rho+) e^{i((omega - c rho+) t + phi0)} is an orbit of the spine's canonical flow slCanonFlow (one site, K = 0): a pacemaker's limit cycle exists",
    paper := "PacemakerCycle.lean; SpineStuartLandau (slCanonFlow, landauGain); docs/LEAN_ATLAS_2026-11-07.md (G12, roadmap step 2)" }

def node_cycle_period_min : NodeMeta :=
  { decl := ``cycle_period_min, rung := 0, kind := .proven, root := .rooted,
    title := "THE PERIOD: the spine cycle of radius sqrt(rho) > 0 is periodic with period 2 pi/|omega - c rho| (cycle_periodic) and no shorter time returns it to its point: the nonisochronicity c shifts the frequency with the amplitude",
    paper := "PacemakerCycle.lean; SpineStuartLandau (slCanonFlow)" }

def node_radial_law_of_flow : NodeMeta :=
  { decl := ``radial_law_of_flow, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING THE RADIAL LAW: along the spine's canonical flow slCanonFlow a site with no input has d/dt a^2 = 2 a^2 (mu + g a^2 - s a^4), whatever omega and c",
    paper := "PacemakerCycle.lean; SpineStuartLandau (slCanonFlow, landauGain)" }

def node_radial_deriv_at_plus : NodeMeta :=
  { decl := ``radial_deriv_at_plus, rung := 0, kind := .proven, root := .rooted,
    title := "THE CYCLE'S RADIAL RATE: the quintic radial law's slope at the cycle rho+ is -2 rho+ sqrt(g^2 + 4 mu s), negative for g^2 + 4 mu s > 0 (cycle_linearly_stable): the cycle is linearly orbitally stable",
    paper := "PacemakerCycle.lean; SpineStuartLandau (landauGain)" }

def node_logistic_solution : NodeMeta :=
  { decl := ``logistic_solution, rung := 0, kind := .proven, root := .rooted,
    title := "THE CUBIC LOGISTIC: for mu, rho0 > 0, rho(t) = mu rho0 e^{2 mu t}/(mu + rho0 (e^{2 mu t} - 1)) starts at rho0, solves rho' = 2 rho (mu - rho), stays positive, and approaches mu as |rho - mu| <= (mu |rho0 - mu|/min(mu, rho0)) e^{-2 mu t}",
    paper := "PacemakerCycle.lean; SpineStuartLandau (landauGain)" }

def node_cubic_attracts : NodeMeta :=
  { decl := ``cubic_attracts, rung := 0, kind := .proven, root := .rooted,
    title := "THE CUBIC CYCLE ATTRACTS EVERY NONZERO START IN THE SPINE FLOW: a cubic site with no input following slCanonFlow from a(0) > 0 has a(t)^2 equal to the logistic (Gronwall uniqueness), |a^2 - mu| <= C e^{-2 mu t}, and a(t) -> sqrt(mu)",
    paper := "PacemakerCycle.lean; SpineStuartLandau (slCanonFlow); docs/LEAN_ATLAS_2026-11-07.md (roadmap item 7a)" }

def node_quintic_bistable : NodeMeta :=
  { decl := ``quintic_bistable, rung := 0, kind := .proven, root := .rooted,
    title := "THE QUINTIC IS BISTABLE: for s, g > 0 and -g^2/(4s) < mu < 0 the radial law vanishes exactly at 0 < rho- < rho+; rest (slope 2 mu < 0) and the cycle (slope -2 rho+ sqrt(g^2 + 4 mu s) < 0) are stable, the barrier rho- (slope +2 rho- sqrt(g^2 + 4 mu s)) unstable",
    paper := "PacemakerCycle.lean; SpineStuartLandau (landauGain); LatchWindow.lean (the same roots)" }

def node_quintic_fold : NodeMeta :=
  { decl := ``quintic_fold, rung := 0, kind := .proven, root := .rooted,
    title := "THE FOLD: at mu = -g^2/(4s) the barrier and the cycle meet at g/(2s) and the gain is -s (rho - g/(2s))^2; below it the gain is negative everywhere: only rest (below_fold_rests: every start decays)",
    paper := "PacemakerCycle.lean; SpineStuartLandau (landauGain); DESIGN 11.40-11.45 (the adaptation fold)" }

def node_radial_attracts_plus : NodeMeta :=
  { decl := ``radial_attracts_plus, rung := 0, kind := .proven, root := .rooted,
    title := "ABOVE THE BARRIER THE UNIT RINGS AT rho+: every solution of the quintic radial law (s > 0, g^2 + 4 mu s > 0, rho+ > 0) from rho(0) > max(0, rho-) obeys |rho - rho+| <= |rho(0) - rho+| e^{-ct}, c = 2s m (m - rho-), m = min(rho(0), rho+)",
    paper := "PacemakerCycle.lean; SpineStuartLandau (landauGain)" }

def node_quintic_hysteresis : NodeMeta :=
  { decl := ``quintic_hysteresis, rung := 0, kind := .proven, root := .rooted,
    title := "THE HYSTERESIS IN THE SPINE FLOW: in the window -g^2/(4s) < mu < 0 a quintic site with no input following slCanonFlow and started above the barrier rho- rings on, with no drive, to amplitude sqrt(rho+); started below it, it rests (amplitude -> 0)",
    paper := "PacemakerCycle.lean; SpineStuartLandau (slCanonFlow); DESIGN 11.40-11.45; roadmap step 2" }

def node_adler_locks_iff : NodeMeta :=
  { decl := ``adler_locks_iff, rung := 0, kind := .proven, root := .unrooted,
    title := "THE LOCKING RANGE: Adler's law psi' = Delta - kappa sin psi (kappa > 0) for the phase of a unit relative to a periodic drive has a lock (a rest point) iff |Delta| <= kappa",
    paper := "PacemakerCycle.lean; AdlerRelaxation.lean (no detuning); docs/LEAN_ATLAS_2026-11-07.md (roadmap item 8)",
    imports := ["Adler's phase reduction of a weakly forced Stuart-Landau unit, psi' = Delta - kappa sin psi (model; not derived from slCanonFlow here)"] }

def node_adler_stable_root : NodeMeta :=
  { decl := ``adler_stable_root, rung := 0, kind := .proven, root := .unrooted,
    title := "THE LOCK IS STABLE, ITS MIRROR UNSTABLE: for |Delta| < kappa the lock psi* = arcsin(Delta/kappa) has slope -kappa cos psi* = -sqrt(kappa^2 - Delta^2) < 0 and pi - psi* has slope +sqrt(kappa^2 - Delta^2) (adler_roots: these are all the locks mod 2 pi)",
    paper := "PacemakerCycle.lean",
    imports := ["Adler's phase reduction of a weakly forced Stuart-Landau unit (model; not derived from slCanonFlow here)"] }

def node_adler_slips : NodeMeta :=
  { decl := ``adler_slips, rung := 0, kind := .proven, root := .unrooted,
    title := "OUTSIDE THE RANGE THE PHASE SLIPS: for 0 <= kappa < |Delta| the phase velocity keeps the sign of Delta with |psi'| >= |Delta| - kappa > 0, so a solution moves by between (|Delta| - kappa) t and (|Delta| + kappa) t: no lock",
    paper := "PacemakerCycle.lean",
    imports := ["Adler's phase reduction of a weakly forced Stuart-Landau unit (model; not derived from slCanonFlow here)"] }

def node_beat_integral : NodeMeta :=
  { decl := ``beat_integral, rung := 0, kind := .proven, root := .mathematics,
    title := "The slip integral: for 0 <= kappa < Delta, the integral of 1/(Delta - kappa sin psi) over (-pi, pi) is 2 pi/sqrt(Delta^2 - kappa^2) (half-angle primitive with improper endpoints)",
    paper := "PacemakerCycle.lean" }

def node_adler_beat : NodeMeta :=
  { decl := ``adler_beat, rung := 0, kind := .proven, root := .unrooted,
    title := "THE BEAT: for 0 <= kappa < |Delta| every solution of Adler's law slips by exactly one turn, in the direction of Delta, every 2 pi/sqrt(Delta^2 - kappa^2): the beat frequency is sqrt(Delta^2 - kappa^2)",
    paper := "PacemakerCycle.lean",
    imports := ["Adler's phase reduction of a weakly forced Stuart-Landau unit (model; not derived from slCanonFlow here)"] }

def node_turn_per_onset : NodeMeta :=
  { decl := ``turn_per_onset, rung := 0, kind := .proven, root := .rooted,
    title := "THE TURN PER ONSET: a unit on its spine cycle, of frequency delta in the reference frame, sampled once per pacemaker period T advances by exactly delta T per onset (its coordinate multiplied by e^{i delta T}): the phase bells' per-onset tick is each bell's detuning times the period",
    paper := "PacemakerCycle.lean; SpineStuartLandau (slCanonFlow); PhaseBellSeparation.lean; DESIGN 11.198",
    imports := ["the phase bells modelled as units on their cycles at reference-frame frequencies delta_b (model; as built the organism turns the phase row by schedule at every onset, organism.py phase_bells, DESIGN 11.198)"] }

def node_ladder_from_period : NodeMeta :=
  { decl := ``ladder_from_period, rung := 0, kind := .proven, root := .rooted,
    title := "THE LADDER FROM THE PERIOD: detunings delta_b = theta_b/T make band b turn by exactly k theta_b at the k-th onset, reproducing the designed turns theta_b = 3 pi/(4 3^b)",
    paper := "PacemakerCycle.lean; PhaseBellSeparation.lean (ladder); DESIGN 11.198 (b)",
    imports := ["receipt: DESIGN 11.198 (b), the phase-row ladder theta_b = 3 pi/(4 3^b), b = 0..5 (FCXP0KB)"] }

def node_bell_is_flow : NodeMeta :=
  { decl := ``bell_is_flow, rung := 0, kind := .proven, root := .spine,
    title := "ROOTING PhaseClock's BELL: the struck bell z0 e^{(-r + i delta)(t - t0)} IS an orbit of the one-site slCanonFlow with linear gain (mu, g, s) = (-r, 0, 0) and c = 0; at the onsets it is (e^{-rT})^k e^{i k delta T} z0 (bell_onsets)",
    paper := "PacemakerCycle.lean; PhaseClock.lean (bell); PhaseBellSeparation.lean (phaseRow); SpineStuartLandau (slCanonFlow)" }

def node_turn_drift : NodeMeta :=
  { decl := ``turn_drift, rung := 0, kind := .proven, root := .mathematics,
    title := "A PERIOD ERROR SCALES EVERY TURN ALIKE: with period T' for T (frequency error eps = 2 pi/T' - 2 pi/T) a bell's per-onset turn changes by exactly -delta eps T T'/(2 pi) = -delta eps T^2/(2 pi) + delta eps^2 T^2 T'/(4 pi^2), every band by the factor T'/T",
    paper := "PacemakerCycle.lean; DESIGN 11.198" }

def node_locked_onsets : NodeMeta :=
  { decl := ``locked_onsets, rung := 0, kind := .proven, root := .unrooted,
    title := "LOCKED, THE ONSETS KEEP THE DRIVE'S PERIOD: a pacemaker following Adler's law from its lock (|Delta| <= kappa) advances exactly 2 pi every drive period 2 pi/Omega, whatever its own detuning in the range",
    paper := "PacemakerCycle.lean; CueTimeWindow.lean (time-scale-free recency); docs/LEAN_ATLAS_2026-11-07.md (roadmap item 8)",
    imports := ["Adler's phase reduction of a weakly forced Stuart-Landau unit (model; not derived from slCanonFlow here)"] }

def node_unlocked_mean_frequency : NodeMeta :=
  { decl := ``unlocked_mean_frequency, rung := 0, kind := .proven, root := .unrooted,
    title := "UNLOCKED, THE PACEMAKER ERRS BY sqrt(Delta^2 - kappa^2): outside the range its phase advances by (Omega +/- sqrt(Delta^2 - kappa^2)) T_b over every beat period T_b = 2 pi/sqrt(Delta^2 - kappa^2): the frequency error turn_drift turns into the bells' turns",
    paper := "PacemakerCycle.lean",
    imports := ["Adler's phase reduction of a weakly forced Stuart-Landau unit (model; not derived from slCanonFlow here)"] }

end Foundation.Rung0.PacemakerCycle
