/-
Rung 0 (a substrate design, stated over its own representation) — ONE HABIT CLOCK CAPS THE BELLS' READABLE MEMORY;
A CLOCK PER BAND MAKES IT SCALE WITH EACH BAND.

The organism reads each bell's deviation from its slow average (organism.py, context_mode "gain": amp_mean moves
1/CONTEXT_ADAPT of the way at each onset, the same clock for every band). After one strike of size A on a quiet bell
of decay rate r, its envelope is A e^{-rt}; the slow average m with rate alpha obeys m' = alpha (A e^{-rt} - m),
m(0) = 0, so m(t) = A alpha/(alpha - r) (e^{-rt} - e^{-alpha t}), and the deviation the reading sees is
  d(t) = A e^{-rt} - m(t) = A/(alpha - r) (alpha e^{-alpha t} - r e^{-rt}).
It starts at A, falls, and crosses zero at t* = log(alpha/r)/(alpha - r), after which the strike reads as a deficit
(the floor and the pools read only excesses). This file proves the crossing law and its two regimes.

WHAT IS PROVEN (kernel-checked; Mathlib only; no new axiom, no sorry):
* `slowAvg_hasDerivAt`: m solves m' = alpha (A e^{-rt} - m) (with m(0) = 0: `slowAvg_zero`).
* `dev_eq`: d = A e^{-rt} - m is A/(alpha - r) (alpha e^{-alpha t} - r e^{-rt}).
* `dev_crossing`: d(t*) = 0 at t* = log(alpha/r)/(alpha - r).
* `dev_pos_before` (r < alpha, A > 0): d(t) > 0 for 0 <= t < t*: the strike reads as an excess until the crossing.
* `crossing_per_band`: with the band's own clock, alpha = kappa r (kappa > 0, kappa /= 1), t* r = log kappa/(kappa - 1):
  the crossing time is a fixed multiple of the band's own time 1/r, so log-spaced bands cover log-spaced spans.
* `crossing_shared_le`: with one shared clock and r <= alpha/2, t* <= 2 log(alpha/r)/alpha: slower bands buy only
  logarithmically more span.

