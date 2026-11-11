/-
Rung 0 (the key learned by physics) — A KEY THAT IS CLEANED BY ITS TRACE AND STEPPED BY EVERY LEARNING WRITE HAS
OFF-CUE POWER A/N + RHO N: IT IS BEST AT ONE AGE AND WORSE AFTER IT. WITHOUT THE WRITE'S STEP IT ONLY GETS CLEANER.

In the organism (experiments/lm_core/organism) a home's key rows are written by two things. The tuning window makes
the key the running mean of its hearings (HebbianTrace.trace_step_is_running_mean). The learning write adds a change
to the same rows at a fixed rate (organism.py `_write`). Design record 11.230 measured both on trained organisms: the
window cleans as a running mean, the write's part on the key rows is a zero-mean step of fixed size, successive steps
add as a walk, and nothing else moves a key. This file is that recursion and its consequences. The quantity is the
key's power off its cue over its power along it, with the along-cue power as the unit.

THE MODEL. `wearPower a d2 n` is the off-cue power after n + 1 hearings. Each hearing brings off-cue power `a`
(independent from hearing to hearing). Before each new hearing a zero-mean step of power `d2`, independent of the
rest, is added to the key. The new hearing then enters at weight 1/(n + 2), the running mean's schedule.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `wearPower_closed`: wearPower a d2 n = (a + d2/6)/N + (d2/3) N - d2/2 with N = n + 1 hearings. This is the form
  of the measured law r(n) = A/n + rho n (design record 11.225), with rho = d2/3.
* `wearPower_no_write`: with no step (d2 = 0) the off-cue power is a/N. A key whose rows the write leaves alone only
  gets cleaner. This is what design record 11.233's arm tests.
* `wearPower_ge_line`: the off-cue power is at least (d2/3) N - d2/2. Wear grows without bound in the number of
  hearings, whatever the hearings' quality.
* `wear_floor`, `wear_best_age`: A/x + rho x is at least 2 sqrt(A rho) for every age x > 0, with equality at the
  age where rho x^2 = A.
* `wearPower_ge_floor`: so the model's key, with A = a + d2/6 and rho = d2/3, never has off-cue power below
  2 sqrt(A rho) - d2/2. A key under this rule is never cleaner than that.
* `best_age_as_measured`: with the measured constants A = 1.01 and rho = 2.572e-5 the best age lies between 198 and
  199 hearings.
* `settle_iterate`: a different rule, for contrast. If each step carried its own signal (a fresh hearing taken in
  at a fixed weight e), the off-cue power would settle geometrically at e a/(2 + e) and would not grow.

SCOPE: a recursion for second moments under stated independence; it is not derived from the dynamics. That the
organism follows it is a measurement (11.225 out of sample on twelve organisms; 11.230 at the level of single steps).
The measured law bends above about 14,000 hearings and this file does not explain the bend. Why the write's step
on the key rows is mostly noise is not proven here (11.230 gives a reading of the code, not a test).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.KeyWear

open Foundation.Meta

/-- Off-cue power of a key after `n + 1` hearings: the trace is the running mean of its hearings (each hearing has
off-cue power `a`), and before each new hearing a zero-mean step of power `d2` is added to the key. -/
noncomputable def wearPower (a d2 : ℝ) : ℕ → ℝ
  | 0 => a
  | n + 1 => (((n : ℝ) + 1) / ((n : ℝ) + 2)) ^ 2 * (wearPower a d2 n + d2) + a / ((n : ℝ) + 2) ^ 2

/-- **THE WEAR LAW'S FORM.** After `N = n + 1` hearings the off-cue power is `(a + d2/6)/N + (d2/3) N - d2/2`: a
part that falls as `1/N` (the trace cleans) and a part that grows as `N` (the steps add as a walk). -/
theorem wearPower_closed (a d2 : ℝ) (n : ℕ) :
    wearPower a d2 n = (a + d2 / 6) / ((n : ℝ) + 1) + d2 / 3 * ((n : ℝ) + 1) - d2 / 2 := by
  induction n with
  | zero => simp [wearPower]; ring
  | succ n ih =>
    have h1 : ((n : ℝ) + 1) ≠ 0 := by positivity
    have h2 : ((n : ℝ) + 2) ≠ 0 := by positivity
    simp only [wearPower, ih]
    push_cast
    field_simp
    ring

