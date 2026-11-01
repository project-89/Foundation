/-
Rung 0 (the numerics of the substrate's own law) — THE EXPLICIT STEP OF A STIFF SATURATION HAS AN ESCAPE, AND THE SAFETY
RAIL CATCHES WHAT ESCAPES; THE RATE STEP HAS NEITHER.

A hidden unit's own drift is g(r) z with g(r) = μ + r² - r⁴ (body.py: cubic 1, quintic 1; r = |z|). The organism steps
it with the explicit (Euler) step z <- z + dt g(r) z, and then clips any amplitude above the safety rail A (AMP_MAX = 6)
back to A (dynamics.py). For the drift alone the step multiplies the amplitude by |1 + dt g(r)|. DESIGN 11.145 found
the trap on active-set runs; 11.155 (e) found it on the exact kernel, late in long training: a unit of a mature
register pushed past about 3.83 in a learning window is thrown past the rail and held there, after which the register
wins every race and nothing is learned again (B8, DEPTH 4 seed 108). The rate step (drift_step "rate") multiplies the
amplitude by exp(dt g(r)) instead.

WHAT IS PROVEN (kernel-checked; Mathlib only; the drift alone: couplings, drive and noise held aside):
* `euler_grows_iff`: for r > 0 with 1 + dt g(r) < 0 (the step overshoots through zero), the next amplitude
  |1 + dt g(r)| r exceeds r iff dt (r⁴ - r² - μ) > 2: past that point every step throws the unit further out.
* `escape_sq`: dt (r⁴ - r² - μ) > 2 iff r² > (1 + sqrt(1 + 4 (2/dt + μ)))/2 (for dt > 0 and 2/dt + μ > 0).
* `escape_numbers`: at dt = 1/100 and μ = -1/5 the escape lies between 3.82 and 3.83 (r = 3.82 is inside, 3.83 past it).
* `rail_holds`: if the clipped step sends the rail to itself, i.e. |1 + dt g(A)| A ≥ A, the rail is a fixed point of
  the clipped map; `rail_numbers`: at A = 6, dt = 1/100, μ = -1/5, |1 + dt g(A)| = 11.602 (so the rail holds).
* `rate_step_pos`, `rate_step_shrinks`: the rate step's factor exp(dt g(r)) is positive (the unit never changes sign)
  and is below 1 wherever g(r) < 0: an amplitude above the lit branch only falls, from any height; no escape, and the
  rail is never reached by the drift.

SCOPE: the drift's radial map of one unit, deterministic. The measured traps (11.145, 11.155 (e)) start from a unit
driven past r* by the couplings in a recall or learning window; this file says why it is then held, not how the drive
grows (the answer bonds' growth: EPWriteGrowth.lean).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.EulerTrap

open Foundation.Meta

/-- The unit's own drift rate: `g(r) = μ + r² - r⁴`. -/
def g (μ r : ℝ) : ℝ := μ + r ^ 2 - r ^ 4

/-- **THE ESCAPE.** With the step overshooting through zero (`1 + dt g < 0`), the next amplitude exceeds `r` iff
`dt (r⁴ - r² - μ) > 2`. -/
theorem euler_grows_iff (μ dt r : ℝ) (hr : 0 < r) (hneg : 1 + dt * g μ r < 0) :
    r < |1 + dt * g μ r| * r ↔ 2 < dt * (r ^ 4 - r ^ 2 - μ) := by
  rw [abs_of_neg hneg]
  unfold g at hneg ⊢
  constructor
  · intro h
    have h1 : 1 < -(1 + dt * (μ + r ^ 2 - r ^ 4)) := by
      by_contra hc0
      have hc := not_lt.mp hc0
      nlinarith
    nlinarith
  · intro h
    have h1 : 1 < -(1 + dt * (μ + r ^ 2 - r ^ 4)) := by nlinarith
    nlinarith

/-- **WHERE THE ESCAPE LIES.** `dt (r⁴ - r² - μ) > 2` iff `r² > (1 + √(1 + 4c))/2` with `c = 2/dt + μ > 0`. -/
theorem escape_sq (μ dt r : ℝ) (hdt : 0 < dt) (hc : 0 < 2 / dt + μ) :
    2 < dt * (r ^ 4 - r ^ 2 - μ) ↔ (1 + √(1 + 4 * (2 / dt + μ))) / 2 < r ^ 2 := by
  set c := 2 / dt + μ with hcdef
  have hscale : 2 < dt * (r ^ 4 - r ^ 2 - μ) ↔ c < r ^ 4 - r ^ 2 := by
    rw [hcdef]
    constructor
    · intro h
      have : 2 / dt < r ^ 4 - r ^ 2 - μ := by rw [div_lt_iff₀ hdt]; linarith
      linarith
    · intro h
      have : 2 / dt < r ^ 4 - r ^ 2 - μ := by linarith
      rw [div_lt_iff₀ hdt] at this
      linarith
  rw [hscale]
  set s := r ^ 2 with hs
  have hs0 : 0 ≤ s := sq_nonneg r
  have hr4 : r ^ 4 = s ^ 2 := by rw [hs]; ring
  rw [hr4]
  set q := √(1 + 4 * c) with hq
  have hq0 : 0 ≤ q := Real.sqrt_nonneg _
  have hqsq : q ^ 2 = 1 + 4 * c := Real.sq_sqrt (by linarith)
  have hq1 : 1 < q := by nlinarith [hqsq, hq0, hc]
  have hfac : s ^ 2 - s - c = (s - (1 + q) / 2) * (s - (1 - q) / 2) := by
    rw [show (s - (1 + q) / 2) * (s - (1 - q) / 2) = s ^ 2 - s + (1 - q ^ 2) / 4 by ring, hqsq]
    ring
  constructor
  · intro h
    by_contra hc0
    have hc' := not_lt.mp hc0
    -- s ≤ (1 + q)/2 and s ≥ 0 > (1 - q)/2 force s² - s ≤ c
    have h1 : s - (1 + q) / 2 ≤ 0 := by linarith
    have h2 : 0 ≤ s - (1 - q) / 2 := by linarith
    have h3 := mul_nonpos_of_nonpos_of_nonneg h1 h2
    linarith
  · intro h
    have h1 : 0 < s - (1 + q) / 2 := by linarith
    have h2 : 0 < s - (1 - q) / 2 := by linarith
    have h3 := mul_pos h1 h2
    linarith

/-- The organism's numbers: at `dt = 1/100`, `μ = -1/5`, `r = 3.82` has not escaped and `r = 3.83` has. -/
theorem escape_numbers :
    ¬ (2 < (1 / 100 : ℝ) * ((3.82 : ℝ) ^ 4 - (3.82 : ℝ) ^ 2 - (-1 / 5))) ∧
      (2 < (1 / 100 : ℝ) * ((3.83 : ℝ) ^ 4 - (3.83 : ℝ) ^ 2 - (-1 / 5))) := by
  constructor <;> norm_num

/-- **THE RAIL HOLDS WHAT ESCAPES.** The clipped step `r ↦ min(|1 + dt g(r)| r, A)` sends the rail to itself whenever
`|1 + dt g(A)| A ≥ A`. -/
theorem rail_holds (μ dt A : ℝ) (h : A ≤ |1 + dt * g μ A| * A) : min (|1 + dt * g μ A| * A) A = A :=
  min_eq_right h

/-- At the organism's rail (`A = 6`, `dt = 1/100`, `μ = -1/5`): `|1 + dt g(A)| = 11.602`, so the rail holds. -/
theorem rail_numbers : |1 + (1 / 100 : ℝ) * g (-1 / 5) 6| = 11.602 ∧
    (6 : ℝ) ≤ |1 + (1 / 100 : ℝ) * g (-1 / 5) 6| * 6 := by
  unfold g
  constructor
  · rw [abs_of_neg (by norm_num)]; norm_num
  · rw [abs_of_neg (by norm_num)]; norm_num

/-- **THE RATE STEP NEVER FLIPS A UNIT.** Its factor `exp(dt g(r))` is positive. -/
theorem rate_step_pos (μ dt r : ℝ) : 0 < Real.exp (dt * g μ r) := Real.exp_pos _

/-- **THE RATE STEP ONLY LETS A HIGH UNIT FALL.** Where the drift is negative the factor is below 1, from any height. -/
theorem rate_step_shrinks (μ dt r : ℝ) (hdt : 0 < dt) (hg : g μ r < 0) : Real.exp (dt * g μ r) < 1 := by
  calc Real.exp (dt * g μ r) < Real.exp 0 := Real.exp_lt_exp.mpr (mul_neg_of_pos_of_neg hdt hg)
    _ = 1 := Real.exp_zero

/-! ## Bounded theorem-graph surface -/

def node_euler_grows_iff : NodeMeta :=
  { decl := ``euler_grows_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "The explicit step of the hidden drift throws a unit further out every step once dt (r^4 - r^2 - mu) > 2",
    paper := "EulerTrap.lean; DESIGN 11.145, 11.155 (e)" }

def node_escape_sq : NodeMeta :=
  { decl := ``escape_sq, rung := 0, kind := .proven, root := .mathematics,
    title := "The explicit step's escape lies at r^2 = (1 + sqrt(1 + 4(2/dt + mu)))/2: between 3.82 and 3.83 at the organism's numbers",
    paper := "EulerTrap.lean; DESIGN 11.145" }

def node_rail_holds : NodeMeta :=
  { decl := ``rail_numbers, rung := 0, kind := .proven, root := .mathematics,
    title := "At the organism's numbers the safety rail is a fixed point of the clipped explicit step: an escaped unit is held",
    paper := "EulerTrap.lean; DESIGN 11.155 (e)" }

def node_rate_step_shrinks : NodeMeta :=
  { decl := ``rate_step_shrinks, rung := 0, kind := .proven, root := .mathematics,
    title := "The rate step never flips a unit and only lets an amplitude above the lit branch fall: it has no escape",
    paper := "EulerTrap.lean; DESIGN 11.145, 11.164" }

#print axioms euler_grows_iff
#print axioms escape_sq
#print axioms escape_numbers
#print axioms rail_holds
#print axioms rail_numbers
#print axioms rate_step_pos
#print axioms rate_step_shrinks

end Foundation.Rung0.EulerTrap