SCOPE (what is NOT shown): noise (the readable span ends earlier, where d falls under the floor's k sigma), the
discrete per-onset update of the average (the continuous law is its limit), and repeated strikes.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.HabitClock

open Foundation.Meta
open Real

/-- The slow average after one strike of size `A` at time 0 on a quiet bell of rate `r`, adapting at rate `α`. -/
noncomputable def slowAvg (A r α t : ℝ) : ℝ := A * α / (α - r) * (exp (-(r * t)) - exp (-(α * t)))

/-- The deviation the reading sees: the envelope less its slow average. -/
noncomputable def dev (A r α t : ℝ) : ℝ := A * exp (-(r * t)) - slowAvg A r α t

theorem slowAvg_zero (A r α : ℝ) : slowAvg A r α 0 = 0 := by
  simp [slowAvg]

/-- **THE SLOW AVERAGE SOLVES ITS LAW** m' = α (A e^{-rt} - m). -/
theorem slowAvg_hasDerivAt (A r α t : ℝ) (h : α ≠ r) :
    HasDerivAt (slowAvg A r α) (α * (A * exp (-(r * t)) - slowAvg A r α t)) t := by
  have hd : α - r ≠ 0 := sub_ne_zero.mpr h
  have h1 : HasDerivAt (fun t => exp (-(r * t))) (exp (-(r * t)) * (-r)) t := by
    have := ((hasDerivAt_id t).const_mul r).neg.exp
    simpa [mul_comm] using this
  have h2 : HasDerivAt (fun t => exp (-(α * t))) (exp (-(α * t)) * (-α)) t := by
    have := ((hasDerivAt_id t).const_mul α).neg.exp
    simpa [mul_comm] using this
  have h3 := (h1.sub h2).const_mul (A * α / (α - r))
  convert h3 using 1
  unfold slowAvg
  field_simp
  ring

/-- **THE DEVIATION'S CLOSED FORM.** -/
theorem dev_eq (A r α t : ℝ) (h : α ≠ r) :
    dev A r α t = A / (α - r) * (α * exp (-(α * t)) - r * exp (-(r * t))) := by
  have hd : α - r ≠ 0 := sub_ne_zero.mpr h
  unfold dev slowAvg
  field_simp
  ring

/-- **THE CROSSING.** The deviation is zero at t* = log(α/r)/(α - r). -/
theorem dev_crossing (A r α : ℝ) (hr : 0 < r) (hα : 0 < α) (h : α ≠ r) :
    dev A r α (log (α / r) / (α - r)) = 0 := by
  have hd : α - r ≠ 0 := sub_ne_zero.mpr h
  rw [dev_eq A r α _ h]
  set t := log (α / r) / (α - r) with ht
  have key : α * exp (-(α * t)) = r * exp (-(r * t)) := by
    have e1 : (α - r) * t = log (α / r) := by rw [ht]; field_simp
    have e2 : exp ((α - r) * t) = α / r := by rw [e1, exp_log (div_pos hα hr)]
    have e3 : exp (-(r * t)) = exp ((α - r) * t) * exp (-(α * t)) := by
      rw [← exp_add]; congr 1; ring
    rw [e3, e2]
    field_simp
  rw [key, sub_self, mul_zero]

/-- **AN EXCESS UNTIL THE CROSSING.** For a bell slower than its habit clock (r < α) and a positive strike, the
deviation is positive from the strike until t*. -/
theorem dev_pos_before (A r α t : ℝ) (hA : 0 < A) (hr : 0 < r) (hrα : r < α) (_ht0 : 0 ≤ t)
    (ht : t < log (α / r) / (α - r)) : 0 < dev A r α t := by
  have hαr : 0 < α - r := sub_pos.mpr hrα
  rw [dev_eq A r α t (ne_of_gt hrα)]
  apply mul_pos (div_pos hA hαr)
  have hα : 0 < α := hr.trans hrα
  -- α e^{-αt} > r e^{-rt}  ⟺  e^{(α - r) t} < α / r
  have e1 : (α - r) * t < log (α / r) := by
    have := (lt_div_iff₀ hαr).mp ht
    linarith [mul_comm t (α - r)]
  have e2 : exp ((α - r) * t) < α / r := by
    calc exp ((α - r) * t) < exp (log (α / r)) := exp_lt_exp.mpr e1
      _ = α / r := exp_log (div_pos hα hr)
  have e3 : exp (-(r * t)) = exp ((α - r) * t) * exp (-(α * t)) := by
    rw [← exp_add]; congr 1; ring
  rw [sub_pos, e3]
  have hpos : 0 < exp (-(α * t)) := exp_pos _
  calc r * (exp ((α - r) * t) * exp (-(α * t))) < r * (α / r * exp (-(α * t))) := by
        apply mul_lt_mul_of_pos_left _ hr
        exact mul_lt_mul_of_pos_right e2 hpos
    _ = α * exp (-(α * t)) := by field_simp

/-- **A CLOCK PER BAND: THE CROSSING SCALES WITH THE BAND.** With α = κ r, t* r = log κ/(κ - 1), whatever r. -/
theorem crossing_per_band (r κ : ℝ) (hr : 0 < r) (_hκ : 0 < κ) (hκ1 : κ ≠ 1) :
    log (κ * r / r) / (κ * r - r) * r = log κ / (κ - 1) := by
  have hr0 : r ≠ 0 := ne_of_gt hr
  have hk : κ - 1 ≠ 0 := sub_ne_zero.mpr hκ1
  rw [mul_div_assoc, div_self hr0, mul_one]
  have : κ * r - r = (κ - 1) * r := by ring
  rw [this]
  field_simp

/-- **ONE SHARED CLOCK: ONLY LOGARITHMICALLY MORE SPAN.** For r ≤ α/2, t* ≤ 2 log(α/r)/α. -/
theorem crossing_shared_le (r α : ℝ) (hr : 0 < r) (hα : 0 < α) (h2 : r ≤ α / 2) :
    log (α / r) / (α - r) ≤ 2 * log (α / r) / α := by
  have hlog : 0 ≤ log (α / r) := log_nonneg (by rw [le_div_iff₀ hr]; linarith)
  have hαr : α / 2 ≤ α - r := by linarith
  have hαr0 : 0 < α - r := by linarith
  rw [div_le_div_iff₀ hαr0 hα]
  nlinarith

/-! ## Bounded theorem-graph surface -/

def node_dev_crossing : NodeMeta :=
  { decl := ``dev_crossing, rung := 0, kind := .proven, root := .mathematics,
    title := "A struck bell read against its slow average crosses zero at t* = log(alpha/r)/(alpha - r): after it the strike reads as a deficit",
    paper := "HabitClock.lean; DESIGN 11.152, 11.157" }

def node_crossing_per_band : NodeMeta :=
  { decl := ``crossing_per_band, rung := 0, kind := .proven, root := .mathematics,
    title := "With each band's habit on its own clock (alpha = kappa r) the crossing is a fixed multiple of the band's time: log-spaced bands cover log-spaced spans",
    paper := "HabitClock.lean; DESIGN 11.157" }

def node_crossing_shared_le : NodeMeta :=
  { decl := ``crossing_shared_le, rung := 0, kind := .proven, root := .mathematics,
    title := "With one shared habit clock a slower bell buys only logarithmically more span: t* <= 2 log(alpha/r)/alpha",
    paper := "HabitClock.lean; DESIGN 11.157" }

#print axioms slowAvg_hasDerivAt
#print axioms dev_eq
#print axioms dev_crossing
#print axioms dev_pos_before
#print axioms crossing_per_band
#print axioms crossing_shared_le

end Foundation.Rung0.HabitClock