/-- **WITHOUT THE STEP A KEY ONLY GETS CLEANER.** With `d2 = 0` the off-cue power after `N = n + 1` hearings is
`a / N`. -/
theorem wearPower_no_write (a : ℝ) (n : ℕ) : wearPower a 0 n = a / ((n : ℝ) + 1) := by
  rw [wearPower_closed]; simp

/-- With no step, one more hearing never raises the off-cue power. -/
theorem wearPower_no_write_antitone {a : ℝ} (ha : 0 ≤ a) (n : ℕ) :
    wearPower a 0 (n + 1) ≤ wearPower a 0 n := by
  rw [wearPower_no_write, wearPower_no_write]
  push_cast
  have h1 : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  exact div_le_div_of_nonneg_left ha h1 (by linarith)

/-- **WEAR GROWS WITHOUT BOUND.** The off-cue power is at least `(d2/3) N - d2/2`, whatever the hearings' quality. -/
theorem wearPower_ge_line {a d2 : ℝ} (ha : 0 ≤ a) (hd : 0 ≤ d2) (n : ℕ) :
    d2 / 3 * ((n : ℝ) + 1) - d2 / 2 ≤ wearPower a d2 n := by
  rw [wearPower_closed]
  have h : 0 ≤ (a + d2 / 6) / ((n : ℝ) + 1) := by positivity
  linarith

/-- **THE FLOOR.** At every age `x > 0` the law `A/x + ρ x` is at least `2 √(A ρ)`. -/
theorem wear_floor {A ρ x : ℝ} (hA : 0 ≤ A) (hρ : 0 ≤ ρ) (hx : 0 < x) :
    2 * Real.sqrt (A * ρ) ≤ A / x + ρ * x := by
  have h1 : A * ρ ≤ ((A / x + ρ * x) / 2) ^ 2 := by
    have h2 : (A / x) * (ρ * x) = A * ρ := by field_simp
    nlinarith [sq_nonneg (A / x - ρ * x)]
  have h3 : Real.sqrt (A * ρ) ≤ (A / x + ρ * x) / 2 := by
    calc Real.sqrt (A * ρ) ≤ Real.sqrt (((A / x + ρ * x) / 2) ^ 2) := Real.sqrt_le_sqrt h1
      _ = (A / x + ρ * x) / 2 := Real.sqrt_sq (by positivity)
  linarith

/-- **THE FLOOR OF THE MODEL'S KEY.** With `A = a + d2/6` and `ρ = d2/3` the off-cue power is never below
`2 √(A ρ) - d2/2`, at any number of hearings. -/
theorem wearPower_ge_floor {a d2 : ℝ} (ha : 0 ≤ a) (hd : 0 ≤ d2) (n : ℕ) :
    2 * Real.sqrt ((a + d2 / 6) * (d2 / 3)) - d2 / 2 ≤ wearPower a d2 n := by
  rw [wearPower_closed]
  have h := wear_floor (A := a + d2 / 6) (ρ := d2 / 3) (x := (n : ℝ) + 1)
    (by positivity) (by positivity) (by positivity)
  linarith

/-- **THE BEST AGE.** The floor is reached at the age `x` where `ρ x² = A`. -/
theorem wear_best_age {A ρ x : ℝ} (hρ : 0 ≤ ρ) (hx : 0 < x) (h : ρ * x ^ 2 = A) :
    A / x + ρ * x = 2 * Real.sqrt (A * ρ) := by
  have h1 : A * ρ = (ρ * x) ^ 2 := by rw [← h]; ring
  have h2 : Real.sqrt (A * ρ) = ρ * x := by rw [h1]; exact Real.sqrt_sq (by positivity)
  rw [h2, ← h]
  field_simp
  ring

/-- **THE BEST AGE AS MEASURED.** With the fitted constants `A = 1.01` and `ρ = 2.572e-5` (design record 11.225) the
age where `ρ x² = A` lies between 198 and 199 hearings. -/
theorem best_age_as_measured :
    (2572 / 100000000 : ℝ) * 198 ^ 2 < 101 / 100 ∧ (101 / 100 : ℝ) < 2572 / 100000000 * 199 ^ 2 := by
  constructor <;> norm_num

/-- A step that carries its own signal: the key takes in a fresh hearing (off-cue power `a`) at a fixed weight `e`. -/
noncomputable def settleStep (a e v : ℝ) : ℝ := (v + e ^ 2 * a) / (1 + e) ^ 2

