/-
Rung 0 (a substrate design, stated over its own representation) — HOW A STRIKE MOVES BACK THROUGH THE BELLS: ONE BAND
PER RATIO OF AGE, A TIME CELL BETWEEN EACH PAIR OF BANDS, A READABLE FRONT THAT RECEDES WITH THE SAME LAW, AND THE
MEMORY'S EXCESS FREE ENERGY DISSIPATING AT TWICE THE BAND'S RATE.

The organism's bells (DESIGN 11.76-11.96; SoftCeilingBank, PowerLawTraceBank) are damped oscillators, one per rate
band, struck by their slot through a lit-gated channel. Between strikes a bell relaxes to the thermal bath: its mean
amplitude after a strike of size A, at age tau, is A e^{-r tau} (`trace`), the Laplace transform of the strike at s = r.
This file states the transport of that trace through a bank of rates.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `trace_age_scale` (THE TRANSPORT LAW): aging by a factor c is the same as reading a c-times faster bell:
  trace A r (c tau) = trace A (c r) tau. In log coordinates the profile over log-rate translates rigidly as log-age
  grows, at unit speed.
* `logspaced_shift` (ONE BAND PER RATIO): on a log-spaced bank r_b = r0 rho^{-b}, the profile at age rho tau, band b+1,
  equals the profile at age tau, band b: each multiplication of the age by rho moves the memory one band slower.
* `timecell_hasDerivAt`, `timecell_peak` (A TIME CELL BETWEEN TWO BANDS): the difference of a slow and a fast band,
  A (e^{-rs tau} - e^{-rf tau}), has zero slope exactly at tau* = log(rf/rs)/(rf - rs): a bump that detects the age
  tau*, the discrete form of the inverse Laplace transform's derivative in s (its slope is HabitClock's deviation, so
  the habit clock's zero crossing is this bump's peak).
* `timecell_peak_logspaced`: for neighbouring bands of a log-spaced bank (rf = rho rs) the peak age is
  log rho / ((rho - 1) rs), proportional to the slow band's own timescale: the bumps tile log-age, one per ratio.
* `readable_iff` (THE READABLE FRONT): a band's trace stays above a threshold theta exactly while
  tau <= log(A/theta)/r; `horizon_logspaced`: the next slower band's horizon is rho times longer: the readable front
  recedes one band per ratio of age, the transport law again.
* `excess_free_decay` (THE MEMORY'S FREE ENERGY): the coherent energy |mu|^2/2 of the trace (a displaced Gaussian's
  excess free energy over the bath at the same temperature, T times its relative entropy) decays as e^{-2 r tau}.
* `floor_iff_nats`: the thermal floor on the amplitude, |mu| >= sigma sqrt(2 L), is exactly a relative entropy of at
  least L nats (mu^2/(2 sigma^2) >= L); with L = log(N/delta) this is ThermalReading's universal floor in nats.

