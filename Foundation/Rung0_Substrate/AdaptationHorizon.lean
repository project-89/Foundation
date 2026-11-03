/-
Rung 0 (a substrate design, stated over its own representation) — THE SLOW AVERAGE, NOT THE BELL, SETS HOW FAR BACK A
STRIKE CAN BE READ; AN AVERAGE PER BAND, ON THE BAND'S OWN CLOCK, RESTORES THE REACH.

DESIGN 11.157 and 11.180-11.185. The organism reads each bell as its amplitude's DEVIATION from a slow running average
of that amplitude (organism.py `_gain_onset`: the reading takes `amp - amp_mean` first, then `amp_mean` moves
`1/CONTEXT_ADAPT` of the way to `amp`; CONTEXT_ADAPT = 100 presentations, one clock for every band). HabitClock.lean
solves the continuous-time law (the deviation's zero crossing); this file states the discrete per-onset update the
organism runs and bounds, both ways, how long a strike stays readable above the reading's floor.

THE MODEL (all reals; amplitudes measured from the bell's resting level, where its average had settled). A strike raises
the bell's amplitude by `A > 0`; the bell then keeps the factor `ρ ∈ [0, 1]` of its excess per presentation
(`ρ = e^{-rate}`; slow bands have `ρ` close to 1): `x 0 = A`, `x (n + 1) = ρ x n`. The slow average of the excess
starts at 0 and moves the fraction `α` of the way per onset (`α = 1/100` as built): `m 0 = 0`,
`m (n + 1) = m n + α (x n - m n)`. The reading sees `d n = x n - m n` at the `n`-th onset after the strike (`n = 0` is
the first onset that reads it, so a strike made during the presentation `D` back is read at `n = D - 1`). The strike is
READABLE at onset `n` while `d n` reaches the floor `θ > 0` (3 thermal spreads; a strike taken as about 18, so `A/θ` is
about 6).

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `dev_succ` (THE RECURSION): `d (n + 1) = (1 - α) d n - (1 - ρ) x n`.
* `deviation_le` (THE ADAPTATION HORIZON): for every `ρ ∈ [0, 1]` and `α ≤ 1`, `d n ≤ (1 - α)^n A`: the deviation fades
  at least as fast as the average adapts, however slow the bell.
* `tight_when_permanent`: a bell that never decays (`ρ = 1`) is read at exactly `(1 - α)^n A`: the bound is attained,
  so the slow average alone erases even a permanent strike.
* `dev_le_excess`, `dev_le_min` (THE BELL'S OWN BOUND): `d n ≤ x n = ρ^n A`, hence `d n ≤ min(ρ, 1 - α)^n A`: the
  faster of the two clocks caps the fade.
* `readable_pow_ge`, `readable_horizon`: a readable strike has `(1 - α)^n ≥ θ/A`, so `n ≤ log(A/θ)/(-log(1 - α))`.
* `readable_horizon_le` (THE CAP): `n ≤ log(A/θ)/α`: the average's time constant times the log of the strike-to-floor
  ratio, whatever the bell. `bell_horizon_le`: with `ρ = e^{-r}` also `r n ≤ log(A/θ)` (the bell's own cap).
* `dev_ge`, `readable_of_lt` (THE FLOOR OF THE REACH): `d n ≥ (1 - n (α + 1 - ρ)) A`, so every `n` with
  `n (α + 1 - ρ) < 1 - θ/A` is read strictly above the floor.
* `as_built_horizon` (AS BUILT: `α = 1/100`, a strike of at most six floors): no strike on any bell, however slow, is
  readable at onset 179 or later (`(99/100)^179 < 1/6`; a strike 180 or more presentations back), and a permanent bell
  struck at six floors is still readable at onset 178 (`1/6 < (99/100)^178`; 179 back): the wall stands at onset 179
  exactly, set by the average alone (for other ratios it moves as about `100 log(A/θ)`, `readable_horizon_le`).
* `per_band_reach` (PER-BAND AVERAGES RESTORE THE REACH): a band of rate `r` (`ρ = e^{-r}`, timescale `T = 1/r`) whose
  own average adapts at `α = r/c` (`c ≥ r`) reads the strike at every onset `n` with `n r (1 + c) < c (1 - θ/A)`, i.e.
  every `n < (1 - θ/A) c T/(1 + c)`, and no readable `n` exceeds `T log(A/θ)` (the bell) or `c T log(A/θ)` (the
  average): both bounds are proportional to the band's own timescale.
* `as_built_slowest_band` (the slowest band, effective e-fold 486 presentations; `c = 3`, DESIGN 11.157's `κ = 1/3`): on
  its own clock the slowest band reads a strike of at least six floors at every onset `n ≤ 303`, past the shared wall
  (179); and a strike of at least five halves of a floor (the floor raised by the slower average: SCOPE) at every
  `n ≤ 218`, still past it.
* Helpers: `excess_eq` (`x n = ρ^n A`), `excess_nonneg`, `avg_nonneg`, `avg_le` (`m n ≤ n α A`), `log_ratio`.

SCOPE (what is NOT shown): one strike, no other strikes on the same bell (later strikes add linearly but are not
treated); the bell's resting level fixed and its average settled there before the strike (so the resting level drops
out); the floor `θ` fixed and no thermal noise on the deviation (noise ends the readable span earlier); the continuous
decay between onsets replaced by its per-presentation factor; the average updated once per onset, after the reading
(as organism.py does). The pools, loss-channel weights and normalization that act on `d n` (BankReadingHorizon,
CenteredReading) are not modelled. A band's own slower average also follows less of the thermal noise, so the
deviation's thermal spread, and a floor kept at three spreads, rise: for the slowest band at `c = 3` by about 1.6-2.1
times (organism.py's `_thermal_sd` with the band's clock for CONTEXT_ADAPT, the rates nominal or effective), so its
strike-to-floor ratio falls from about 6 to about 3 (hence the five halves in `as_built_slowest_band`). Whether
per-band adaptation lets the organism learn at depth is an experiment, not a theorem here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.AdaptationHorizon

open Foundation.Meta
open Real

/-- The strike's excess over the bell's resting level at the `n`-th onset after a strike of size `A` (`n = 0` the first),
the bell keeping the factor `ρ` per presentation. -/
def excess (A ρ : ℝ) : ℕ → ℝ
  | 0 => A
  | n + 1 => ρ * excess A ρ n

/-- The slow average of the excess: it starts at 0 and, after each onset's reading, moves the fraction `α` of the way to
the excess. -/
def avg (A ρ α : ℝ) : ℕ → ℝ
  | 0 => 0
  | n + 1 => avg A ρ α n + α * (excess A ρ n - avg A ρ α n)

/-- The deviation the reading sees at the `n`-th onset after the strike. -/
def dev (A ρ α : ℝ) (n : ℕ) : ℝ := excess A ρ n - avg A ρ α n

/-- The excess in closed form: `ρ^n A`. -/
theorem excess_eq (A ρ : ℝ) (n : ℕ) : excess A ρ n = ρ ^ n * A := by
  induction n with
  | zero => simp [excess]
  | succ n ih => simp only [excess, ih, pow_succ]; ring

/-- A non-negative strike on a bell with `ρ ≥ 0` keeps a non-negative excess. -/
theorem excess_nonneg {A ρ : ℝ} (hA : 0 ≤ A) (hρ : 0 ≤ ρ) (n : ℕ) : 0 ≤ excess A ρ n := by
  rw [excess_eq]; positivity

/-- **THE RECURSION.** `d (n + 1) = (1 - α) d n - (1 - ρ) x n`: the average takes `α` of the deviation, the bell's decay
takes `1 - ρ` of the excess. -/
theorem dev_succ (A ρ α : ℝ) (n : ℕ) :
    dev A ρ α (n + 1) = (1 - α) * dev A ρ α n - (1 - ρ) * excess A ρ n := by
  simp only [dev, excess, avg]; ring

/-- **THE ADAPTATION HORIZON.** Whatever the bell's factor `ρ ∈ [0, 1]`, the deviation is at most `(1 - α)^n A`: it
fades at least as fast as the slow average adapts, however slow the bell. -/
theorem deviation_le {A ρ α : ℝ} (hA : 0 ≤ A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα1 : α ≤ 1) (n : ℕ) :
    dev A ρ α n ≤ (1 - α) ^ n * A := by
  induction n with
  | zero => simp [dev, excess, avg]
  | succ n ih =>
    rw [dev_succ, pow_succ]
    have h1 : 0 ≤ (1 - ρ) * excess A ρ n := mul_nonneg (by linarith) (excess_nonneg hA hρ0 n)
    have h2 : (1 - α) * dev A ρ α n ≤ (1 - α) * ((1 - α) ^ n * A) := mul_le_mul_of_nonneg_left ih (by linarith)
    linarith

/-- **TIGHT WHEN PERMANENT.** A bell that never decays (`ρ = 1`) is read at exactly `(1 - α)^n A`: the bound is
attained, and the slow average alone erases even a permanent strike. -/
theorem tight_when_permanent (A α : ℝ) (n : ℕ) : dev A 1 α n = (1 - α) ^ n * A := by
  induction n with
  | zero => simp [dev, excess, avg]
  | succ n ih => rw [dev_succ, ih, pow_succ]; ring

/-- The average of a non-negative excess stays non-negative (for `0 ≤ α ≤ 1`). -/
theorem avg_nonneg {A ρ α : ℝ} (hA : 0 ≤ A) (hρ : 0 ≤ ρ) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) (n : ℕ) :
    0 ≤ avg A ρ α n := by
  induction n with
  | zero => simp [avg]
  | succ n ih =>
    have h1 := mul_nonneg (sub_nonneg.mpr hα1) ih
    have h2 := mul_nonneg hα0 (excess_nonneg hA hρ n)
    simp only [avg]
    linarith

/-- **THE BELL'S OWN BOUND.** The deviation is at most the excess itself, `ρ^n A`. -/
theorem dev_le_excess {A ρ α : ℝ} (hA : 0 ≤ A) (hρ : 0 ≤ ρ) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) (n : ℕ) :
    dev A ρ α n ≤ ρ ^ n * A := by
  unfold dev
  rw [← excess_eq]
  linarith [avg_nonneg hA hρ hα0 hα1 n]

/-- **THE FASTER CLOCK CAPS THE FADE.** `d n ≤ min(ρ, 1 - α)^n A`. -/
theorem dev_le_min {A ρ α : ℝ} (hA : 0 ≤ A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) (n : ℕ) :
    dev A ρ α n ≤ (min ρ (1 - α)) ^ n * A := by
  rcases min_choice ρ (1 - α) with h | h <;> rw [h]
  · exact dev_le_excess hA hρ0 hα0 hα1 n
  · exact deviation_le hA hρ0 hρ1 hα1 n

/-- A readable strike (`θ ≤ d n`, `A > 0`) has `(1 - α)^n ≥ θ/A`. -/
theorem readable_pow_ge {A ρ α θ : ℝ} (hA : 0 < A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα1 : α ≤ 1) {n : ℕ}
    (hθ : θ ≤ dev A ρ α n) : θ / A ≤ (1 - α) ^ n := by
  rw [div_le_iff₀ hA]
  exact hθ.trans (deviation_le hA.le hρ0 hρ1 hα1 n)

/-- `log (A/θ) = -log (θ/A)`. -/
theorem log_ratio (A θ : ℝ) : log (A / θ) = -log (θ / A) := by rw [← Real.log_inv, inv_div]

/-- **THE READABLE HORIZON.** For `0 < α < 1`, a strike readable at onset `n` has `n ≤ log(A/θ)/(-log(1 - α))`. -/
theorem readable_horizon {A ρ α θ : ℝ} (hθ0 : 0 < θ) (hA : 0 < A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα0 : 0 < α)
    (hα1 : α < 1) {n : ℕ} (hθ : θ ≤ dev A ρ α n) : (n : ℝ) ≤ log (A / θ) / (-log (1 - α)) := by
  have h1 := Real.log_le_log (div_pos hθ0 hA) (readable_pow_ge hA hρ0 hρ1 hα1.le hθ)
  rw [Real.log_pow] at h1
  have hl : log (1 - α) < 0 := Real.log_neg (by linarith) (by linarith)
  rw [le_div_iff₀ (by linarith), log_ratio]
  linarith

/-- **THE CAP.** For `0 < α ≤ 1`, a strike readable at onset `n` has `n ≤ log(A/θ)/α`: the average's time constant
`1/α` times the log of the strike-to-floor ratio, whatever the bell. -/
theorem readable_horizon_le {A ρ α θ : ℝ} (hθ0 : 0 < θ) (hA : 0 < A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα0 : 0 < α)
    (hα1 : α ≤ 1) {n : ℕ} (hθ : θ ≤ dev A ρ α n) : (n : ℝ) ≤ log (A / θ) / α := by
  have h2 : (1 - α) ^ n ≤ exp (-(α * n)) := by
    calc (1 - α) ^ n ≤ (exp (-α)) ^ n :=
          pow_le_pow_left₀ (by linarith) (by linarith [Real.add_one_le_exp (-α)]) n
      _ = exp (-(α * n)) := by rw [← Real.exp_nat_mul, show (n : ℝ) * -α = -(α * n) by ring]
  have h1 := Real.log_le_log (div_pos hθ0 hA) ((readable_pow_ge hA hρ0 hρ1 hα1 hθ).trans h2)
  rw [Real.log_exp] at h1
  rw [le_div_iff₀ hα0, log_ratio]
  linarith

/-- **THE BELL'S OWN CAP.** With `ρ = e^{-r}`, a strike readable at onset `n` has `r n ≤ log(A/θ)`. -/
theorem bell_horizon_le {A r α θ : ℝ} (hθ0 : 0 < θ) (hA : 0 < A) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) {n : ℕ}
    (hθ : θ ≤ dev A (exp (-r)) α n) : r * n ≤ log (A / θ) := by
  have h2 : θ / A ≤ exp (-(r * n)) := by
    rw [div_le_iff₀ hA]
    calc θ ≤ (exp (-r)) ^ n * A := hθ.trans (dev_le_excess hA.le (exp_pos _).le hα0 hα1 n)
      _ = exp (-(r * n)) * A := by rw [← Real.exp_nat_mul, show (n : ℝ) * -r = -(r * n) by ring]
  have h1 := Real.log_le_log (div_pos hθ0 hA) h2
  rw [Real.log_exp] at h1
  rw [log_ratio]
  linarith

/-- The average gains at most `α A` per onset: `m n ≤ n α A`. -/
theorem avg_le {A ρ α : ℝ} (hA : 0 ≤ A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) (n : ℕ) :
    avg A ρ α n ≤ n * α * A := by
  induction n with
  | zero => simp [avg]
  | succ n ih =>
    have hx : excess A ρ n ≤ A := by
      rw [excess_eq]; exact mul_le_of_le_one_left hA (pow_le_one₀ hρ0 hρ1)
    have h1 := mul_nonneg hα0 (avg_nonneg hA hρ0 hα0 hα1 n)
    have h2 := mul_le_mul_of_nonneg_left hx hα0
    simp only [avg]
    push_cast
    linarith

/-- **THE FLOOR OF THE REACH.** `d n ≥ (1 - n (α + 1 - ρ)) A`: the bell loses at most `1 - ρ` of the strike per
presentation (Bernoulli's inequality) and the average gains at most `α` of it. -/
theorem dev_ge {A ρ α : ℝ} (hA : 0 ≤ A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) (n : ℕ) :
    (1 - n * (α + (1 - ρ))) * A ≤ dev A ρ α n := by
  have hb : 1 + n * (ρ - 1) ≤ ρ ^ n := by
    have h := one_add_mul_le_pow (show (-2 : ℝ) ≤ ρ - 1 by linarith) n
    rwa [show (1 : ℝ) + (ρ - 1) = ρ by ring] at h
  have hx : (1 + n * (ρ - 1)) * A ≤ excess A ρ n := by
    rw [excess_eq]; exact mul_le_mul_of_nonneg_right hb hA
  have hm := avg_le hA hρ0 hρ1 hα0 hα1 n
  unfold dev
  linarith

/-- **READABLE.** Every `n` with `n (α + 1 - ρ) < 1 - θ/A` is read strictly above the floor. -/
theorem readable_of_lt {A ρ α θ : ℝ} (hA : 0 < A) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1) (hα0 : 0 ≤ α) (hα1 : α ≤ 1)
    {n : ℕ} (h : n * (α + (1 - ρ)) < 1 - θ / A) : θ < dev A ρ α n := by
  have h1 := dev_ge hA.le hρ0 hρ1 hα0 hα1 n
  have h2 : θ < (1 - n * (α + (1 - ρ))) * A := by
    rw [← div_lt_iff₀ hA]; linarith
  linarith

/-- **AS BUILT: THE WALL AT 179.** With the shared clock (`α = 1/100`) and a strike of at most six floors
(`0 ≤ A ≤ 6θ`), no bell, however slow (`ρ ∈ [0, 1]`), is readable at onset 179 or later (a strike 180 or more
presentations back); and a permanent bell struck at six floors is still readable at onset 178 (179 back). -/
theorem as_built_horizon {θ : ℝ} (hθ : 0 < θ) :
    (∀ (A ρ : ℝ) (n : ℕ), 0 ≤ A → A ≤ 6 * θ → 0 ≤ ρ → ρ ≤ 1 → 179 ≤ n → dev A ρ (1 / 100) n < θ) ∧
      θ < dev (6 * θ) 1 (1 / 100) 178 := by
  refine ⟨fun A ρ n hA0 hA6 hρ0 hρ1 hn => ?_, ?_⟩
  · calc dev A ρ (1 / 100) n ≤ (1 - 1 / 100) ^ n * A := deviation_le hA0 hρ0 hρ1 (by norm_num) n
      _ ≤ (1 - 1 / 100) ^ 179 * A :=
          mul_le_mul_of_nonneg_right (pow_le_pow_of_le_one (by norm_num) (by norm_num) hn) hA0
      _ ≤ (1 - 1 / 100) ^ 179 * (6 * θ) := mul_le_mul_of_nonneg_left hA6 (pow_nonneg (by norm_num) _)
      _ < 1 / 6 * (6 * θ) := mul_lt_mul_of_pos_right (by norm_num) (by linarith)
      _ = θ := by ring
  · rw [tight_when_permanent]
    calc θ = 1 / 6 * (6 * θ) := by ring
      _ < (1 - 1 / 100) ^ 178 * (6 * θ) := mul_lt_mul_of_pos_right (by norm_num) (by linarith)

/-- **PER-BAND AVERAGES RESTORE THE REACH.** A band of rate `r > 0` (its bell keeps `e^{-r}` per presentation; timescale
`T = 1/r`) whose own average adapts at `α = r/c` (`0 < c`, `r ≤ c`) reads strictly above the floor every `n` with
`n r (1 + c) < c (1 - θ/A)` (that is, `n < (1 - θ/A) c T/(1 + c)`), and every readable `n` has `r n ≤ log(A/θ)` and
`r n ≤ c log(A/θ)` (`n ≤ T log(A/θ)`, `n ≤ c T log(A/θ)`): the reach is proportional to the band's own timescale. -/
theorem per_band_reach {A θ r c : ℝ} (hθ : 0 < θ) (hA : 0 < A) (hr : 0 < r) (hc : 0 < c) (hrc : r ≤ c) :
    (∀ n : ℕ, (n : ℝ) * r * (1 + c) < c * (1 - θ / A) → θ < dev A (exp (-r)) (r / c) n) ∧
      (∀ n : ℕ, θ ≤ dev A (exp (-r)) (r / c) n → r * n ≤ log (A / θ) ∧ r * n ≤ c * log (A / θ)) := by
  have hα0 : 0 < r / c := div_pos hr hc
  have hα1 : r / c ≤ 1 := (div_le_one hc).mpr hrc
  have hρ0 : 0 ≤ exp (-r) := (exp_pos _).le
  have hρ1 : exp (-r) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have hρr : 1 - exp (-r) ≤ r := by linarith [Real.add_one_le_exp (-r)]
  have hcr : c * (r / c) = r := mul_div_cancel₀ r hc.ne'
  refine ⟨fun n hn => readable_of_lt hA hρ0 hρ1 hα0.le hα1 ?_, fun n hn => ⟨bell_horizon_le hθ hA hα0.le hα1 hn, ?_⟩⟩
  · refine lt_of_mul_lt_mul_left ?_ hc.le
    have e : c * ((n : ℝ) * (r / c + (1 - exp (-r)))) = n * (c * (r / c)) + c * n * (1 - exp (-r)) := by ring
    rw [e, hcr]
    have h2 : c * n * (1 - exp (-r)) ≤ c * n * r := mul_le_mul_of_nonneg_left hρr (mul_nonneg hc.le (Nat.cast_nonneg n))
    linarith
  · have h := readable_horizon_le hθ hA hρ0 hρ1 hα0 hα1 hn
    rw [le_div_iff₀ hα0] at h
    have e : c * ((n : ℝ) * (r / c)) = r * n := by rw [mul_left_comm, hcr, mul_comm]
    calc r * (n : ℝ) = c * (n * (r / c)) := e.symm
      _ ≤ c * log (A / θ) := mul_le_mul_of_nonneg_left h hc.le

/-- **AS BUILT, THE SLOWEST BAND ON ITS OWN CLOCK.** The slowest band (effective e-fold 486 presentations, DESIGN
11.157; `r = 1/486`) with its own average at `c = 3` (DESIGN 11.157's `κ = 1/3` in HabitClock's `α = κ r`:
`α = 1/1458`) reads a strike of at least six floors strictly above the floor at every onset `n ≤ 303`, past the shared
clock's wall at 179 (`as_built_horizon`); and, the floor raised by the band's slower average (SCOPE), a strike of at
least five halves of a floor at every onset `n ≤ 218`, still past it. -/
theorem as_built_slowest_band {A θ : ℝ} (hθ : 0 < θ) :
    (6 * θ ≤ A → ∀ n : ℕ, n ≤ 303 → θ < dev A (exp (-(1 / 486))) ((1 / 486) / 3) n) ∧
      (5 / 2 * θ ≤ A → ∀ n : ℕ, n ≤ 218 → θ < dev A (exp (-(1 / 486))) ((1 / 486) / 3) n) := by
  have reach : ∀ q : ℝ, 0 < A → θ / A ≤ q → ∀ n : ℕ, (n : ℝ) * (1 / 486) * (1 + 3) < 3 * (1 - q) →
      θ < dev A (exp (-(1 / 486))) ((1 / 486) / 3) n := fun q hA hq n hn =>
    (per_band_reach (r := 1 / 486) (c := 3) hθ hA (by norm_num) (by norm_num) (by norm_num)).1 n (by linarith)
  refine ⟨fun hA n hn => reach (1 / 6) (by linarith) ?_ n ?_, fun hA n hn => reach (2 / 5) (by linarith) ?_ n ?_⟩
  · rw [div_le_iff₀ (show (0 : ℝ) < A by linarith)]; linarith
  · have : (n : ℝ) ≤ 303 := by exact_mod_cast hn
    linarith
  · rw [div_le_iff₀ (show (0 : ℝ) < A by linarith)]; linarith
  · have : (n : ℝ) ≤ 218 := by exact_mod_cast hn
    linarith

/-! ## Bounded theorem-graph surface -/

def node_deviation_le : NodeMeta :=
  { decl := ``deviation_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A strike read against a slow average adapting at alpha per onset deviates by at most (1 - alpha)^n A at the n-th onset, however slow the bell",
    paper := "AdaptationHorizon.lean; HabitClock.lean; DESIGN 11.157, 11.18x" }

def node_readable_horizon_le : NodeMeta :=
  { decl := ``readable_horizon_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A strike readable above a floor theta at the n-th onset after it has n <= log(A/theta)/alpha: the slow average's clock caps the reach, however slow the bell",
    paper := "AdaptationHorizon.lean; DESIGN 11.157, 11.18x" }

def node_as_built_horizon : NodeMeta :=
  { decl := ``as_built_horizon, rung := 0, kind := .proven, root := .mathematics,
    title := "As built (alpha = 1/100, strike <= 6 floors) no bell is readable at onset 179 or later (180 or more presentations back); a permanent bell is still readable at onset 178",
    paper := "AdaptationHorizon.lean; DESIGN 11.157, 11.18x" }

def node_per_band_reach : NodeMeta :=
  { decl := ``per_band_reach, rung := 0, kind := .proven, root := .mathematics,
    title := "With each band's average on its own clock (alpha = r/c) the readable reach lies between (1 - theta/A) cT/(1 + c) and min(1, c) T log(A/theta): proportional to the band's timescale T",
    paper := "AdaptationHorizon.lean; HabitClock.lean; DESIGN 11.157, 11.18x" }

end Foundation.Rung0.AdaptationHorizon
