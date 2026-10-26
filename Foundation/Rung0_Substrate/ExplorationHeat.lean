/-
Rung 0 (why exploration needs a heat that backs off, not one hotter temperature) — A PUSH F ON A UNIT OF AMPLITUDE r
AT TEMPERATURE T SETS ITS PHASE WITH CONCENTRATION κ = F r / T. ONE FIXED TEMPERATURE CAN KEEP A LEARNED ANSWER
READABLE (κ ≥ K) AND DROWN THE LEAK (κ ≤ ε) ONLY IF THE ANSWER IS AT LEAST K/ε TIMES THE LEAK; A HEAT THAT IS HIGH
ONLY WHILE THE REGISTER IS UNSURE MEETS THE TWO CONDITIONS SEPARATELY, WHATEVER THE RATIO.

In the organism (organism.py, explore_heat; v15/DESIGN.md 11.79) the mouth is read by phase only. A mouth unit of
amplitude r pushed by F at temperature T has the Boltzmann phase law ∝ exp(κ cos φ), κ = F r / T (the receipt below):
large κ pins the phase to the push, small κ leaves it to the noise. After the evidence gate clears a register's answer,
the only push left is the LEAK of registers that partly match the cue (d300 trace, seed 107: about 0.3-0.5 along the
old action against 6.2 for a learned answer), and it is read on 37 of 38 trials: nothing new is tried. Exploration
needs the leak's κ small; reliable recall needs the answer's κ large.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `fixed_window_iff`: there is one temperature T > 0 with κ(answer) ≥ K and κ(leak) ≤ ε IF AND ONLY IF
  F_leak K ≤ F_answer ε. With the d300 numbers (ratio about 15) and K = 1.5, ε = 0.1 the window is just closed.
* `graded_meets_both`: two temperatures, cold T = F_answer r / K for a sure register and hot T = F_leak r / ε for an
  unsure one, meet both conditions exactly, for every ratio: what a heat graded by the register's state buys.
* `heat_needed`: heating the base temperature T₀ by the factor h drowns the leak (κ ≤ ε) iff h ≥ κ(T₀) / ε: the
  calibration rule (measured κ about 0.4 at TEMP, ε = 0.1: h = 4, explore_heat H = 3).
* `confidenceHeat_one`, `confidenceHeat_antitone`, `confidenceHeat_zero`: the rule heat = 1 + H (1 − c) leaves a sure
  register (c = 1) at the base temperature, heats an unsure one (c = 0) by 1 + H, and backs off monotonically as the
  confidence c builds.

SCOPE: the per-unit phase law with a fixed push; the read pools 64 units and the push is not uniform across them (the
measured κ is an effective value), and how fast a heated mouth finds the new action is a question for the experiment.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ExplorationHeat

open Foundation.Meta

/-- The phase concentration of a unit of amplitude `r` pushed by `F` at temperature `T`: its Boltzmann phase law is
`∝ exp(κ cos φ)`. -/
noncomputable def kappa (F r T : ℝ) : ℝ := F * r / T

/-- **ONE TEMPERATURE SERVES BOTH ONLY IF THE ANSWER IS K/ε TIMES THE LEAK.** -/
theorem fixed_window_iff {Fa Fl r K ε : ℝ} (hFa : 0 < Fa) (hr : 0 < r) (hK : 0 < K) (hε : 0 < ε) :
    (∃ T > 0, K ≤ kappa Fa r T ∧ kappa Fl r T ≤ ε) ↔ Fl * K ≤ Fa * ε := by
  constructor
  · rintro ⟨T, hT, ha, hl⟩
    unfold kappa at ha hl
    rw [le_div_iff₀ hT] at ha
    rw [div_le_iff₀ hT] at hl
    -- K T ≤ Fa r and Fl r ≤ ε T, so Fl r K ≤ ε T K ≤ ε Fa r
    have h1 : Fl * r * K ≤ ε * T * K := mul_le_mul_of_nonneg_right hl hK.le
    have h2 : ε * (K * T) ≤ ε * (Fa * r) := mul_le_mul_of_nonneg_left ha hε.le
    have h3 : (Fl * K) * r ≤ (Fa * ε) * r := by nlinarith
    exact le_of_mul_le_mul_right h3 hr
  · intro h
    refine ⟨Fa * r / K, by positivity, ?_, ?_⟩
    · unfold kappa
      have e : Fa * r / (Fa * r / K) = K := by field_simp
      exact e.ge
    · unfold kappa
      rw [div_div_eq_mul_div, div_le_iff₀ (by positivity)]
      nlinarith [mul_le_mul_of_nonneg_right h (le_of_lt (mul_pos hFa hr)), mul_pos hFa hr]