SCOPE (what is NOT shown): the Gaussian relative entropy formula itself (standard, used as the definition's meaning),
repeated strikes, the slow average's interaction beyond HabitClock, the reading's nonlinearity, phase (rotating bells).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.BellTransport

open Foundation.Meta
open Real

/-- A struck bell's mean amplitude at age `τ`: `A e^{-r τ}`. -/
noncomputable def trace (A r τ : ℝ) : ℝ := A * exp (-(r * τ))

/-- **THE TRANSPORT LAW.** Aging by a factor `c` is reading a `c`-times faster bell. -/
theorem trace_age_scale (A r τ c : ℝ) : trace A r (c * τ) = trace A (c * r) τ := by
  unfold trace
  rw [show r * (c * τ) = c * r * τ by ring]

/-- **ONE BAND PER RATIO OF AGE.** With rates `r0 ρ^{-b}`, band `b + 1` at age `ρ τ` reads as band `b` at age `τ`. -/
theorem logspaced_shift (A r0 ρ τ : ℝ) (hρ : ρ ≠ 0) (b : ℕ) :
    trace A (r0 * ρ⁻¹ ^ (b + 1)) (ρ * τ) = trace A (r0 * ρ⁻¹ ^ b) τ := by
  unfold trace
  have e : r0 * ρ⁻¹ ^ (b + 1) * (ρ * τ) = r0 * ρ⁻¹ ^ b * τ := by
    rw [pow_succ]
    field_simp
  rw [e]

/-- The time cell between a slow band `rs` and a fast band `rf`. -/
noncomputable def timecell (A rs rf τ : ℝ) : ℝ := A * (exp (-(rs * τ)) - exp (-(rf * τ)))

theorem timecell_hasDerivAt (A rs rf τ : ℝ) :
    HasDerivAt (timecell A rs rf) (A * (rf * exp (-(rf * τ)) - rs * exp (-(rs * τ)))) τ := by
  have h1 : HasDerivAt (fun τ => exp (-(rs * τ))) (exp (-(rs * τ)) * (-rs)) τ := by
    have := ((hasDerivAt_id τ).const_mul rs).neg.exp
    simpa [mul_comm] using this
  have h2 : HasDerivAt (fun τ => exp (-(rf * τ))) (exp (-(rf * τ)) * (-rf)) τ := by
    have := ((hasDerivAt_id τ).const_mul rf).neg.exp
    simpa [mul_comm] using this
  have h3 := (h1.sub h2).const_mul A
  convert h3 using 1
  ring

/-- **THE TIME CELL'S PEAK.** The slope is zero exactly at `τ* = log(rf/rs)/(rf - rs)`. -/
theorem timecell_peak (A rs rf : ℝ) (hs : 0 < rs) (hf : 0 < rf) (hne : rf ≠ rs) :
    A * (rf * exp (-(rf * (log (rf / rs) / (rf - rs)))) - rs * exp (-(rs * (log (rf / rs) / (rf - rs))))) = 0 := by
  have hd : rf - rs ≠ 0 := sub_ne_zero.mpr hne
  set t := log (rf / rs) / (rf - rs) with ht
  have e1 : (rf - rs) * t = log (rf / rs) := by rw [ht]; field_simp
  have e2 : exp ((rf - rs) * t) = rf / rs := by rw [e1, exp_log (div_pos hf hs)]
  have e3 : exp (-(rs * t)) = exp ((rf - rs) * t) * exp (-(rf * t)) := by
    rw [← exp_add]; congr 1; ring
  rw [e3, e2]
  field_simp
  ring

/-- **THE TIME CELLS TILE LOG-AGE.** Between neighbours of a log-spaced bank (`rf = ρ rs`) the peak age is
`log ρ / ((ρ - 1) rs)`: proportional to the slow band's timescale. -/
theorem timecell_peak_logspaced (rs ρ : ℝ) (hs : 0 < rs) (_hρ : 1 < ρ) :
    log (ρ * rs / rs) / (ρ * rs - rs) = log ρ / ((ρ - 1) * rs) := by
  have hs0 : rs ≠ 0 := ne_of_gt hs
  rw [mul_div_assoc, div_self hs0, mul_one]
  congr 1
  ring

/-- **THE READABLE FRONT.** A band's trace stays above `θ` exactly while `τ ≤ log(A/θ)/r`. -/
theorem readable_iff (A θ r τ : ℝ) (hA : 0 < A) (hθ : 0 < θ) (hr : 0 < r) :
    θ ≤ trace A r τ ↔ τ ≤ log (A / θ) / r := by
  unfold trace
  rw [le_div_iff₀ hr]
  constructor
  · intro h
    have h1 : θ / A ≤ exp (-(r * τ)) := by rw [div_le_iff₀ hA]; linarith [mul_comm A (exp (-(r * τ)))]
    have h2 : log (θ / A) ≤ -(r * τ) := by
      have := log_le_log (div_pos hθ hA) h1
      rwa [log_exp] at this
    have h3 : log (θ / A) = -log (A / θ) := by
      rw [← log_inv, inv_div]
    linarith [mul_comm τ r]
  · intro h
    have h3 : log (θ / A) = -log (A / θ) := by rw [← log_inv, inv_div]
    have h2 : log (θ / A) ≤ -(r * τ) := by linarith [mul_comm τ r]
    have h1 : θ / A ≤ exp (-(r * τ)) := by
      calc θ / A = exp (log (θ / A)) := (exp_log (div_pos hθ hA)).symm
        _ ≤ exp (-(r * τ)) := exp_le_exp.mpr h2
    rw [div_le_iff₀ hA] at h1
    linarith [mul_comm A (exp (-(r * τ)))]

/-- **THE FRONT RECEDES ONE BAND PER RATIO.** The next slower band's readable horizon is `ρ` times longer. -/
theorem horizon_logspaced (L r0 ρ : ℝ) (hr : r0 ≠ 0) (hρ : ρ ≠ 0) (b : ℕ) :
    L / (r0 * ρ⁻¹ ^ (b + 1)) = ρ * (L / (r0 * ρ⁻¹ ^ b)) := by
  rw [pow_succ]
  field_simp

/-- **THE MEMORY'S EXCESS FREE ENERGY DISSIPATES AT TWICE THE RATE.** -/
theorem excess_free_decay (μ0 r τ : ℝ) :
    (trace μ0 r τ) ^ 2 / 2 = (μ0 ^ 2 / 2) * exp (-(2 * r * τ)) := by
  unfold trace
  rw [mul_pow, ← exp_nat_mul]
  push_cast
  ring_nf

/-- **THE FLOOR IN NATS.** `|μ| ≥ σ √(2L)` exactly when the relative entropy `μ²/(2σ²)` is at least `L`. -/
theorem floor_iff_nats (μ σ L : ℝ) (hσ : 0 < σ) (hL : 0 ≤ L) :
    σ * sqrt (2 * L) ≤ |μ| ↔ L ≤ μ ^ 2 / (2 * σ ^ 2) := by
  have hσ2 : 0 < 2 * σ ^ 2 := by positivity
  rw [le_div_iff₀ hσ2]
  constructor
  · intro h
    have h0 : 0 ≤ σ * sqrt (2 * L) := by positivity
    have h2 := mul_self_le_mul_self h0 h
    have e : σ * sqrt (2 * L) * (σ * sqrt (2 * L)) = σ ^ 2 * (2 * L) := by
      rw [show σ * sqrt (2 * L) * (σ * sqrt (2 * L)) = σ * σ * (sqrt (2 * L) * sqrt (2 * L)) by ring,
          mul_self_sqrt (by linarith)]
      ring
    rw [e, abs_mul_abs_self] at h2
    nlinarith
  · intro h
    have e : σ * sqrt (2 * L) = sqrt (L * (2 * σ ^ 2)) := by
      rw [show L * (2 * σ ^ 2) = σ ^ 2 * (2 * L) by ring, sqrt_mul (sq_nonneg σ) (2 * L), sqrt_sq hσ.le]
    rw [e, ← sqrt_sq_eq_abs]
    exact sqrt_le_sqrt (by nlinarith)

/-! ## Bounded theorem-graph surface -/

def node_logspaced_shift : NodeMeta :=
  { decl := ``logspaced_shift, rung := 0, kind := .proven, root := .mathematics,
    title := "A strike moves back through a log-spaced bell bank one band per ratio of its age: band b+1 at age rho tau reads as band b at age tau",
    paper := "BellTransport.lean; DESIGN 11.161" }

def node_timecell_peak : NodeMeta :=
  { decl := ``timecell_peak, rung := 0, kind := .proven, root := .mathematics,
    title := "The difference of two bands is a time cell peaking at tau* = log(rf/rs)/(rf - rs): the bank can say when, not only whether",
    paper := "BellTransport.lean; HabitClock.lean; DESIGN 11.161" }

def node_excess_free_decay : NodeMeta :=
  { decl := ``excess_free_decay, rung := 0, kind := .proven, root := .mathematics,
    title := "A struck bell's memory is its excess free energy over the bath, mu^2/2, and it dissipates as e^{-2 r tau}",
    paper := "BellTransport.lean; FiniteNonequilibriumFreeEnergy.lean; DESIGN 11.161" }

def node_floor_iff_nats : NodeMeta :=
  { decl := ``floor_iff_nats, rung := 0, kind := .proven, root := .mathematics,
    title := "The thermal floor sigma sqrt(2L) on a bell's amplitude is exactly a relative entropy of L nats to the bath",
    paper := "BellTransport.lean; ThermalReading.lean; DESIGN 11.161" }

#print axioms trace_age_scale
#print axioms logspaced_shift
#print axioms timecell_hasDerivAt
#print axioms timecell_peak
#print axioms timecell_peak_logspaced
#print axioms readable_iff
#print axioms horizon_logspaced
#print axioms excess_free_decay
#print axioms floor_iff_nats

end Foundation.Rung0.BellTransport