theorem settle_gap (a v : ℝ) {e : ℝ} (he : 0 < e) :
    settleStep a e v - e * a / (2 + e) = (v - e * a / (2 + e)) / (1 + e) ^ 2 := by
  have h1 : (1 + e) ≠ 0 := by positivity
  have h2 : (2 + e) ≠ 0 := by positivity
  unfold settleStep
  field_simp
  ring

/-- **A STEP THAT CARRIES ITS SIGNAL SETTLES.** Under `settleStep` the off-cue power's distance from `e a/(2 + e)`
shrinks by `(1 + e)²` at every step: it settles there and does not grow. -/
theorem settle_iterate (a v : ℝ) {e : ℝ} (he : 0 < e) (n : ℕ) :
    (settleStep a e)^[n] v - e * a / (2 + e) = (v - e * a / (2 + e)) / ((1 + e) ^ 2) ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', settle_gap a _ he, ih, div_div, ← pow_succ]

/-! ## Bounded theorem-graph surface -/

def node_wearPower_closed : NodeMeta :=
  { decl := ``wearPower_closed, rung := 0, kind := .proven, root := .mathematics,
    title := "A key cleaned by its trace's running mean and stepped before every hearing by a zero-mean step of power d2 has off-cue power (a + d2/6)/N + (d2/3) N - d2/2 after N hearings: the form of the measured wear law",
    paper := "KeyWear.lean; HebbianTrace.lean; v15/DESIGN.md 11.225, 11.230" }

def node_wearPower_no_write : NodeMeta :=
  { decl := ``wearPower_no_write, rung := 0, kind := .proven, root := .mathematics,
    title := "With no step on the key rows (d2 = 0) the off-cue power after N hearings is a/N: the key only gets cleaner",
    paper := "KeyWear.lean; v15/DESIGN.md 11.233" }

def node_wearPower_ge_line : NodeMeta :=
  { decl := ``wearPower_ge_line, rung := 0, kind := .proven, root := .mathematics,
    title := "The off-cue power is at least (d2/3) N - d2/2: wear grows without bound in the number of hearings, whatever the hearings' quality",
    paper := "KeyWear.lean" }

def node_wear_floor : NodeMeta :=
  { decl := ``wear_floor, rung := 0, kind := .proven, root := .mathematics,
    title := "A/x + rho x is at least 2 sqrt(A rho) at every age x > 0 (A and rho at least 0): the floor of the wear law's form",
    paper := "KeyWear.lean" }

def node_wearPower_ge_floor : NodeMeta :=
  { decl := ``wearPower_ge_floor, rung := 0, kind := .proven, root := .mathematics,
    title := "A key cleaned by its trace and stepped before every hearing never has off-cue power below 2 sqrt(A rho) - d2/2, with A = a + d2/6 and rho = d2/3, at any number of hearings",
    paper := "KeyWear.lean" }

def node_wear_best_age : NodeMeta :=
  { decl := ``wear_best_age, rung := 0, kind := .proven, root := .mathematics,
    title := "The floor 2 sqrt(A rho) is reached at the age where rho x^2 = A: a key is best at one age and worse after it",
    paper := "KeyWear.lean" }

def node_best_age_as_measured : NodeMeta :=
  { decl := ``best_age_as_measured, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.225 (2026-11-10): fitted A = 1.01 and rho = 2.572e-5 a hearing on the eight 32-back organisms"],
    title := "With the measured constants the best age of a key lies between 198 and 199 hearings",
    paper := "KeyWear.lean; v15/DESIGN.md 11.225" }

def node_settle_iterate : NodeMeta :=
  { decl := ``settle_iterate, rung := 0, kind := .proven, root := .mathematics,
    title := "If each step took in a fresh hearing at a fixed weight e, the off-cue power would settle geometrically at e a/(2 + e) and would not grow",
    paper := "KeyWear.lean" }

end Foundation.Rung0.KeyWear

#print axioms Foundation.Rung0.KeyWear.wearPower_closed
#print axioms Foundation.Rung0.KeyWear.wearPower_no_write
#print axioms Foundation.Rung0.KeyWear.wearPower_no_write_antitone
#print axioms Foundation.Rung0.KeyWear.wearPower_ge_line
#print axioms Foundation.Rung0.KeyWear.wear_floor
#print axioms Foundation.Rung0.KeyWear.wearPower_ge_floor
#print axioms Foundation.Rung0.KeyWear.wear_best_age
#print axioms Foundation.Rung0.KeyWear.best_age_as_measured
#print axioms Foundation.Rung0.KeyWear.settle_iterate
