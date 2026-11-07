/-
Rung 0 (the race under thermal noise; DESIGN 11.206) — HOW OFTEN THERMAL NOISE HANDS THE RACE TO THE WEAKER UNIT, IN
CLOSED FORM. LINEARIZED AT A CONSTANT RACE RATE μ, THE LEAD BETWEEN TWO RACERS IS THE UNSTABLE LINEAR RECURSION
d ← (1 + μΔ) d + δΔ + σ√Δ ξ. ITS LAW IS EXACTLY GAUSSIAN, ITS DECISION RATIO SETTLES ON THE RACE'S OWN TIME SCALE (THE
SIGN IS FIXED EARLY), AND THE PROBABILITY THAT THE WEAKER UNIT LEADS TENDS TO Φ(−(d₀ + δ/μ)·√(2μ)/σ): A SOFT ARGMAX
OVER DRIVES WHOSE TEMPERATURE IS SET BY σ AND μ. AT THE ORGANISM'S NUMBERS A SIBLING RACE AT A 1% DRIVE GAP IS NEARLY A
COIN FLIP: THE WEAKER SIBLING WINS 40.7-41.1% OF RACES, 9.6-15.4% AT A 5% GAP, UNDER 1.2% AT 10% (THEOREMS).

WHY. RaceLead.lean (integrated today) proves the organism's recruitment race picks the largest drive from a fair start
under deterministic or bounded noise. Thermal noise is unbounded, and RaceLead's scope notes that the thermal kick per
step, √(2 TEMP DT) ≈ 0.032, is 7-14 times the per-step advantage of a 1-2% drive gap. The Lean atlas
(docs/LEAN_ATLAS_2026-11-07.md, (c) item c8; (f) item 5) names thin race margins as loss point (C) of the readout, with
no law beyond margin bookkeeping. This file gives the law: the probability that thermal noise hands the race to the
weaker unit, in closed form. Once both racers are lit, the lead d = r₁ − r₂ grows at the race rate μ > 0 (RaceLead's
`race_diff_factor`: the lead feeds itself as winner-take-all), the drive gap δ pushes it, and noise of variance rate σ²
kicks it. The sign of d is fixed early. The weaker unit wins with probability Φ(−(d₀ + δ/μ)·√(2μ)/σ), a soft argmax
over drives whose temperature is set by σ and μ. That gives a lever (the race's temperature) and a test (replay
recorded races with fresh noise).

THE MODEL. One Euler-Maruyama step of size Δ (organism/dynamics.py steps the body this way, DT = 0.01) moves the
linearized lead by d ← a d + c + s ξ with a = 1 + μΔ, c = δΔ (δ = h₁ − h₂, unit 1 the stronger), s = σ√Δ and ξ
independent standard Gaussians: `raceWalk`. Each unit's in-phase amplitude takes thermal noise of standard deviation
√(2 T τ DT) per step (dynamics.py: noise_size = sqrt(2 TEMP DT temperature_scale), in each quadrature), so the lead of
two independent units has variance rate σ² = 4 T τ. QuietBellClosedForm's quiet bell is the drift-free case c = 0; its
`walk`, `V`, `walk_eq` and `walk_hasLaw` are reused: the race is the quiet bell plus the deterministic drift
c ∑_{j<n} aʲ (`raceWalk_eq_walk`). The flip probability at step n is P(dₙ < 0), the chance that the weaker unit leads
then; Φ is Mathlib's `cdf (gaussianReal 0 1)` (`Phi`).

