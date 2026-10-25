/-
Rung 0 (how long a race must be) — A HIDDEN UNIT DRIVEN AT h, UNDER EXTRA DECAY I, STARTING QUIET, REACHES THE
SWITCHING AMPLITUDE θ WITHIN TIME θ / (h - (1/5 + I) θ) WHENEVER h > (1/5 + I) θ: A STRONGLY DRIVEN REGISTER LIGHTS IN A
FEW STEPS, SO THE RACE IS DECIDED LONG BEFORE AN 800-STEP WINDOW ENDS.

In the organism (organism/body.py, dynamics.py) a hidden unit's amplitude in the phase of its drive obeys
dr/dt = (-1/5 - I + r² - r⁴) r + h (DrivenLighting.lean). Below the switching amplitude θ = 0.526 (and so below 1),
r² - r⁴ ≥ 0, so the drift is at least h - (1/5 + I) θ: the amplitude climbs at least that fast until it crosses θ.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `reaches_within`: a differentiable f with f(0) ≥ 0 whose slope is at least c > 0 wherever f < θ reaches θ by time θ/c.
* `drift_ge_below`: for 0 ≤ r ≤ θ ≤ 1 and I ≥ 0, (-1/5 - I + r² - r⁴) r + h ≥ h - (1/5 + I) θ.
* `lights_within`: hence an amplitude r(t) ≥ 0 obeying the unit's equation from r(0) ≥ 0 reaches θ by time
  θ / (h - (1/5 + I) θ). With the home register's drive about 22 once the senses are up (DESIGN 11.63) and nothing yet
  lit (I = 0), that is 0.526 / 21.9 = 0.024 time units: under 3 steps. The d284 probe found every race already led
  and lit at its first sample, 10 steps in (the senses themselves take a few steps to grow).

SCOPE: one unit in the phase of its drive with a constant drive and constant decay (in the organism the drive grows as
the senses lock to the cue, and inhibition switches on when a rival lights); no noise; no partner unit.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.RaceCrossing

open Foundation.Meta Set

/-- **A FUNCTION THAT CLIMBS AT LEAST c WHILE BELOW θ REACHES θ BY TIME θ / c.** -/
theorem reaches_within {f f' : ℝ → ℝ} {θ c : ℝ} (hc : 0 < c) (hθ : 0 ≤ θ)
    (hf : ∀ t, HasDerivAt f (f' t) t) (h0 : 0 ≤ f 0) (hslope : ∀ t, f t < θ → c ≤ f' t) :
    ∃ t ∈ Icc 0 (θ / c), θ ≤ f t := by
  by_contra hno
  push Not at hno
  have hT : 0 ≤ θ / c := div_nonneg hθ hc.le
  have hcont : ContinuousOn f (Icc 0 (θ / c)) := fun t _ => (hf t).continuousAt.continuousWithinAt
  have hdiff : DifferentiableOn ℝ f (interior (Icc 0 (θ / c))) := fun t _ => (hf t).differentiableAt.differentiableWithinAt
  have hderiv : ∀ x ∈ interior (Icc 0 (θ / c)), c ≤ deriv f x := by
    intro x hx
    rw [interior_Icc] at hx
    rw [(hf x).deriv]
    exact hslope x (hno x ⟨hx.1.le, hx.2.le⟩)
  have key := (convex_Icc 0 (θ / c)).mul_sub_le_image_sub_of_le_deriv hcont hdiff hderiv 0
    ⟨le_refl 0, hT⟩ (θ / c) ⟨hT, le_refl _⟩ hT
  have hend := hno (θ / c) ⟨hT, le_refl _⟩
  have : c * (θ / c - 0) = θ := by rw [sub_zero]; field_simp
  linarith

/-- Below the switching amplitude the unit's drift is at least `h - (1/5 + I) θ`. -/
theorem drift_ge_below {r θ I h : ℝ} (hr : 0 ≤ r) (hrθ : r ≤ θ) (hθ1 : θ ≤ 1) (hI : 0 ≤ I) :
    h - (1 / 5 + I) * θ ≤ (-(1 / 5) - I + r ^ 2 - r ^ 4) * r + h := by
  have hr1 : r ≤ 1 := hrθ.trans hθ1
  have hq : 0 ≤ (r ^ 2 - r ^ 4) * r := by
    have : r ^ 4 ≤ r ^ 2 := by
      have h2 : r ^ 2 ≤ 1 := by nlinarith
      nlinarith [sq_nonneg r]
    exact mul_nonneg (by linarith) hr
  have hlin : (1 / 5 + I) * r ≤ (1 / 5 + I) * θ := mul_le_mul_of_nonneg_left hrθ (by linarith)
  nlinarith [hq, hlin]

/-- **A DRIVEN UNIT LIGHTS WITHIN θ / (h - (1/5 + I) θ).** -/
theorem lights_within {r : ℝ → ℝ} {θ I h : ℝ} (hθ0 : 0 ≤ θ) (hθ1 : θ ≤ 1) (hI : 0 ≤ I)
    (hstrong : (1 / 5 + I) * θ < h) (hnonneg : ∀ t, 0 ≤ r t) (h0 : 0 ≤ r 0)
    (hode : ∀ t, HasDerivAt r ((-(1 / 5) - I + r t ^ 2 - r t ^ 4) * r t + h) t) :
    ∃ t ∈ Icc 0 (θ / (h - (1 / 5 + I) * θ)), θ ≤ r t := by
  have hc : 0 < h - (1 / 5 + I) * θ := by linarith
  refine reaches_within hc hθ0 hode h0 ?_
  intro t ht
  exact drift_ge_below (hnonneg t) ht.le hθ1 hI

/-! ## Bounded theorem-graph surface -/

def node_reaches_within : NodeMeta :=
  { decl := ``reaches_within, rung := 0, kind := .proven, root := .mathematics,
    title := "A differentiable function starting at or above 0 that climbs at slope at least c > 0 whenever it is below θ reaches θ by time θ/c",
    paper := "RaceCrossing.lean" }

def node_lights_within : NodeMeta :=
  { decl := ``lights_within, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.63, the d284 probe finds every race led and lit at its first sample, 10 steps in",
                "receipt: organism body.py, a hidden unit's drift (-1/5 + r^2 - r^4) r with switching amplitude 0.526"],
    title := "A hidden unit driven at h under extra decay I, starting quiet, reaches the switching amplitude θ within θ / (h - (1/5 + I) θ): a strongly driven register lights in a few steps, so a race window of 800 steps is far longer than the race",
    paper := "RaceCrossing.lean; v15/DESIGN.md 11.63" }

end Foundation.Rung0.RaceCrossing