/-- **A GRADED HEAT MEETS BOTH CONDITIONS, WHATEVER THE RATIO.** -/
theorem graded_meets_both {Fa Fl r K ε : ℝ} (hFa : 0 < Fa) (hFl : 0 < Fl) (hr : 0 < r) (hK : 0 < K) (hε : 0 < ε) :
    kappa Fa r (Fa * r / K) = K ∧ kappa Fl r (Fl * r / ε) = ε := by
  unfold kappa
  constructor <;> field_simp

/-- **THE CALIBRATION RULE.** Heating the base temperature `T₀` by the factor `h` drowns the leak iff `h ≥ κ(T₀)/ε`. -/
theorem heat_needed {F r T₀ ε h : ℝ} (hT₀ : 0 < T₀) (hε : 0 < ε) (hh : 0 < h) :
    kappa F r (T₀ * h) ≤ ε ↔ kappa F r T₀ / ε ≤ h := by
  unfold kappa
  rw [div_le_iff₀ (by positivity), div_le_iff₀ hε, div_le_iff₀ hT₀]
  constructor <;> intro hx <;> nlinarith

/-- The confidence-graded heat factor: `1 + H (1 − c)`. -/
def confidenceHeat (H c : ℝ) : ℝ := 1 + H * (1 - c)

theorem confidenceHeat_one (H : ℝ) : confidenceHeat H 1 = 1 := by
  simp [confidenceHeat]

theorem confidenceHeat_zero (H : ℝ) : confidenceHeat H 0 = 1 + H := by
  simp [confidenceHeat]

/-- **THE HEAT BACKS OFF AS CONFIDENCE BUILDS.** -/
theorem confidenceHeat_antitone {H : ℝ} (hH : 0 ≤ H) : Antitone (confidenceHeat H) := by
  intro c₁ c₂ h
  unfold confidenceHeat
  nlinarith

/-! ## Bounded theorem-graph surface -/

def node_fixed_window_iff : NodeMeta :=
  { decl := ``fixed_window_iff, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: the Boltzmann phase law exp(F r cos(phi) / T) of a unit of amplitude r pushed by F at temperature T (SpineNoise Gibbs law, one site, amplitude frozen)",
                "receipt: DESIGN 11.79, d300 revision trace (seed 107): after the gate clears the answer the leak pushes 0.3-0.5 along the old action against 6.2 for a learned answer, and is read on 37 of 38 trials"],
    title := "One temperature keeps a learned answer readable (kappa >= K) and drowns the leak (kappa <= eps) iff the answer is at least K/eps times the leak",
    paper := "ExplorationHeat.lean; v15/DESIGN.md 11.79" }

def node_graded_meets_both : NodeMeta :=
  { decl := ``graded_meets_both, rung := 0, kind := .proven, root := .mathematics,
    title := "A heat graded by the register's state (cold when sure, hot when unsure) meets both conditions whatever the ratio of answer to leak",
    paper := "ExplorationHeat.lean" }

def node_heat_needed : NodeMeta :=
  { decl := ``heat_needed, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.79: measured effective kappa of the leak about 0.4 at TEMP; target 0.1 gives heat 4 (explore_heat H = 3)"],
    title := "Heating the base temperature by h drowns a push of concentration kappa iff h >= kappa / eps",
    paper := "ExplorationHeat.lean; v15/DESIGN.md 11.79" }

def node_confidenceHeat_antitone : NodeMeta :=
  { decl := ``confidenceHeat_antitone, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism.py heat_rule=\"confidence\": the mouth's temperature in the recall is TEMP (1 + H (1 - c))"],
    title := "The confidence-graded heat 1 + H (1 - c) backs off monotonically as confidence builds, to the base temperature at c = 1",
    paper := "ExplorationHeat.lean; v15/DESIGN.md 11.79" }

end Foundation.Rung0.ExplorationHeat