WHAT IS PROVEN (kernel-checked; Mathlib, QuietBellClosedForm and RaceLead's `ownRate`; no new axiom, no sorry):
Part A — the discrete race with drift.
* `raceWalk_eq` (THE n-STEP SOLUTION): for a ≠ 1, dₙ = aⁿ d₀ + c (aⁿ − 1)/(a − 1) + s ∑_{k<n} a^(n−1−k) ξ_k.
* `raceWalk_hasLaw` (THE LAW): with `iIndepFun` standard Gaussian ξ_k, dₙ has law `gaussianReal meanₙ (s² Vₙ)`, where
  meanₙ = aⁿ d₀ + c ∑_{j<n} aʲ (`raceMean`) is aⁿ d₀ + c (aⁿ − 1)/(a − 1) for a ≠ 1 (`raceMean_eq`;
  `raceWalk_hasLaw_closedForm` states both closed forms for a² ≠ 1).
* `flip_prob_eq` (THE FLIP PROBABILITY AT STEP n): for s ≠ 0 and n ≥ 1, P(dₙ < 0) is the standard Gaussian measure of
  Iio (−meanₙ/(|s| √Vₙ)) (`gaussianReal_Iio_eq`: standardization). `flip_prob_eq_Phi`: P(dₙ < 0) = Φ(−ratio n), with
  the decision ratio ratio n = meanₙ/(|s| √Vₙ) (`ratio`).
Part B — the decision ratio and its limit.
* `ratio_tendsto` (THE SIGN IS FIXED EARLY): for a > 1, ratio n → (d₀ + c/(a − 1)) √(a² − 1)/|s| (`limitRatio`).
  `ratio_eq_scaled`: ratio n is a smooth function of a⁻ⁿ, so it settles geometrically, at the race's own rate
  (a⁻ⁿ = (1 + μΔ)⁻ⁿ ≈ e^{−μt}). `ratio_fair_start`: from a fair start, ratio n = limitRatio · √((1 − a⁻ⁿ)/(1 + a⁻ⁿ)),
  within 1% of its limit once a⁻ⁿ ≤ 1/100 (about 4.6/μ: half a time unit, 54 steps, at μ = 9 and DT = 0.01).
* `flip_prob_tendsto` (THE LIMIT OF THE HALF-LINE MEASURE): for a > 1 and s ≠ 0, P(dₙ < 0) tends to the standard
  Gaussian measure of Iio (−limitRatio); `flip_prob_tendsto_Phi`: P(dₙ < 0) → Φ(−limitRatio).
  (`continuous_gaussian_Iio`, `continuous_Phi`: the Gaussian has no atoms.)
* `ratio_continuum`: with a = 1 + μΔ, c = δΔ, s = σ√Δ (μ, Δ, σ > 0) the limit ratio is exactly
  (d₀ + δ/μ) √(μ (2 + μΔ))/σ, and it tends to (d₀ + δ/μ) √(2μ)/σ as Δ → 0⁺. `flip_prob_continuum`: the limit flip
  probability tends to Φ(−(d₀ + δ/μ) √(2μ)/σ).
* `fair_ratio` (THE FAIR START): at d₀ = 0 the ratio is ρ = δ √(2/μ)/σ (`fairRatio`). `discrete_fair_ratio`: at a
  finite step Δ it is ρ √(1 + μΔ/2).
Part C — what moves the odds (ρ(δ, μ, σ) = δ √(2/μ)/σ; the weaker unit wins with probability Φ(−ρ)).
* `ratio_mono_gap`: ρ is strictly increasing in the drive gap δ.
* `ratio_anti_noise`: for δ > 0, ρ is strictly decreasing in the noise σ > 0.
* `ratio_anti_rate` (A FASTER RACE IS A NOISIER ONE): for δ > 0, ρ is strictly decreasing in the race rate μ > 0. A
  faster winner-take-all freezes the early noise before the gap has time to act.
* `temperature_lever`: with σ² = 4 T τ (two independent units, each of variance rate 2 T τ; τ the organism's
  `temperature_scale`), ρ = δ √(1/(2 μ T τ)): scaling the race's temperature by τ divides ρ by √τ, and halving it
  multiplies ρ by √2.
Part D — the organism's numbers (exact arithmetic; organism constants as receipts).
* `lit_rate_at_threshold`: RaceLead's lit tie rate −1/5 + 19x² − 5x⁴ + 16 r_th² (`lit_tie_window`) at x = r_th is
  4/5 + 30 r_th² = 79/5 − 3√5 ≈ 9.09, with r_th² = (5 − √5)/10 ≈ 0.2764: the receipt μ = 9 used below.
* `organism_ratio`: TEMP T = 1/20 (σ² = 4T = 1/5) and drives 22 and 22(1 + g) (δ = 22 g, RaceCrossing) give
  ρ = 22 g √(10/μ).
* `organism_race_odds`: at μ = 9, ρ = 22 g √(10/9) = (22 √10/3) g ≈ 23.2 g: in (0.2318, 0.2320) at g = 1/100,
  (1.159, 1.160) at 1/20, (2.318, 2.320) at 1/10.
* `organism_step_factor`: at the organism's step DT = 1/100 the discrete fair-start ratio is ρ √(209/200), 2.2% higher.
Part E — bounding Φ, so the odds are theorems.
* `Phi_neg_add`, `Phi_zero`, `Phi_lt_half_iff`: Φ(−x) + Φ(x) = 1, Φ(0) = 1/2, and Φ(x) < 1/2 exactly when x < 0.
* `incumbent_threshold` (THE INCUMBENCY MARGIN IS THE 50% POINT): in the continuum, the limit probability that unit 1
  (stronger by δ) loses is below one half exactly when its head start d₀ exceeds −δ/μ: RaceLead's deterministic
  threshold Δ/μ (`incumbency_margin`, `challenger_overtakes`) is where the noisy race is a coin flip.
* `Phi_neg_near_half` (A SMALL RATIO IS NEARLY A COIN FLIP): for x ≥ 0, 1/2 − x/√(2π) ≤ Φ(−x) ≤ 1/2 − x e^{−x²/2}/√(2π).
  `gaussian_Ioc_bounds`: for 0 ≤ u ≤ w, (w − u) φ(w) ≤ N(0,1)(Ioc u w) ≤ (w − u) φ(u), φ the standard density.
* `gaussian_tail_le`, `Phi_neg_le_tail` (the Mills-ratio bound): for x > 0, Φ(−x) ≤ φ(x)/x.
* `organism_flip_odds` (from `flip_odds_small`, `flip_odds_mid`, `flip_odds_large`): at μ = 9, σ² = 1/5, from a fair
  start, the weaker sibling's limit win probability Φ(−ρ) lies in (0.407, 0.411) at a 1% gap, in (0.096, 0.154) at a
  5% gap, and below 0.012 at a 10% gap.

PLAIN READING. At a 1% drive gap the weaker sibling wins about 41% of races, at 5% about 12%, at 10% about 1% (table
values of Φ; the theorems above bracket them: 40.7-41.1%, 9.6-15.4%, under 1.2%). At the 1-2% gaps SiblingFold finds
between same-key siblings (bar/D in (1.01, 1.02)) a sibling race is close to a coin flip: about 41% and 32% won by the
weaker sibling. The odds see the drives only through ρ = (d₀ + δ/μ) √(2μ)/σ: a probit in the drive gap whose
temperature, in drive units, is σ √(μ/2) ≈ 0.95 at the organism's numbers (4.3% of a drive of 22), and in head-start
units σ/√(2μ) ≈ 0.105. The levers act only through square roots: halving the temperature (τ = 1/2) or the race rate
multiplies ρ by √2 (at a 1% gap the weaker sibling then still wins about 37% of races); for the stronger sibling to win
99% of races at a 1% gap, τ or μ would have to fall about a hundredfold (τ ≈ 1/100, or μ ≈ 0.09). Within this model,
thin sibling gaps have to be widened before the race; retuning the race cannot resolve them. The lit race rate, about
9.1, is almost all lit-only lateral inhibition (κ (x² + r_th²) ≈ 8.8 of it): the inhibition that makes the race quick
also makes it noisier. The deterministic incumbency margin δ/μ (about 0.024 per 1% of gap) is the coin-flip point of
the noisy race, and noise smears it over head starts of order 0.1. The law is a Gaussian tail in the gap, not a Kramers
rate: the race escapes an unstable tie; it does not cross a barrier.

THE TEST. Replay recorded sibling races with fresh noise: the fraction won by the weaker sibling should follow Φ(−ρ),
with δ the recorded drive gap, d₀ the lead at lighting and μ the measured race rate; lowering the temperature during
the race (τ < 1) should raise ρ by 1/√τ.

SCOPE (what is NOT shown).
* The lead is linearized at a constant race rate μ (in the organism μ varies along the race: RaceLead's
  `race_diff_factor`), with the lit phase's rate at the switching amplitude as the receipt (μ = 9;
  `lit_rate_at_threshold` gives 9.09). While both racers are below the switching amplitude, lit-only inhibition adds
  nothing (RaceLead's `race_diff_unlit`) and the rate is the unit's own chord slope, small (about 0.25 at the threshold,
  negative below 0.276).
* The climb to lighting is folded into d₀, a fixed number here; its law (the climb's own drift and noise) is not
  derived here.
* Independent Gaussian noise per unit, as in the organism's dynamics (each quadrature √(2 T DT) per step). Only the
  in-phase amplitude is modelled; the quadrature component and phase noise are not.
* The race's own decision rule (the winner as the argmax over a recording window) is taken as the sign of the lead.
  What is proven is the law of dₙ at every step and the limit of P(dₙ < 0); that the sign settles almost surely (dₙ/aⁿ
  converges) is not proven here.
* The continuum statements are iterated limits (n → ∞, then Δ → 0⁺). The organism's Euler step at DT = 0.01 is the
  discrete recursion to first order in DT (the hidden units' inhibition enters as a factor exp(−DT·inhibition), which
  differs at order DT²); `organism_step_factor` gives the finite step's own correction (+2.2% on ρ).
* The Φ brackets are proven at the three gaps; the other percentages quoted (the 2% gap, the levers) are table values.
* Whether the organism's sibling races have relative gaps below 5-10% is a receipt to measure: replay recorded races
  with fresh noise.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.QuietBellClosedForm
import Foundation.Rung0_Substrate.RaceLead

namespace Foundation.Rung0.RaceNoise

open Foundation.Meta
open MeasureTheory ProbabilityTheory Filter Set
open scoped NNReal ENNReal Topology
open Foundation.Rung0.QuietBellClosedForm

/-! ## Part A — the discrete race with drift -/

/-- The race recursion `d_{k+1} = a d_k + c + s ξ_k` from `d₀`, for a given noise sequence `ξ`. -/
noncomputable def raceWalk (a c s : ℝ) (ξ : ℕ → ℝ) (d₀ : ℝ) : ℕ → ℝ
  | 0 => d₀
  | n + 1 => a * raceWalk a c s ξ d₀ n + c + s * ξ n

/-- The race's mean after `n` steps: `aⁿ d₀ + c ∑_{j<n} aʲ`. -/
noncomputable def raceMean (a c d₀ : ℝ) (n : ℕ) : ℝ := a ^ n * d₀ + c * ∑ j ∈ Finset.range n, a ^ j

/-- **THE RACE IS THE QUIET BELL PLUS A DRIFT.** For every `a`, `dₙ` is QuietBellClosedForm's `walk` (the drift-free
recursion) plus the deterministic drift `c ∑_{j<n} aʲ`. -/
theorem raceWalk_eq_walk (a c s : ℝ) (ξ : ℕ → ℝ) (d₀ : ℝ) (n : ℕ) :
    raceWalk a c s ξ d₀ n = walk a s ξ d₀ n + c * ∑ j ∈ Finset.range n, a ^ j := by
  induction n with
  | zero => simp [raceWalk, walk]
  | succ n ih =>
    simp only [raceWalk, walk]
    rw [ih, geom_sum_succ]
    ring

/-- For `a ≠ 1` the mean is `aⁿ d₀ + c (aⁿ - 1)/(a - 1)`. -/
theorem raceMean_eq {a : ℝ} (ha : a ≠ 1) (c d₀ : ℝ) (n : ℕ) :
    raceMean a c d₀ n = a ^ n * d₀ + c * (a ^ n - 1) / (a - 1) := by
  unfold raceMean
  rw [geom_sum_eq ha n]
  ring

/-- **THE n-STEP SOLUTION.** For `a ≠ 1`, `dₙ = aⁿ d₀ + c (aⁿ - 1)/(a - 1) + s ∑_{k<n} a^(n-1-k) ξ_k`. -/
theorem raceWalk_eq {a : ℝ} (ha : a ≠ 1) (c s : ℝ) (ξ : ℕ → ℝ) (d₀ : ℝ) (n : ℕ) :
    raceWalk a c s ξ d₀ n =
      a ^ n * d₀ + c * (a ^ n - 1) / (a - 1) + s * ∑ k ∈ Finset.range n, a ^ (n - 1 - k) * ξ k := by
  rw [raceWalk_eq_walk, walk_eq, geom_sum_eq ha n]
  ring

/-- After at least one step the variance factor is at least `1`. -/
theorem one_le_V (a : ℝ) {n : ℕ} (hn : 1 ≤ n) : 1 ≤ V a n := by
  unfold V
  have h := Finset.single_le_sum (f := fun j => (a ^ 2) ^ j) (fun j _ => pow_nonneg (sq_nonneg a) j)
    (Finset.mem_range.mpr (show 0 < n by omega))
  simpa using h

variable {Ω : Type*} {mΩ : MeasurableSpace Ω} {P : Measure Ω}

/-- **THE LAW OF THE RACE.** If the noises are mutually independent standard Gaussians, the lead after `n` steps has
law `gaussianReal meanₙ (s² Vₙ)`, `meanₙ = aⁿ d₀ + c ∑_{j<n} aʲ`. -/
theorem raceWalk_hasLaw {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P) (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P)
    (a c s d₀ : ℝ) (n : ℕ) :
    HasLaw (fun ω => raceWalk a c s (fun k => ξ k ω) d₀ n)
      (gaussianReal (raceMean a c d₀ n) (s ^ 2 * V a n).toNNReal) P := by
  have h := gaussianReal_add_const (walk_hasLaw hind hlaw a s d₀ n) (c * ∑ j ∈ Finset.range n, a ^ j)
  have e : (fun ω => raceWalk a c s (fun k => ξ k ω) d₀ n) =
      fun ω => walk a s (fun k => ξ k ω) d₀ n + c * ∑ j ∈ Finset.range n, a ^ j := by
    funext ω
    exact raceWalk_eq_walk a c s _ d₀ n
  rw [e]
  exact h

/-- **THE LAW, IN CLOSED FORM.** For `a² ≠ 1` the lead after `n` steps has law
`gaussianReal (aⁿ d₀ + c (aⁿ - 1)/(a - 1)) (s² (1 - a^(2n))/(1 - a²))`. -/
theorem raceWalk_hasLaw_closedForm {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P)
    (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P) {a : ℝ} (ha2 : a ^ 2 ≠ 1) (c s d₀ : ℝ) (n : ℕ) :
    HasLaw (fun ω => raceWalk a c s (fun k => ξ k ω) d₀ n)
      (gaussianReal (a ^ n * d₀ + c * (a ^ n - 1) / (a - 1))
        (s ^ 2 * ((1 - a ^ (2 * n)) / (1 - a ^ 2))).toNNReal) P := by
  have ha : a ≠ 1 := fun h => ha2 (by rw [h, one_pow])
  rw [← raceMean_eq ha, ← V_eq_of_sq_ne_one ha2]
  exact raceWalk_hasLaw hind hlaw a c s d₀ n

/-- Standardization of a Gaussian half-line: `N(m, v)(Iio x) = N(0, 1)(Iio ((x - m)/√v))` for `v ≠ 0`. -/
theorem gaussianReal_Iio_eq (m : ℝ) {v : ℝ≥0} (hv : v ≠ 0) (x : ℝ) :
    gaussianReal m v (Iio x) = gaussianReal 0 1 (Iio ((x - m) / Real.sqrt v)) := by
  have hσ : 0 < Real.sqrt v := Real.sqrt_pos.mpr (by positivity)
  have hmap : (gaussianReal 0 1).map (fun z => m + Real.sqrt v * z) = gaussianReal m v := by
    rw [show (fun z => m + Real.sqrt v * z) = (fun x => m + x) ∘ (fun x => Real.sqrt v * x) from rfl,
      ← Measure.map_map (by fun_prop) (by fun_prop), gaussianReal_map_const_mul, gaussianReal_map_const_add]
    congr 1
    · ring
    · apply NNReal.eq
      simp [Real.sq_sqrt (NNReal.coe_nonneg v)]
  rw [← hmap, Measure.map_apply (by fun_prop) measurableSet_Iio]
  congr 1
  ext z
  simp only [mem_preimage, mem_Iio]
  rw [lt_div_iff₀ hσ]
  constructor <;> intro h <;> linarith

/-- The decision ratio `meanₙ / (|s| √Vₙ)`: the flip probability at step `n` is the standard Gaussian measure of
`Iio (-ratio n)`. -/
noncomputable def ratio (a c s d₀ : ℝ) (n : ℕ) : ℝ := raceMean a c d₀ n / (|s| * Real.sqrt (V a n))

/-- **THE FLIP PROBABILITY AT STEP n.** For `s ≠ 0` and `n ≥ 1`, the probability that the weaker unit leads at step
`n`, `P(dₙ < 0)`, is the standard Gaussian measure of `Iio (-meanₙ/(|s| √Vₙ))`. -/
theorem flip_prob_eq {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P) (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P)
    (a c d₀ : ℝ) {s : ℝ} (hs : s ≠ 0) {n : ℕ} (hn : 1 ≤ n) :
    P {ω | raceWalk a c s (fun k => ξ k ω) d₀ n < 0} =
      gaussianReal 0 1 (Iio (-(raceMean a c d₀ n / (|s| * Real.sqrt (V a n))))) := by
  have hV : 1 ≤ V a n := one_le_V a hn
  have hpos : 0 < s ^ 2 * V a n := mul_pos (by positivity) (by linarith)
  have hv : (s ^ 2 * V a n).toNNReal ≠ 0 := by
    rw [Ne, Real.toNNReal_eq_zero, not_le]
    exact hpos
  rw [(raceWalk_hasLaw hind hlaw a c s d₀ n).measure_eq (p := fun x => x < 0) measurableSet_Iio]
  show gaussianReal _ _ (Iio 0) = _
  rw [gaussianReal_Iio_eq _ hv, Real.coe_toNNReal _ hpos.le, Real.sqrt_mul (sq_nonneg s),
    Real.sqrt_sq_eq_abs, zero_sub, neg_div]

/-- The standard Gaussian CDF `Φ`: Mathlib's `cdf` of `gaussianReal 0 1`, `Φ x = N(0, 1)(Iic x)`. -/
noncomputable def Phi (x : ℝ) : ℝ := cdf (gaussianReal 0 1) x

/-- `Φ x` is also the standard Gaussian measure of the open half-line `Iio x` (no atoms). -/
theorem Phi_eq_real_Iio (x : ℝ) : Phi x = (gaussianReal 0 1).real (Iio x) := by
  haveI : NoAtoms (gaussianReal 0 1) := noAtoms_gaussianReal one_ne_zero
  rw [Phi, cdf_eq_real, measureReal_congr (Iio_ae_eq_Iic (a := x)).symm]

/-- **THE FLIP PROBABILITY AT STEP n, AS Φ.** For `s ≠ 0` and `n ≥ 1`, `P(dₙ < 0) = Φ(-ratio n)`. -/
theorem flip_prob_eq_Phi {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P)
    (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P) (a c d₀ : ℝ) {s : ℝ} (hs : s ≠ 0) {n : ℕ} (hn : 1 ≤ n) :
    P.real {ω | raceWalk a c s (fun k => ξ k ω) d₀ n < 0} = Phi (-ratio a c s d₀ n) := by
  rw [Phi_eq_real_Iio, measureReal_def, measureReal_def, flip_prob_eq hind hlaw a c d₀ hs hn]
  rfl

/-! ## Part B — the decision ratio and its limit -/

/-- The limit ratio `(d₀ + c/(a - 1)) √(a² - 1)/|s|`. -/
noncomputable def limitRatio (a c s d₀ : ℝ) : ℝ := (d₀ + c / (a - 1)) * Real.sqrt (a ^ 2 - 1) / |s|

/-- The ratio, rescaled by `aⁿ`: for `a > 1`,
`ratio n = (d₀ + c/(a-1) - c/(a-1) a⁻ⁿ) / (|s| √((1 - a⁻²ⁿ)/(a² - 1)))`. -/
theorem ratio_eq_scaled {a : ℝ} (ha : 1 < a) (c s d₀ : ℝ) (n : ℕ) :
    ratio a c s d₀ n = (d₀ + c / (a - 1) - c / (a - 1) * a⁻¹ ^ n) /
      (|s| * Real.sqrt ((1 - (a⁻¹ ^ n) ^ 2) / (a ^ 2 - 1))) := by
  have ha0 : 0 < a := by linarith
  have hA : a ^ 2 - 1 ≠ 0 := by nlinarith
  have hA' : 1 - a ^ 2 ≠ 0 := by nlinarith
  have hsq : a ^ 2 ≠ 1 := by nlinarith
  have hpow : 0 < a ^ n := pow_pos ha0 n
  have hab : a ^ n * a⁻¹ ^ n = 1 := by rw [← mul_pow, mul_inv_cancel₀ ha0.ne', one_pow]
  have hmean : raceMean a c d₀ n = a ^ n * (d₀ + c / (a - 1) - c / (a - 1) * a⁻¹ ^ n) := by
    rw [raceMean_eq ha.ne' c d₀ n]
    linear_combination (c / (a - 1)) * hab
  have hW : V a n = (a ^ n) ^ 2 * ((1 - (a⁻¹ ^ n) ^ 2) / (a ^ 2 - 1)) := by
    have h1 : (a ^ n) ^ 2 * (1 - (a⁻¹ ^ n) ^ 2) = (a ^ n) ^ 2 - 1 := by
      have h2 : (a ^ n) ^ 2 * (a⁻¹ ^ n) ^ 2 = 1 := by rw [← mul_pow, hab, one_pow]
      linear_combination (-1 : ℝ) * h2
    have h3 : a ^ (2 * n) = (a ^ n) ^ 2 := by rw [← pow_mul, mul_comm]
    rw [V_eq_of_sq_ne_one hsq, ← mul_div_assoc, h1, h3, div_eq_div_iff hA' hA]
    ring
  have hsqrt : Real.sqrt (V a n) = a ^ n * Real.sqrt ((1 - (a⁻¹ ^ n) ^ 2) / (a ^ 2 - 1)) := by
    rw [hW, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq hpow.le]
  unfold ratio
  rw [hmean, hsqrt, show |s| * (a ^ n * Real.sqrt ((1 - (a⁻¹ ^ n) ^ 2) / (a ^ 2 - 1))) =
    a ^ n * (|s| * Real.sqrt ((1 - (a⁻¹ ^ n) ^ 2) / (a ^ 2 - 1))) by ring, mul_div_mul_left _ _ hpow.ne']

/-- **THE SIGN IS FIXED EARLY.** For `a > 1` the decision ratio converges:
`ratio n → (d₀ + c/(a - 1)) √(a² - 1)/|s|` (for `s = 0` both sides are `0` by the convention `x/0 = 0`). -/
theorem ratio_tendsto {a : ℝ} (ha : 1 < a) (c s d₀ : ℝ) :
    Tendsto (ratio a c s d₀) atTop (𝓝 (limitRatio a c s d₀)) := by
  rcases eq_or_ne s 0 with hs | hs
  · subst hs
    have h0 : ratio a c 0 d₀ = fun _ => 0 := by
      funext n
      simp [ratio]
    rw [h0, show limitRatio a c 0 d₀ = 0 by simp [limitRatio]]
    exact tendsto_const_nhds
  have ha0 : 0 < a := by linarith
  have hA : 0 < a ^ 2 - 1 := by nlinarith
  have hb : Tendsto (fun n : ℕ => a⁻¹ ^ n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (inv_nonneg.mpr ha0.le) (inv_lt_one_of_one_lt₀ ha)
  have hnum : Tendsto (fun n : ℕ => d₀ + c / (a - 1) - c / (a - 1) * a⁻¹ ^ n) atTop
      (𝓝 (d₀ + c / (a - 1) - c / (a - 1) * 0)) :=
    tendsto_const_nhds.sub (tendsto_const_nhds.mul hb)
  have hden : Tendsto (fun n : ℕ => |s| * Real.sqrt ((1 - (a⁻¹ ^ n) ^ 2) / (a ^ 2 - 1))) atTop
      (𝓝 (|s| * Real.sqrt ((1 - 0 ^ 2) / (a ^ 2 - 1)))) :=
    tendsto_const_nhds.mul (((tendsto_const_nhds.sub (hb.pow 2)).div_const _).sqrt)
  have hsqA : 0 < Real.sqrt (a ^ 2 - 1) := Real.sqrt_pos.mpr hA
  have hden0 : |s| * Real.sqrt ((1 - (0 : ℝ) ^ 2) / (a ^ 2 - 1)) ≠ 0 := by
    have : 0 < Real.sqrt ((1 - (0 : ℝ) ^ 2) / (a ^ 2 - 1)) :=
      Real.sqrt_pos.mpr (by rw [zero_pow two_ne_zero, sub_zero]; exact div_pos one_pos hA)
    exact mul_ne_zero (abs_ne_zero.mpr hs) this.ne'
  have hlim := hnum.div hden hden0
  rw [show ratio a c s d₀ = fun n => (d₀ + c / (a - 1) - c / (a - 1) * a⁻¹ ^ n) /
      (|s| * Real.sqrt ((1 - (a⁻¹ ^ n) ^ 2) / (a ^ 2 - 1))) from funext (ratio_eq_scaled ha c s d₀)]
  convert hlim using 2
  unfold limitRatio
  rw [mul_zero, sub_zero, zero_pow two_ne_zero, sub_zero, one_div, Real.sqrt_inv]
  have hs' : 0 < |s| := abs_pos.mpr hs
  field_simp

/-- **HOW EARLY, FROM A FAIR START.** For `a > 1` and `d₀ = 0`,
`ratio n = limitRatio · √((1 - a⁻ⁿ)/(1 + a⁻ⁿ))`: the ratio is within 1% of its limit once `a⁻ⁿ ≤ 1/100`. -/
theorem ratio_fair_start {a : ℝ} (ha : 1 < a) (c s : ℝ) (n : ℕ) :
    ratio a c s 0 n = limitRatio a c s 0 * Real.sqrt ((1 - a⁻¹ ^ n) / (1 + a⁻¹ ^ n)) := by
  rw [ratio_eq_scaled ha]
  unfold limitRatio
  have hx0 : 0 ≤ a⁻¹ ^ n := pow_nonneg (inv_nonneg.mpr (by linarith)) n
  have hx1 : a⁻¹ ^ n ≤ 1 := pow_le_one₀ (inv_nonneg.mpr (by linarith)) (inv_le_one_of_one_le₀ ha.le)
  generalize a⁻¹ ^ n = x at hx0 hx1 ⊢
  have hA : 0 < a ^ 2 - 1 := by nlinarith
  have h1 : Real.sqrt ((1 - x ^ 2) / (a ^ 2 - 1)) =
      Real.sqrt (1 - x) * Real.sqrt (1 + x) / Real.sqrt (a ^ 2 - 1) := by
    rw [Real.sqrt_div' _ hA.le, show 1 - x ^ 2 = (1 - x) * (1 + x) by ring, Real.sqrt_mul (by linarith)]
  have h2 : Real.sqrt ((1 - x) / (1 + x)) = Real.sqrt (1 - x) / Real.sqrt (1 + x) := Real.sqrt_div' _ (by linarith)
  rw [h1, h2]
  rcases eq_or_ne s 0 with hs | hs
  · simp [hs]
  rcases eq_or_lt_of_le hx1 with h | h
  · subst h
    simp
  have hA' : 0 < Real.sqrt (a ^ 2 - 1) := Real.sqrt_pos.mpr hA
  have hm : 0 < Real.sqrt (1 - x) := Real.sqrt_pos.mpr (by linarith)
  have hp : 0 < Real.sqrt (1 + x) := Real.sqrt_pos.mpr (by linarith)
  have hs' : 0 < |s| := abs_pos.mpr hs
  have h3 : 1 - x = Real.sqrt (1 - x) * Real.sqrt (1 - x) := (Real.mul_self_sqrt (by linarith)).symm
  field_simp
  linear_combination (c / (a - 1)) * h3

/-- The standard Gaussian measure of the half-line `Iio x` is continuous in `x` (the Gaussian has no atoms). -/
theorem continuous_gaussian_Iio : Continuous (fun x : ℝ => gaussianReal 0 1 (Iio x)) := by
  rw [continuous_iff_continuousAt]
  intro x₀
  haveI : NoAtoms (gaussianReal 0 1) := noAtoms_gaussianReal one_ne_zero
  refine tendsto_measure_of_ae_tendsto_indicator_of_isFiniteMeasure (𝓝 x₀) measurableSet_Iio
    (fun _ => measurableSet_Iio) ?_
  have hae : ∀ᵐ t ∂(gaussianReal 0 1), t ≠ x₀ := by
    rw [ae_iff]
    simp only [ne_eq, not_not, setOf_eq_eq_singleton]
    exact measure_singleton x₀
  filter_upwards [hae] with t ht
  rcases lt_or_gt_of_ne ht with h | h
  · filter_upwards [eventually_gt_nhds h] with x hx
    simp only [mem_Iio]
    exact ⟨fun _ => h, fun _ => hx⟩
  · filter_upwards [eventually_lt_nhds h] with x hx
    simp only [mem_Iio]
    exact ⟨fun h' => (lt_asymm h' hx).elim, fun h' => (lt_asymm h' h).elim⟩

/-- **THE FLIP PROBABILITY'S LIMIT.** For `a > 1` and `s ≠ 0`, `P(dₙ < 0)` tends to the standard Gaussian measure of
`Iio (-(d₀ + c/(a - 1)) √(a² - 1)/|s|)`, i.e. `Φ(-(d₀ + c/(a - 1)) √(a² - 1)/|s|)`. -/
theorem flip_prob_tendsto {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P) (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P)
    {a : ℝ} (ha : 1 < a) (c d₀ : ℝ) {s : ℝ} (hs : s ≠ 0) :
    Tendsto (fun n => P {ω | raceWalk a c s (fun k => ξ k ω) d₀ n < 0}) atTop
      (𝓝 (gaussianReal 0 1 (Iio (-limitRatio a c s d₀)))) := by
  have h := (continuous_gaussian_Iio.tendsto _).comp (ratio_tendsto ha c s d₀).neg
  refine h.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with n hn
  rw [Function.comp_apply, flip_prob_eq hind hlaw a c d₀ hs hn]
  rfl

/-- `Φ` is continuous. -/
theorem continuous_Phi : Continuous Phi := by
  rw [show Phi = fun x => (gaussianReal 0 1 (Iio x)).toReal from funext Phi_eq_real_Iio,
    continuous_iff_continuousAt]
  intro x
  exact (ENNReal.tendsto_toReal (measure_ne_top (gaussianReal 0 1) (Iio x))).comp
    (continuous_gaussian_Iio.continuousAt (x := x))

/-- **THE FLIP PROBABILITY'S LIMIT, AS Φ.** For `a > 1` and `s ≠ 0`,
`P(dₙ < 0) → Φ(-(d₀ + c/(a - 1)) √(a² - 1)/|s|)`. -/
theorem flip_prob_tendsto_Phi {ξ : ℕ → Ω → ℝ} (hind : iIndepFun ξ P)
    (hlaw : ∀ k, HasLaw (ξ k) (gaussianReal 0 1) P) {a : ℝ} (ha : 1 < a) (c d₀ : ℝ) {s : ℝ} (hs : s ≠ 0) :
    Tendsto (fun n => P.real {ω | raceWalk a c s (fun k => ξ k ω) d₀ n < 0}) atTop
      (𝓝 (Phi (-limitRatio a c s d₀))) := by
  have h := (continuous_Phi.tendsto _).comp (ratio_tendsto ha c s d₀).neg
  refine h.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with n hn
  rw [Function.comp_apply, flip_prob_eq_Phi hind hlaw a c d₀ hs hn]

/-- **THE CONTINUUM LIMIT.** With `a = 1 + μΔ`, `c = δΔ`, `s = σ√Δ` (`μ, Δ, σ > 0`) the limit ratio is exactly
`(d₀ + δ/μ) √(μ (2 + μΔ))/σ`, and it tends to `(d₀ + δ/μ) √(2μ)/σ` as `Δ → 0⁺`. -/
theorem ratio_continuum (d₀ δ : ℝ) {μ σ : ℝ} (hμ : 0 < μ) (hσ : 0 < σ) :
    (∀ Δ, 0 < Δ → limitRatio (1 + μ * Δ) (δ * Δ) (σ * Real.sqrt Δ) d₀ =
      (d₀ + δ / μ) * Real.sqrt (μ * (2 + μ * Δ)) / σ) ∧
    Tendsto (fun Δ => limitRatio (1 + μ * Δ) (δ * Δ) (σ * Real.sqrt Δ) d₀) (𝓝[>] 0)
      (𝓝 ((d₀ + δ / μ) * Real.sqrt (2 * μ) / σ)) := by
  have hexact : ∀ Δ, 0 < Δ → limitRatio (1 + μ * Δ) (δ * Δ) (σ * Real.sqrt Δ) d₀ =
      (d₀ + δ / μ) * Real.sqrt (μ * (2 + μ * Δ)) / σ := by
    intro Δ hΔ
    unfold limitRatio
    have hsΔ : 0 < Real.sqrt Δ := Real.sqrt_pos.mpr hΔ
    have h1 : 1 + μ * Δ - 1 = μ * Δ := by ring
    have h2 : (1 + μ * Δ) ^ 2 - 1 = Δ * (μ * (2 + μ * Δ)) := by ring
    have h3 : |σ * Real.sqrt Δ| = σ * Real.sqrt Δ := abs_of_pos (mul_pos hσ hsΔ)
    have h4 : δ * Δ / (μ * Δ) = δ / μ := mul_div_mul_right δ μ hΔ.ne'
    rw [h1, h2, h3, h4, Real.sqrt_mul hΔ.le]
    field_simp
  refine ⟨hexact, ?_⟩
  have hcont : Continuous (fun Δ : ℝ => (d₀ + δ / μ) * Real.sqrt (μ * (2 + μ * Δ)) / σ) := by fun_prop
  have h0 := hcont.tendsto 0
  have e : (d₀ + δ / μ) * Real.sqrt (μ * (2 + μ * 0)) / σ = (d₀ + δ / μ) * Real.sqrt (2 * μ) / σ := by
    rw [mul_zero, add_zero, mul_comm μ 2]
  rw [e] at h0
  refine (tendsto_nhdsWithin_of_tendsto_nhds h0).congr' ?_
  filter_upwards [self_mem_nhdsWithin] with Δ hΔ
  exact (hexact Δ hΔ).symm

/-- The fair-start continuum ratio `ρ(δ, μ, σ) = δ √(2/μ)/σ`. -/
noncomputable def fairRatio (δ μ σ : ℝ) : ℝ := δ * Real.sqrt (2 / μ) / σ

/-- **THE FAIR START.** At `d₀ = 0` the continuum limit ratio is `δ √(2/μ)/σ`. -/
theorem fair_ratio (δ σ : ℝ) {μ : ℝ} (hμ : 0 < μ) :
    (0 + δ / μ) * Real.sqrt (2 * μ) / σ = fairRatio δ μ σ := by
  unfold fairRatio
  have h : Real.sqrt (2 * μ) = μ * Real.sqrt (2 / μ) := by
    have e : 2 * μ = μ ^ 2 * (2 / μ) := by field_simp
    rw [e, Real.sqrt_mul (sq_nonneg μ), Real.sqrt_sq hμ.le]
  rw [h, zero_add]
  field_simp

/-- **THE FLIP PROBABILITY IN THE CONTINUUM.** As the step `Δ → 0⁺` (`a = 1 + μΔ`, `c = δΔ`, `s = σ√Δ`), the limit flip
probability `Φ(-limitRatio)` tends to `Φ(-(d₀ + δ/μ) √(2μ)/σ)`; from a fair start, to `Φ(-δ √(2/μ)/σ)`. -/
theorem flip_prob_continuum (d₀ δ : ℝ) {μ σ : ℝ} (hμ : 0 < μ) (hσ : 0 < σ) :
    Tendsto (fun Δ => Phi (-limitRatio (1 + μ * Δ) (δ * Δ) (σ * Real.sqrt Δ) d₀)) (𝓝[>] 0)
      (𝓝 (Phi (-((d₀ + δ / μ) * Real.sqrt (2 * μ) / σ)))) ∧
    Tendsto (fun Δ => Phi (-limitRatio (1 + μ * Δ) (δ * Δ) (σ * Real.sqrt Δ) 0)) (𝓝[>] 0)
      (𝓝 (Phi (-fairRatio δ μ σ))) := by
  refine ⟨(continuous_Phi.tendsto _).comp (ratio_continuum d₀ δ hμ hσ).2.neg, ?_⟩
  rw [← fair_ratio δ σ hμ]
  exact (continuous_Phi.tendsto _).comp (ratio_continuum 0 δ hμ hσ).2.neg

/-- **THE STEP'S OWN CORRECTION.** From a fair start the discrete limit ratio at step `Δ` is the continuum one times
`√(1 + μΔ/2)`: an Euler step of size `Δ` makes the race slightly less noisy than the continuum. -/
theorem discrete_fair_ratio (δ : ℝ) {μ Δ σ : ℝ} (hμ : 0 < μ) (hΔ : 0 < Δ) (hσ : 0 < σ) :
    limitRatio (1 + μ * Δ) (δ * Δ) (σ * Real.sqrt Δ) 0 = fairRatio δ μ σ * Real.sqrt (1 + μ * Δ / 2) := by
  rw [(ratio_continuum 0 δ hμ hσ).1 Δ hΔ]
  unfold fairRatio
  have e : μ * (2 + μ * Δ) = μ ^ 2 * (2 / μ * (1 + μ * Δ / 2)) := by field_simp
  rw [e, Real.sqrt_mul (sq_nonneg μ), Real.sqrt_sq hμ.le, Real.sqrt_mul (by positivity)]
  field_simp
  ring

/-! ## Part C — what moves the odds -/

/-- **A WIDER DRIVE GAP, BETTER ODDS.** The fair-start ratio is strictly increasing in the drive gap `δ`. -/
theorem ratio_mono_gap {μ σ : ℝ} (hμ : 0 < μ) (hσ : 0 < σ) : StrictMono (fun δ => fairRatio δ μ σ) := by
  intro δ₁ δ₂ h
  have hq : 0 < Real.sqrt (2 / μ) := Real.sqrt_pos.mpr (by positivity)
  exact div_lt_div_of_pos_right (mul_lt_mul_of_pos_right h hq) hσ

/-- **MORE NOISE, WORSE ODDS.** For a positive gap the fair-start ratio is strictly decreasing in the noise `σ > 0`. -/
theorem ratio_anti_noise {δ μ : ℝ} (hδ : 0 < δ) (hμ : 0 < μ) : StrictAntiOn (fun σ => fairRatio δ μ σ) (Ioi 0) := by
  intro σ₁ hσ₁ σ₂ _ h
  have hq : 0 < δ * Real.sqrt (2 / μ) := mul_pos hδ (Real.sqrt_pos.mpr (by positivity))
  exact div_lt_div_of_pos_left hq hσ₁ h

/-- **A FASTER RACE IS A NOISIER ONE.** For a positive gap the fair-start ratio is strictly decreasing in the race
rate `μ > 0`. -/
theorem ratio_anti_rate {δ σ : ℝ} (hδ : 0 < δ) (hσ : 0 < σ) : StrictAntiOn (fun μ => fairRatio δ μ σ) (Ioi 0) := by
  intro μ₁ hμ₁ μ₂ hμ₂ h
  have hμ₁' : 0 < μ₁ := hμ₁
  have hμ₂' : 0 < μ₂ := hμ₂
  have h1 : Real.sqrt (2 / μ₂) < Real.sqrt (2 / μ₁) :=
    Real.sqrt_lt_sqrt (by positivity) (div_lt_div_of_pos_left two_pos hμ₁' h)
  exact div_lt_div_of_pos_right (mul_lt_mul_of_pos_left h1 hδ) hσ

/-- **THE TEMPERATURE LEVER.** With noise variance rate `σ² = 4 T τ` (two units, each `2 T τ`), the ratio is
`δ √(1/(2 μ T τ))`; scaling the temperature by `τ` divides it by `√τ`, and halving the temperature multiplies it by
`√2`. -/
theorem temperature_lever (δ : ℝ) {μ T τ : ℝ} (hμ : 0 < μ) (hT : 0 < T) (hτ : 0 < τ) :
    fairRatio δ μ (Real.sqrt (4 * T * τ)) = δ * Real.sqrt (1 / (2 * μ * T * τ)) ∧
    fairRatio δ μ (Real.sqrt (4 * T * τ)) = fairRatio δ μ (Real.sqrt (4 * T)) / Real.sqrt τ ∧
    fairRatio δ μ (Real.sqrt (4 * T * (1 / 2))) = Real.sqrt 2 * fairRatio δ μ (Real.sqrt (4 * T)) := by
  unfold fairRatio
  have h4T : 0 < Real.sqrt (4 * T) := Real.sqrt_pos.mpr (by positivity)
  have hτ' : 0 < Real.sqrt τ := Real.sqrt_pos.mpr hτ
  have h2 : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr two_pos
  refine ⟨?_, ?_, ?_⟩
  · rw [mul_div_assoc, ← Real.sqrt_div (by positivity)]
    congr 2
    field_simp
    ring
  · rw [Real.sqrt_mul (by positivity) τ]
    field_simp
  · rw [Real.sqrt_mul (by positivity) (1 / 2), one_div, Real.sqrt_inv]
    field_simp

/-! ## Part D — the organism's numbers -/

/-- **THE LIT RACE RATE AT THE SWITCHING AMPLITUDE (the receipt for μ).** RaceLead's lit tie rate
`ownRate (-1/5) x x + 16 (x² + r_th²)` at `x = r_th` (`r_th⁴ - r_th² + 1/5 = 0`, `r_th² ≤ 1/2`) is
`4/5 + 30 r_th² = 79/5 - 3√5 ≈ 9.09`, between 9 and 9.1. -/
theorem lit_rate_at_threshold {rt : ℝ} (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hrt2 : rt ^ 2 ≤ 1 / 2) :
    Foundation.Rung0.RaceLead.ownRate (-(1 / 5)) rt rt + 16 * (rt * rt + rt ^ 2) = 4 / 5 + 30 * rt ^ 2 ∧
    4 / 5 + 30 * rt ^ 2 = 79 / 5 - 3 * Real.sqrt 5 ∧
    9 < 4 / 5 + 30 * rt ^ 2 ∧ 4 / 5 + 30 * rt ^ 2 < 91 / 10 := by
  have h5 : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have h5pos : 0 < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
  -- `rt² = (5 - √5)/10`: the smaller root of `y² - y + 1/5`
  have hy : rt ^ 2 = (5 - Real.sqrt 5) / 10 := by
    have hprod : (rt ^ 2 - (5 - Real.sqrt 5) / 10) * (rt ^ 2 - (5 + Real.sqrt 5) / 10) = 0 := by
      linear_combination hrt - (1 / 100 : ℝ) * h5
    rcases mul_eq_zero.mp hprod with h | h
    · linarith
    · exfalso
      have : rt ^ 2 = (5 + Real.sqrt 5) / 10 := by linarith
      linarith
  have hs1 : 2236 / 1000 < Real.sqrt 5 := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have hs2 : Real.sqrt 5 < 2237 / 1000 := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold Foundation.Rung0.RaceLead.ownRate
    linear_combination (-5 : ℝ) * hrt
  · rw [hy]
    ring
  · rw [hy]
    linarith
  · rw [hy]
    linarith

/-- **THE ORGANISM'S RATIO AS A FUNCTION OF THE RACE RATE.** Siblings driven at `22` and `22 (1 + g)` (gap `δ = 22 g`)
under the organism's thermal noise (`T = 1/20`, so `σ² = 4T = 1/5`) have fair-start ratio `22 g √(10/μ)`. -/
theorem organism_ratio (g : ℝ) {μ : ℝ} (hμ : 0 < μ) :
    fairRatio (22 * g) μ (Real.sqrt (4 * (1 / 20))) = 22 * g * Real.sqrt (10 / μ) := by
  unfold fairRatio
  rw [mul_div_assoc, ← Real.sqrt_div (by positivity)]
  congr 2
  field_simp
  norm_num

/-- **THE ORGANISM'S RACE ODDS.** At `μ = 9`, `σ² = 1/5`, the fair-start ratio is `22 g √(10/9) = (22 √10/3) g`, about
`23.2 g`: in `(0.2318, 0.2320)` at a 1% gap, `(1.159, 1.160)` at 5%, `(2.318, 2.320)` at 10%. -/
theorem organism_race_odds (g : ℝ) :
    fairRatio (22 * g) 9 (Real.sqrt (1 / 5)) = 22 * g * Real.sqrt (10 / 9) ∧
    22 * g * Real.sqrt (10 / 9) = 22 * Real.sqrt 10 / 3 * g ∧
    (2318 / 10000 < fairRatio (22 * (1 / 100)) 9 (Real.sqrt (1 / 5)) ∧
      fairRatio (22 * (1 / 100)) 9 (Real.sqrt (1 / 5)) < 2320 / 10000) ∧
    (1159 / 1000 < fairRatio (22 * (1 / 20)) 9 (Real.sqrt (1 / 5)) ∧
      fairRatio (22 * (1 / 20)) 9 (Real.sqrt (1 / 5)) < 1160 / 1000) ∧
    (2318 / 1000 < fairRatio (22 * (1 / 10)) 9 (Real.sqrt (1 / 5)) ∧
      fairRatio (22 * (1 / 10)) 9 (Real.sqrt (1 / 5)) < 2320 / 1000) := by
  have hform : ∀ g : ℝ, fairRatio (22 * g) 9 (Real.sqrt (1 / 5)) = 22 * Real.sqrt 10 / 3 * g := by
    intro g
    have h := organism_ratio g (μ := 9) (by norm_num)
    rw [show (4 : ℝ) * (1 / 20) = 1 / 5 by norm_num] at h
    rw [h, show (10 : ℝ) / 9 = 10 / 3 ^ 2 by norm_num, Real.sqrt_div' _ (by norm_num),
      Real.sqrt_sq (by norm_num)]
    ring
  have h10a : 31622 / 10000 < Real.sqrt 10 := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num
  have h10b : Real.sqrt 10 < 31623 / 10000 := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  have h109 : Real.sqrt (10 / 9) = Real.sqrt 10 / 3 := by
    rw [show (10 : ℝ) / 9 = 10 / 3 ^ 2 by norm_num, Real.sqrt_div' _ (by norm_num), Real.sqrt_sq (by norm_num)]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [hform, h109]
    ring
  · rw [h109]
    ring
  · rw [hform]
    constructor <;> linarith
  · rw [hform]
    constructor <;> linarith
  · rw [hform]
    constructor <;> linarith

/-- **THE ORGANISM'S STEP.** At the organism's step `DT = 1/100` (`a = 1 + 9/100`, `c = 22 g/100`,
`s = √(1/5) √(1/100)`) the fair-start discrete limit ratio is the continuum one times `√(209/200)`, in
`(1.0222, 1.0223)`: the Euler step leaves the race 2.2% less noisy than the continuum. -/
theorem organism_step_factor (g : ℝ) :
    limitRatio (1 + 9 * (1 / 100)) (22 * g * (1 / 100)) (Real.sqrt (1 / 5) * Real.sqrt (1 / 100)) 0 =
      fairRatio (22 * g) 9 (Real.sqrt (1 / 5)) * Real.sqrt (209 / 200) ∧
    10222 / 10000 < Real.sqrt (209 / 200) ∧ Real.sqrt (209 / 200) < 10223 / 10000 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [discrete_fair_ratio (22 * g) (by norm_num) (by norm_num) (Real.sqrt_pos.mpr (by norm_num))]
    norm_num
  · rw [Real.lt_sqrt (by norm_num)]
    norm_num
  · rw [Real.sqrt_lt' (by norm_num)]
    norm_num

/-! ## Part E — bounding Φ, and the organism's odds as theorems -/

/-- The standard Gaussian is symmetric: `N(0,1)(Iio (-x)) = N(0,1)(Ioi x)`. -/
theorem gaussian_Iio_neg (x : ℝ) : gaussianReal 0 1 (Iio (-x)) = gaussianReal 0 1 (Ioi x) := by
  have h : (gaussianReal 0 1).map (fun z => -z) = gaussianReal 0 1 := by
    rw [gaussianReal_map_neg, neg_zero]
  conv_rhs => rw [← h]
  rw [Measure.map_apply (by fun_prop) measurableSet_Ioi]
  congr 1
  ext z
  simp only [mem_Iio, mem_preimage, mem_Ioi]
  constructor <;> intro h <;> linarith

/-- **Φ IS SYMMETRIC.** `Φ(-x) + Φ(x) = 1`. -/
theorem Phi_neg_add (x : ℝ) : Phi (-x) + Phi x = 1 := by
  haveI : NoAtoms (gaussianReal 0 1) := noAtoms_gaussianReal one_ne_zero
  have h1 : Phi (-x) = (gaussianReal 0 1).real (Ioi x) := by
    rw [Phi_eq_real_Iio, measureReal_def, measureReal_def, gaussian_Iio_neg]
  have h2 : (gaussianReal 0 1).real (Iio x) + (gaussianReal 0 1).real (Ici x) = 1 := by
    rw [← measureReal_union (Iio_disjoint_Ici le_rfl) measurableSet_Ici, Iio_union_Ici, probReal_univ]
  have h3 : (gaussianReal 0 1).real (Ici x) = (gaussianReal 0 1).real (Ioi x) :=
    measureReal_congr (Ioi_ae_eq_Ici (a := x)).symm
  rw [h1, Phi_eq_real_Iio]
  linarith

/-- `Φ(0) = 1/2`: a race between equal drives from a tie is a coin flip. -/
theorem Phi_zero : Phi 0 = 1 / 2 := by
  have h := Phi_neg_add 0
  rw [neg_zero] at h
  linarith

/-- `Φ` is monotone. -/
theorem Phi_mono : Monotone Phi := fun _ _ h => monotone_cdf (gaussianReal 0 1) h

/-- For `x ≥ 0`, `Φ(-x) = 1/2 - N(0,1)(Ioc 0 x)`. -/
theorem Phi_neg_eq {x : ℝ} (hx : 0 ≤ x) : Phi (-x) = 1 / 2 - (gaussianReal 0 1).real (Ioc 0 x) := by
  have h0 : Phi 0 = (gaussianReal 0 1).real (Iic 0) := cdf_eq_real _ 0
  have h1 : Phi x = (gaussianReal 0 1).real (Iic x) := cdf_eq_real _ x
  have h2 : Phi x = 1 / 2 + (gaussianReal 0 1).real (Ioc 0 x) := by
    rw [h1, ← Iic_union_Ioc_eq_Iic hx, measureReal_union (Iic_disjoint_Ioc le_rfl) measurableSet_Ioc, ← h0,
      Phi_zero]
  have h3 := Phi_neg_add x
  linarith

/-- The standard Gaussian density: `φ(t) = e^{-t²/2}/√(2π)`. -/
theorem gaussianPDFReal_std (t : ℝ) :
    gaussianPDFReal 0 1 t = Real.exp (-t ^ 2 / 2) / Real.sqrt (2 * Real.pi) := by
  rw [gaussianPDFReal, NNReal.coe_one, mul_one, sub_zero, mul_one, inv_mul_eq_div]

/-- `φ` is decreasing on `[0, ∞)`. -/
theorem gaussianPDFReal_anti {t₁ t₂ : ℝ} (h1 : 0 ≤ t₁) (h12 : t₁ ≤ t₂) :
    gaussianPDFReal 0 1 t₂ ≤ gaussianPDFReal 0 1 t₁ := by
  rw [gaussianPDFReal_std, gaussianPDFReal_std]
  apply div_le_div_of_nonneg_right _ (Real.sqrt_nonneg _)
  apply Real.exp_le_exp.mpr
  have : t₁ ^ 2 ≤ t₂ ^ 2 := by nlinarith
  linarith

/-- **A PIECE OF THE BELL.** For `0 ≤ u ≤ w`, `(w - u) φ(w) ≤ N(0,1)(Ioc u w) ≤ (w - u) φ(u)`. -/
theorem gaussian_Ioc_bounds {u w : ℝ} (hu : 0 ≤ u) (huw : u ≤ w) :
    (w - u) * gaussianPDFReal 0 1 w ≤ (gaussianReal 0 1).real (Ioc u w) ∧
    (gaussianReal 0 1).real (Ioc u w) ≤ (w - u) * gaussianPDFReal 0 1 u := by
  have hreal : (gaussianReal 0 1).real (Ioc u w) = ∫ t in Ioc u w, gaussianPDFReal 0 1 t := by
    rw [measureReal_def, gaussianReal_apply_eq_integral _ one_ne_zero,
      ENNReal.toReal_ofReal (setIntegral_nonneg measurableSet_Ioc (fun t _ => gaussianPDFReal_nonneg _ _ _))]
  have hint : IntegrableOn (gaussianPDFReal 0 1) (Ioc u w) := (integrable_gaussianPDFReal 0 1).integrableOn
  have hvol : volume.real (Ioc u w) = w - u := Real.volume_real_Ioc_of_le huw
  rw [hreal]
  constructor
  · have h := setIntegral_mono_on (integrableOn_const measure_Ioc_lt_top.ne) hint measurableSet_Ioc
      (fun t ht => gaussianPDFReal_anti (hu.trans ht.1.le) ht.2)
    rw [setIntegral_const, hvol, smul_eq_mul] at h
    exact h
  · have h := setIntegral_mono_on hint (integrableOn_const measure_Ioc_lt_top.ne) measurableSet_Ioc
      (fun t ht => gaussianPDFReal_anti hu ht.1.le)
    rw [setIntegral_const, hvol, smul_eq_mul] at h
    exact h

/-- The Gaussian measure of `Ioc a c` splits at `b`. -/
theorem gaussian_Ioc_split {a b c : ℝ} (hab : a ≤ b) (hbc : b ≤ c) :
    (gaussianReal 0 1).real (Ioc a c) = (gaussianReal 0 1).real (Ioc a b) + (gaussianReal 0 1).real (Ioc b c) := by
  rw [← Ioc_union_Ioc_eq_Ioc hab hbc, measureReal_union (Ioc_disjoint_Ioc_of_le le_rfl) measurableSet_Ioc]

/-- **A SMALL RATIO IS NEARLY A COIN FLIP.** For `x ≥ 0`, `1/2 - x/√(2π) ≤ Φ(-x) ≤ 1/2 - x e^{-x²/2}/√(2π)`. -/
theorem Phi_neg_near_half {x : ℝ} (hx : 0 ≤ x) :
    1 / 2 - x / Real.sqrt (2 * Real.pi) ≤ Phi (-x) ∧
      Phi (-x) ≤ 1 / 2 - x * Real.exp (-x ^ 2 / 2) / Real.sqrt (2 * Real.pi) := by
  rw [Phi_neg_eq hx]
  obtain ⟨h1, h2⟩ := gaussian_Ioc_bounds (le_refl 0) hx
  simp only [sub_zero, gaussianPDFReal_std] at h1 h2
  have e0 : Real.exp (-(0 : ℝ) ^ 2 / 2) = 1 := by norm_num
  rw [e0] at h2
  constructor
  · have : x * (1 / Real.sqrt (2 * Real.pi)) = x / Real.sqrt (2 * Real.pi) := by ring
    linarith
  · have : x * (Real.exp (-x ^ 2 / 2) / Real.sqrt (2 * Real.pi)) =
        x * Real.exp (-x ^ 2 / 2) / Real.sqrt (2 * Real.pi) := by ring
    linarith

/-- **THE STRONGER SIDE IS FAVOURED.** `Φ(x) < 1/2` exactly when `x < 0`. -/
theorem Phi_lt_half_iff (x : ℝ) : Phi x < 1 / 2 ↔ x < 0 := by
  have hpos : ∀ y : ℝ, 0 < y → Phi (-y) < 1 / 2 := by
    intro y hy
    have h := (Phi_neg_near_half hy.le).2
    have h1 : 0 < y * Real.exp (-y ^ 2 / 2) / Real.sqrt (2 * Real.pi) :=
      div_pos (mul_pos hy (Real.exp_pos _)) (Real.sqrt_pos.mpr (by positivity))
    linarith
  constructor
  · intro h
    by_contra hx
    push Not at hx
    rcases hx.lt_or_eq with hx | hx
    · have := hpos x hx
      have h2 := Phi_neg_add x
      linarith
    · rw [← hx, Phi_zero] at h
      exact lt_irrefl _ h
  · intro hx
    have := hpos (-x) (by linarith)
    rwa [neg_neg] at this

/-- **THE INCUMBENCY MARGIN IS THE 50% POINT.** In the continuum race (`μ, σ > 0`), the limit probability that unit 1,
stronger by `δ`, loses, `Φ(-(d₀ + δ/μ) √(2μ)/σ)`, is below one half exactly when its head start `d₀` exceeds `-δ/μ`:
RaceLead's deterministic incumbency threshold `Δ/μ` is where the noisy race is a coin flip. -/
theorem incumbent_threshold (d₀ δ : ℝ) {μ σ : ℝ} (hμ : 0 < μ) (hσ : 0 < σ) :
    Phi (-((d₀ + δ / μ) * Real.sqrt (2 * μ) / σ)) < 1 / 2 ↔ -(δ / μ) < d₀ := by
  rw [Phi_lt_half_iff, neg_lt_zero]
  have hk : 0 < Real.sqrt (2 * μ) / σ := div_pos (Real.sqrt_pos.mpr (by positivity)) hσ
  rw [mul_div_assoc]
  constructor
  · intro h
    have := (pos_iff_pos_of_mul_pos h).mpr hk
    linarith
  · intro h
    exact mul_pos (by linarith) hk

/-- **THE GAUSSIAN TAIL (the Mills-ratio bound).** For `x > 0`, `N(0,1)(Ioi x) ≤ φ(x)/x`. -/
theorem gaussian_tail_le {x : ℝ} (hx : 0 < x) :
    (gaussianReal 0 1).real (Ioi x) ≤ gaussianPDFReal 0 1 x / x := by
  have hreal : (gaussianReal 0 1).real (Ioi x) = ∫ t in Ioi x, gaussianPDFReal 0 1 t := by
    rw [measureReal_def, gaussianReal_apply_eq_integral _ one_ne_zero,
      ENNReal.toReal_ofReal (setIntegral_nonneg measurableSet_Ioi (fun t _ => gaussianPDFReal_nonneg _ _ _))]
  have hφ : ∀ t, gaussianPDFReal 0 1 t = (Real.sqrt (2 * Real.pi))⁻¹ * Real.exp (-(1 / 2) * t ^ 2) := by
    intro t
    rw [gaussianPDFReal_std, div_eq_inv_mul]
    congr 2
    ring
  have hint1 : Integrable (fun t : ℝ => t * Real.exp (-(1 / 2) * t ^ 2)) :=
    integrable_mul_exp_neg_mul_sq (by norm_num)
  have hg : (fun t => t / x * gaussianPDFReal 0 1 t) =
      fun t => (Real.sqrt (2 * Real.pi))⁻¹ / x * (t * Real.exp (-(1 / 2) * t ^ 2)) := by
    funext t
    rw [hφ]
    ring
  have hint2 : IntegrableOn (fun t => t / x * gaussianPDFReal 0 1 t) (Ioi x) := by
    rw [hg]
    exact (hint1.const_mul _).integrableOn
  have hle : ∫ t in Ioi x, gaussianPDFReal 0 1 t ≤ ∫ t in Ioi x, t / x * gaussianPDFReal 0 1 t :=
    setIntegral_mono_on (integrable_gaussianPDFReal 0 1).integrableOn hint2 measurableSet_Ioi
      (fun t ht => by
        have h1 : 1 ≤ t / x := (one_le_div hx).mpr (le_of_lt ht)
        have h2 := gaussianPDFReal_nonneg 0 1 t
        nlinarith)
  have hftc : ∫ t in Ioi x, t * Real.exp (-(1 / 2) * t ^ 2) = Real.exp (-(1 / 2) * x ^ 2) := by
    have hlim : Tendsto (fun t : ℝ => -Real.exp (-(1 / 2) * t ^ 2)) atTop (𝓝 0) := by
      have h1 : Tendsto (fun t : ℝ => -(1 / 2) * t ^ 2) atTop atBot :=
        Tendsto.const_mul_atTop_of_neg (by norm_num) (tendsto_pow_atTop two_ne_zero)
      have h2 := (Real.tendsto_exp_atBot.comp h1).neg
      rw [neg_zero] at h2
      exact h2
    have h := integral_Ioi_of_hasDerivAt_of_tendsto' (a := x)
      (f := fun t => -Real.exp (-(1 / 2) * t ^ 2)) (f' := fun t => t * Real.exp (-(1 / 2) * t ^ 2)) (m := 0)
      (fun t _ => by
        have h := (((hasDerivAt_pow 2 t).const_mul (-(1 / 2) : ℝ)).exp).neg
        convert h using 1
        push_cast
        ring)
      hint1.integrableOn hlim
    rw [h]
    ring
  rw [hreal]
  calc ∫ t in Ioi x, gaussianPDFReal 0 1 t ≤ ∫ t in Ioi x, t / x * gaussianPDFReal 0 1 t := hle
    _ = gaussianPDFReal 0 1 x / x := by
      rw [hg, integral_const_mul, hftc, hφ]
      ring

/-- **A LARGE RATIO RARELY FLIPS.** For `x > 0`, `Φ(-x) ≤ φ(x)/x = e^{-x²/2}/(x √(2π))`. -/
theorem Phi_neg_le_tail {x : ℝ} (hx : 0 < x) : Phi (-x) ≤ gaussianPDFReal 0 1 x / x := by
  rw [Phi_eq_real_Iio, measureReal_def, gaussian_Iio_neg, ← measureReal_def]
  exact gaussian_tail_le hx

/-- `2.5065 < √(2π) < 2.5067`. -/
theorem sqrt_two_pi_bounds :
    25065 / 10000 < Real.sqrt (2 * Real.pi) ∧ Real.sqrt (2 * Real.pi) < 25067 / 10000 := by
  constructor
  · rw [Real.lt_sqrt (by norm_num)]
    nlinarith [Real.pi_gt_d4]
  · rw [Real.sqrt_lt' (by norm_num)]
    nlinarith [Real.pi_lt_d4]

/-- An upper bound on `φ(t)` from one on `e^{-t²/2}`. -/
theorem pdf_le_of {t U : ℝ} (h : Real.exp (-t ^ 2 / 2) ≤ U) : gaussianPDFReal 0 1 t ≤ U / (25065 / 10000) := by
  rw [gaussianPDFReal_std]
  have hs := sqrt_two_pi_bounds.1
  have hU : 0 ≤ U := (Real.exp_pos _).le.trans h
  calc Real.exp (-t ^ 2 / 2) / Real.sqrt (2 * Real.pi) ≤ U / Real.sqrt (2 * Real.pi) :=
        div_le_div_of_nonneg_right h (Real.sqrt_nonneg _)
    _ ≤ U / (25065 / 10000) := div_le_div_of_nonneg_left hU (by norm_num) hs.le

/-- A lower bound on `φ(t)` from one on `e^{-t²/2}`. -/
theorem pdf_ge_of {t L : ℝ} (hL : 0 ≤ L) (h : L ≤ Real.exp (-t ^ 2 / 2)) :
    L / (25067 / 10000) ≤ gaussianPDFReal 0 1 t := by
  rw [gaussianPDFReal_std]
  have hs := sqrt_two_pi_bounds.2
  have hpos : 0 < Real.sqrt (2 * Real.pi) := Real.sqrt_pos.mpr (by positivity)
  calc L / (25067 / 10000) ≤ L / Real.sqrt (2 * Real.pi) := div_le_div_of_nonneg_left hL hpos hs.le
    _ ≤ Real.exp (-t ^ 2 / 2) / Real.sqrt (2 * Real.pi) := div_le_div_of_nonneg_right h hpos.le

/-- `e^{-y} ≤ U` whenever `1 ≤ U ∑_{i<n} yⁱ/i!` (`y ≥ 0`). -/
theorem exp_neg_le_of_sum {y U : ℝ} (hy : 0 ≤ y) (n : ℕ)
    (h : 1 ≤ U * ∑ i ∈ Finset.range n, y ^ i / i.factorial) : Real.exp (-y) ≤ U := by
  have hE := Real.sum_le_exp_of_nonneg hy n
  have hS : 0 ≤ ∑ i ∈ Finset.range n, y ^ i / i.factorial :=
    Finset.sum_nonneg (fun i _ => div_nonneg (pow_nonneg hy i) (Nat.cast_nonneg _))
  have hU : 0 ≤ U := by
    by_contra hU
    push Not at hU
    nlinarith [mul_nonpos_of_nonpos_of_nonneg hU.le hS]
  have h1 : Real.exp (-y) * Real.exp y = 1 := by rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
  have hp := Real.exp_pos (-y)
  nlinarith [mul_le_mul_of_nonneg_left hE (mul_nonneg hp.le hU)]

/-- `L ≤ e^{-y}` whenever `L (∑_{i<n} yⁱ/i! + yⁿ (n+1)/(n! n)) ≤ 1` (`0 ≤ y ≤ 1`, `L ≥ 0`, `n > 0`). -/
theorem le_exp_neg_of_sum {y L : ℝ} (hy0 : 0 ≤ y) (hy1 : y ≤ 1) (hL : 0 ≤ L) {n : ℕ} (hn : 0 < n)
    (h : L * ((∑ i ∈ Finset.range n, y ^ i / i.factorial) + y ^ n * (n + 1) / (n.factorial * n)) ≤ 1) :
    L ≤ Real.exp (-y) := by
  have hE := Real.exp_bound' hy0 hy1 hn
  have h1 : Real.exp (-y) * Real.exp y = 1 := by rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
  have h2 : L * Real.exp y ≤ 1 := le_trans (mul_le_mul_of_nonneg_left hE hL) h
  have hp := Real.exp_pos (-y)
  nlinarith [mul_le_mul_of_nonneg_left h2 hp.le]

/-- **AT A RATIO NEAR 0.232 THE RACE IS NEARLY A COIN FLIP.** For `0.2318 < r < 0.2320`, `0.407 < Φ(-r) < 0.411`. -/
theorem flip_odds_small {r : ℝ} (h1 : 2318 / 10000 < r) (h2 : r < 2320 / 10000) :
    407 / 1000 < Phi (-r) ∧ Phi (-r) < 411 / 1000 := by
  have hs := sqrt_two_pi_bounds
  constructor
  · -- `Φ(-r) ≥ Φ(-0.2320) ≥ 1/2 - 0.2320/√(2π)`
    have hm := Phi_mono (show -(2320 / 10000 : ℝ) ≤ -r by linarith)
    have hb := (Phi_neg_near_half (show (0 : ℝ) ≤ 2320 / 10000 by norm_num)).1
    have hq : (2320 / 10000 : ℝ) / Real.sqrt (2 * Real.pi) < 2320 / 10000 / (25065 / 10000) :=
      div_lt_div_of_pos_left (by norm_num) (by norm_num) hs.1
    linarith
  · -- `Φ(-r) ≤ Φ(-0.2318) ≤ 1/2 - 0.2318 φ(0.2318)`, with `e^{-y} ≥ 1 - y`
    have hm := Phi_mono (show -r ≤ -(2318 / 10000 : ℝ) by linarith)
    rw [Phi_neg_eq (x := 2318 / 10000) (by norm_num)] at hm
    have hb := (gaussian_Ioc_bounds (le_refl (0 : ℝ)) (show (0 : ℝ) ≤ 2318 / 10000 by norm_num)).1
    rw [sub_zero] at hb
    have he : 1 - (2318 / 10000 : ℝ) ^ 2 / 2 ≤ Real.exp (-(2318 / 10000 : ℝ) ^ 2 / 2) := by
      have := Real.add_one_le_exp (-(2318 / 10000 : ℝ) ^ 2 / 2)
      linarith
    have hp := pdf_ge_of (by norm_num) he
    linarith

/-- **AT A RATIO NEAR 1.16 THE WEAKER UNIT STILL WINS OFTEN.** For `1.159 < r < 1.160`, `0.096 < Φ(-r) < 0.154`
(four-piece bounds on the bell, with Taylor bounds on `e^{-t²/2}`). -/
theorem flip_odds_mid {r : ℝ} (h1 : 1159 / 1000 < r) (h2 : r < 1160 / 1000) :
    96 / 1000 < Phi (-r) ∧ Phi (-r) < 154 / 1000 := by
  constructor
  · -- `Φ(-r) ≥ Φ(-1.16) = 1/2 - (four pieces)`, each piece `≤ 0.29 φ(left end)`
    have hm := Phi_mono (show -(116 / 100 : ℝ) ≤ -r by linarith)
    rw [Phi_neg_eq (x := 116 / 100) (by norm_num),
      gaussian_Ioc_split (show (0 : ℝ) ≤ 29 / 100 by norm_num) (by norm_num),
      gaussian_Ioc_split (show (29 / 100 : ℝ) ≤ 58 / 100 by norm_num) (by norm_num),
      gaussian_Ioc_split (show (58 / 100 : ℝ) ≤ 87 / 100 by norm_num) (by norm_num)] at hm
    have p1 := (gaussian_Ioc_bounds (le_refl (0 : ℝ)) (show (0 : ℝ) ≤ 29 / 100 by norm_num)).2
    have p2 := (gaussian_Ioc_bounds (show (0 : ℝ) ≤ 29 / 100 by norm_num)
      (show (29 / 100 : ℝ) ≤ 58 / 100 by norm_num)).2
    have p3 := (gaussian_Ioc_bounds (show (0 : ℝ) ≤ 58 / 100 by norm_num)
      (show (58 / 100 : ℝ) ≤ 87 / 100 by norm_num)).2
    have p4 := (gaussian_Ioc_bounds (show (0 : ℝ) ≤ 87 / 100 by norm_num)
      (show (87 / 100 : ℝ) ≤ 116 / 100 by norm_num)).2
    have e0 : Real.exp (-(0 : ℝ) ^ 2 / 2) ≤ 1 := by norm_num
    have e1 : Real.exp (-(29 / 100 : ℝ) ^ 2 / 2) ≤ 95883 / 100000 := by
      rw [neg_div]
      exact exp_neg_le_of_sum (by norm_num) 4 (by norm_num [Finset.sum_range_succ, Nat.factorial])
    have e2 : Real.exp (-(58 / 100 : ℝ) ^ 2 / 2) ≤ 84521 / 100000 := by
      rw [neg_div]
      exact exp_neg_le_of_sum (by norm_num) 4 (by norm_num [Finset.sum_range_succ, Nat.factorial])
    have e3 : Real.exp (-(87 / 100 : ℝ) ^ 2 / 2) ≤ 68536 / 100000 := by
      rw [neg_div]
      exact exp_neg_le_of_sum (by norm_num) 4 (by norm_num [Finset.sum_range_succ, Nat.factorial])
    have q0 := pdf_le_of e0
    have q1 := pdf_le_of e1
    have q2 := pdf_le_of e2
    have q3 := pdf_le_of e3
    norm_num at p1 p2 p3 p4 q0 q1 q2 q3 hm ⊢
    linarith
  · -- `Φ(-r) ≤ Φ(-1.159) = 1/2 - (four pieces)`, each piece `≥ width × φ(right end)`
    have hm := Phi_mono (show -r ≤ -(1159 / 1000 : ℝ) by linarith)
    rw [Phi_neg_eq (x := 1159 / 1000) (by norm_num),
      gaussian_Ioc_split (show (0 : ℝ) ≤ 29 / 100 by norm_num) (by norm_num),
      gaussian_Ioc_split (show (29 / 100 : ℝ) ≤ 58 / 100 by norm_num) (by norm_num),
      gaussian_Ioc_split (show (58 / 100 : ℝ) ≤ 87 / 100 by norm_num) (by norm_num)] at hm
    have p1 := (gaussian_Ioc_bounds (le_refl (0 : ℝ)) (show (0 : ℝ) ≤ 29 / 100 by norm_num)).1
    have p2 := (gaussian_Ioc_bounds (show (0 : ℝ) ≤ 29 / 100 by norm_num)
      (show (29 / 100 : ℝ) ≤ 58 / 100 by norm_num)).1
    have p3 := (gaussian_Ioc_bounds (show (0 : ℝ) ≤ 58 / 100 by norm_num)
      (show (58 / 100 : ℝ) ≤ 87 / 100 by norm_num)).1
    have p4 := (gaussian_Ioc_bounds (show (0 : ℝ) ≤ 87 / 100 by norm_num)
      (show (87 / 100 : ℝ) ≤ 1159 / 1000 by norm_num)).1
    have e1 : (95882 / 100000 : ℝ) ≤ Real.exp (-(29 / 100 : ℝ) ^ 2 / 2) := by
      rw [neg_div]
      exact le_exp_neg_of_sum (by norm_num) (by norm_num) (by norm_num) (n := 4) (by norm_num)
        (by norm_num [Finset.sum_range_succ, Nat.factorial])
    have e2 : (84517 / 100000 : ℝ) ≤ Real.exp (-(58 / 100 : ℝ) ^ 2 / 2) := by
      rw [neg_div]
      exact le_exp_neg_of_sum (by norm_num) (by norm_num) (by norm_num) (n := 4) (by norm_num)
        (by norm_num [Finset.sum_range_succ, Nat.factorial])
    have e3 : (68485 / 100000 : ℝ) ≤ Real.exp (-(87 / 100 : ℝ) ^ 2 / 2) := by
      rw [neg_div]
      exact le_exp_neg_of_sum (by norm_num) (by norm_num) (by norm_num) (n := 4) (by norm_num)
        (by norm_num [Finset.sum_range_succ, Nat.factorial])
    have e4 : (51065 / 100000 : ℝ) ≤ Real.exp (-(1159 / 1000 : ℝ) ^ 2 / 2) := by
      rw [neg_div]
      exact le_exp_neg_of_sum (by norm_num) (by norm_num) (by norm_num) (n := 4) (by norm_num)
        (by norm_num [Finset.sum_range_succ, Nat.factorial])
    have q1 := pdf_ge_of (by norm_num) e1
    have q2 := pdf_ge_of (by norm_num) e2
    have q3 := pdf_ge_of (by norm_num) e3
    have q4 := pdf_ge_of (by norm_num) e4
    norm_num at p1 p2 p3 p4 q1 q2 q3 q4 hm ⊢
    linarith

/-- **AT A RATIO ABOVE 2.318 THE WEAKER UNIT RARELY WINS.** For `r > 2.318`, `Φ(-r) < 0.012` (the Mills-ratio tail). -/
theorem flip_odds_large {r : ℝ} (h1 : 2318 / 1000 < r) : Phi (-r) < 12 / 1000 := by
  have hm := Phi_mono (show -r ≤ -(2318 / 1000 : ℝ) by linarith)
  have ht := Phi_neg_le_tail (show (0 : ℝ) < 2318 / 1000 by norm_num)
  have e : Real.exp (-(2318 / 1000 : ℝ) ^ 2 / 2) ≤ 686 / 10000 := by
    rw [neg_div]
    exact exp_neg_le_of_sum (by norm_num) 8 (by norm_num [Finset.sum_range_succ, Nat.factorial])
  have q := pdf_le_of e
  have hq : gaussianPDFReal 0 1 (2318 / 1000) / (2318 / 1000) ≤ 686 / 10000 / (25065 / 10000) / (2318 / 1000) :=
    div_le_div_of_nonneg_right q (by norm_num)
  norm_num at hq ht hm ⊢
  linarith

/-- **THE ORGANISM'S ODDS, AS THEOREMS.** The continuum fair-start flip probability `Φ(-ρ)` at `μ = 9`, `σ² = 1/5`,
`δ = 22 g`: at a 1% gap the weaker sibling wins between 40.7% and 41.1% of races; at a 5% gap between 9.6% and 15.4%;
at a 10% gap under 1.2% (table values 40.8%, 12.3%, 1.0%). -/
theorem organism_flip_odds :
    (407 / 1000 < Phi (-fairRatio (22 * (1 / 100)) 9 (Real.sqrt (1 / 5))) ∧
      Phi (-fairRatio (22 * (1 / 100)) 9 (Real.sqrt (1 / 5))) < 411 / 1000) ∧
    (96 / 1000 < Phi (-fairRatio (22 * (1 / 20)) 9 (Real.sqrt (1 / 5))) ∧
      Phi (-fairRatio (22 * (1 / 20)) 9 (Real.sqrt (1 / 5))) < 154 / 1000) ∧
    Phi (-fairRatio (22 * (1 / 10)) 9 (Real.sqrt (1 / 5))) < 12 / 1000 := by
  obtain ⟨-, -, ⟨r1a, r1b⟩, ⟨r5a, r5b⟩, ⟨r10a, -⟩⟩ := organism_race_odds 0
  exact ⟨flip_odds_small r1a r1b, flip_odds_mid r5a r5b, flip_odds_large r10a⟩

/-! ## Bounded theorem-graph surface -/

def node_raceWalk_eq : NodeMeta :=
  { decl := ``raceWalk_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "THE n-STEP SOLUTION of the race recursion d_(k+1) = a d_k + c + s xi_k: for a != 1, d_n = a^n d_0 + c (a^n - 1)/(a - 1) + s sum_(k<n) a^(n-1-k) xi_k (the quiet bell plus a deterministic drift)",
    paper := "RaceNoise.lean; QuietBellClosedForm.lean (walk_eq)" }

def node_raceWalk_hasLaw : NodeMeta :=
  { decl := ``raceWalk_hasLaw, rung := 0, kind := .proven, root := .mathematics,
    title := "With independent standard Gaussian noises the race lead after n steps has law N(mean_n, s^2 V_n), mean_n = a^n d_0 + c sum_(j<n) a^j = a^n d_0 + c (a^n - 1)/(a - 1) for a != 1",
    paper := "RaceNoise.lean; QuietBellClosedForm.lean (walk_hasLaw, V)" }

def node_flip_prob_eq : NodeMeta :=
  { decl := ``flip_prob_eq, rung := 0, kind := .proven, root := .mathematics,
    title := "THE FLIP PROBABILITY AT STEP n: for s != 0 and n >= 1, P(d_n < 0) is the standard Gaussian measure of (-inf, -mean_n/(|s| sqrt V_n)), that is Phi(-ratio_n) (flip_prob_eq_Phi)",
    paper := "RaceNoise.lean" }

def node_ratio_tendsto : NodeMeta :=
  { decl := ``ratio_tendsto, rung := 0, kind := .proven, root := .mathematics,
    title := "THE SIGN IS FIXED EARLY: for a > 1 the decision ratio mean_n/(|s| sqrt V_n), a smooth function of a^-n, converges to (d_0 + c/(a - 1)) sqrt(a^2 - 1)/|s|",
    paper := "RaceNoise.lean" }

def node_ratio_fair_start : NodeMeta :=
  { decl := ``ratio_fair_start, rung := 0, kind := .proven, root := .mathematics,
    title := "From a fair start the decision ratio is its limit times sqrt((1 - a^-n)/(1 + a^-n)): within 1% once a^-n <= 1/100, about 5/mu of race time",
    paper := "RaceNoise.lean" }

def node_flip_prob_tendsto : NodeMeta :=
  { decl := ``flip_prob_tendsto, rung := 0, kind := .proven, root := .mathematics,
    title := "THE FLIP PROBABILITY'S LIMIT: for a > 1 and s != 0, P(d_n < 0) tends to the standard Gaussian measure of (-inf, -(d_0 + c/(a - 1)) sqrt(a^2 - 1)/|s|) (flip_prob_tendsto_Phi: to Phi of that)",
    paper := "RaceNoise.lean" }

def node_ratio_continuum : NodeMeta :=
  { decl := ``ratio_continuum, rung := 0, kind := .proven, root := .mathematics,
    title := "THE CONTINUUM LIMIT: with a = 1 + mu Delta, c = delta Delta, s = sigma sqrt Delta the limit ratio is exactly (d_0 + delta/mu) sqrt(mu (2 + mu Delta))/sigma and tends to (d_0 + delta/mu) sqrt(2 mu)/sigma as Delta -> 0+",
    paper := "RaceNoise.lean" }

def node_flip_prob_continuum : NodeMeta :=
  { decl := ``flip_prob_continuum, rung := 0, kind := .proven, root := .mathematics,
    title := "As the step goes to 0 the limit flip probability tends to Phi(-(d_0 + delta/mu) sqrt(2 mu)/sigma), and from a fair start to Phi(-delta sqrt(2/mu)/sigma): a soft argmax over drives with temperature set by sigma and mu",
    paper := "RaceNoise.lean; v15/DESIGN.md 11.206" }

def node_fair_ratio : NodeMeta :=
  { decl := ``fair_ratio, rung := 0, kind := .proven, root := .mathematics,
    title := "THE FAIR START: at d_0 = 0 the continuum ratio is delta sqrt(2/mu)/sigma (discrete_fair_ratio: times sqrt(1 + mu Delta/2) at a finite step Delta)",
    paper := "RaceNoise.lean" }

def node_ratio_mono_gap : NodeMeta :=
  { decl := ``ratio_mono_gap, rung := 0, kind := .proven, root := .mathematics,
    title := "The fair-start ratio delta sqrt(2/mu)/sigma is strictly increasing in the drive gap delta",
    paper := "RaceNoise.lean" }

def node_ratio_anti_noise : NodeMeta :=
  { decl := ``ratio_anti_noise, rung := 0, kind := .proven, root := .mathematics,
    title := "For a positive gap the fair-start ratio is strictly decreasing in the noise sigma > 0",
    paper := "RaceNoise.lean" }

def node_ratio_anti_rate : NodeMeta :=
  { decl := ``ratio_anti_rate, rung := 0, kind := .proven, root := .mathematics,
    title := "A FASTER RACE IS A NOISIER ONE: for a positive gap the fair-start ratio is strictly decreasing in the race rate mu > 0: a faster winner-take-all freezes the early noise before the gap acts",
    paper := "RaceNoise.lean; RaceLead.lean (race_diff_factor)" }

def node_temperature_lever : NodeMeta :=
  { decl := ``temperature_lever, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism/dynamics.py noise_size = sqrt(2 TEMP DT temperature_scale) in each quadrature of every unit, drawn independently per unit (so the lead of two units has variance rate 4 T tau)"],
    title := "THE TEMPERATURE LEVER: with sigma^2 = 4 T tau the fair-start ratio is delta sqrt(1/(2 mu T tau)); scaling the temperature by tau divides it by sqrt tau, and halving the temperature multiplies it by sqrt 2",
    paper := "RaceNoise.lean; organism/dynamics.py; organism/substrate.py (temperature_scale)" }

def node_incumbent_threshold : NodeMeta :=
  { decl := ``incumbent_threshold, rung := 0, kind := .proven, root := .mathematics,
    title := "THE INCUMBENCY MARGIN IS THE 50% POINT: the continuum limit probability that the unit stronger by delta loses is below 1/2 exactly when its head start exceeds -delta/mu, RaceLead's deterministic incumbency threshold",
    paper := "RaceNoise.lean; RaceLead.lean (incumbency_margin, challenger_overtakes); v15/DESIGN.md 11.35" }

def node_Phi_neg_near_half : NodeMeta :=
  { decl := ``Phi_neg_near_half, rung := 0, kind := .proven, root := .mathematics,
    title := "A SMALL RATIO IS NEARLY A COIN FLIP: for x >= 0, 1/2 - x/sqrt(2 pi) <= Phi(-x) <= 1/2 - x e^(-x^2/2)/sqrt(2 pi)",
    paper := "RaceNoise.lean" }

def node_Phi_neg_le_tail : NodeMeta :=
  { decl := ``Phi_neg_le_tail, rung := 0, kind := .proven, root := .mathematics,
    title := "The Mills-ratio bound: for x > 0, Phi(-x) <= phi(x)/x = e^(-x^2/2)/(x sqrt(2 pi))",
    paper := "RaceNoise.lean" }

def node_lit_rate_at_threshold : NodeMeta :=
  { decl := ``lit_rate_at_threshold, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism/body.py EXCITABILITY_HIDDEN = -0.2, cubic and quintic 1, UNITS_PER_REGISTER = 2; substrate.py LATERAL_STRENGTH = 4.0 and LIT_THRESHOLD = 2 x 0.526^2 (kappa = 4 lam = 16 with a register's two units moving together; RaceLead.lit_tie_window)"],
    title := "The lit race rate of two tied units at the switching amplitude is 4/5 + 30 r_th^2 = 79/5 - 3 sqrt 5 = 9.09, between 9 and 9.1: the receipt mu = 9",
    paper := "RaceNoise.lean; RaceLead.lean (lit_tie_window, race_diff_lit)" }

def node_organism_race_odds : NodeMeta :=
  { decl := ``organism_race_odds, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism/body.py TEMP = 0.05: sigma^2 = 4 TEMP = 1/5 for the difference of two units' in-phase amplitudes",
                "receipt: DESIGN 11.63 (RaceCrossing), the home register's drive is about 22 once the senses are up",
                "receipt: the lit race rate mu = 9 (lit_rate_at_threshold: 9.09 at a tie at the switching amplitude)",
                "modelling correspondence: the lead is linearized at a constant race rate mu, from a fair start (d_0 = 0)"],
    title := "THE ORGANISM'S RACE ODDS: at mu = 9 and sigma^2 = 1/5 siblings driven at 22 and 22(1 + g) have fair-start ratio 22 g sqrt(10/9) = 23.2 g: 0.232 at a 1% gap, 1.16 at 5%, 2.32 at 10% (organism_ratio: 22 g sqrt(10/mu))",
    paper := "RaceNoise.lean; RaceLead.lean; RaceCrossing.lean; v15/DESIGN.md 11.63, 11.206" }

def node_organism_step_factor : NodeMeta :=
  { decl := ``organism_step_factor, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism/body.py DT = 0.01; organism/dynamics.py advances the body by an Euler-Maruyama step"],
    title := "At the organism's step DT = 1/100 the discrete fair-start ratio is the continuum one times sqrt(209/200), about 1.022: the finite step makes the race 2.2% less noisy",
    paper := "RaceNoise.lean; organism/dynamics.py" }

def node_organism_flip_odds : NodeMeta :=
  { decl := ``organism_flip_odds, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism/body.py TEMP = 0.05: sigma^2 = 4 TEMP = 1/5 for the difference of two units' in-phase amplitudes",
                "receipt: DESIGN 11.63 (RaceCrossing), the home register's drive is about 22 once the senses are up",
                "receipt: the lit race rate mu = 9 (lit_rate_at_threshold: 9.09 at a tie at the switching amplitude)",
                "modelling correspondence: the lead is linearized at a constant race rate mu, from a fair start (d_0 = 0), in the continuum limit; the winner is the sign of the lead",
                "receipt: SiblingFold.organism_ceiling, same-key siblings sit within 1-2% of the bar (bar/D in (1.01, 1.02))"],
    title := "THE ORGANISM'S ODDS: from a fair start at mu = 9, sigma^2 = 1/5 the weaker sibling's limit win probability is in (0.407, 0.411) at a 1% drive gap, in (0.096, 0.154) at 5%, below 0.012 at 10%: sibling races at 1-2% gaps are near coin flips",
    paper := "RaceNoise.lean; SiblingFold.lean; v15/DESIGN.md 11.206; docs/LEAN_ATLAS_2026-11-07.md (c8, c11, f5)" }

end Foundation.Rung0.RaceNoise
