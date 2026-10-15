/-
Rung 0 — candidate-independent bypass factors cannot improve a serial-current ordering.

This is a narrow algebraic obstruction.  It does not say the measured R27/R28 bypass was constant,
does not rank empirical candidates, and does not select a replacement law or threshold.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.TopOneMarginStability
import Foundation.Rung0_Substrate.TransitiveTriadResidualAlgebra

namespace Foundation.Rung0

open Foundation.Meta

variable {α : Type*}

/-- A residual proxy with the same supplied bypass multiplier for every candidate. -/
def candidateIndependentBypassScore (bypass : ℝ) (serial : α → ℝ) (candidate : α) : ℝ :=
  bypass * serial candidate

/-- A positive common bypass preserves every strict pairwise ordering. -/
theorem candidateIndependentBypass_lt_iff
    (serial : α → ℝ) (a b : α) {bypass : ℝ} (hbypass : 0 < bypass) :
    candidateIndependentBypassScore bypass serial a <
        candidateIndependentBypassScore bypass serial b ↔
      serial a < serial b := by
  unfold candidateIndependentBypassScore
  constructor
  · intro h
    nlinarith
  · intro h
    exact mul_lt_mul_of_pos_left h hbypass

/-- A positive common bypass preserves the strict-winner predicate exactly. -/
theorem candidateIndependentBypass_strictTopOne_iff
    (serial : α → ℝ) (w : α) {bypass : ℝ} (hbypass : 0 < bypass) :
    IsStrictTopOne (candidateIndependentBypassScore bypass serial) w ↔
      IsStrictTopOne serial w := by
  constructor <;> intro h j hj
  · exact (candidateIndependentBypass_lt_iff serial j w hbypass).mp (h j hj)
  · exact (candidateIndependentBypass_lt_iff serial j w hbypass).mpr (h j hj)

/-- Therefore a deterministic top-one selector cannot acquire a new winner from a positive
candidate-independent bypass factor. -/
theorem candidateIndependentBypass_selector_obstruction
    (select : (α → ℝ) → α)
    (hselect : ∀ s, IsTopOne s (select s))
    (serial : α → ℝ) (w : α) {bypass : ℝ} (hbypass : 0 < bypass)
    (hw : IsStrictTopOne serial w) :
    select (candidateIndependentBypassScore bypass serial) = select serial := by
  have hscaled : IsStrictTopOne (candidateIndependentBypassScore bypass serial) w :=
    (candidateIndependentBypass_strictTopOne_iff serial w hbypass).2 hw
  have hleft := strictTopOne_eq_of_topOne
    (candidateIndependentBypassScore bypass serial) hscaled
      (hselect (candidateIndependentBypassScore bypass serial))
  have hright := strictTopOne_eq_of_topOne serial hw (hselect serial)
  exact hleft.trans hright.symm

/-- A zero common bypass collapses every candidate score to a tie. -/
theorem candidateIndependentBypass_zero (serial : α → ℝ) (candidate : α) :
    candidateIndependentBypassScore 0 serial candidate = 0 := by
  simp [candidateIndependentBypassScore]

def node_candidateIndependentBypass_strictTopOne_iff : NodeMeta :=
  { decl := ``candidateIndependentBypass_strictTopOne_iff, rung := 0, kind := .proven, root := .controller,
    title := "A positive candidate-independent bypass multiplier preserves the serial strict-winner predicate exactly",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

def node_candidateIndependentBypass_selector_obstruction : NodeMeta :=
  { decl := ``candidateIndependentBypass_selector_obstruction, rung := 0, kind := .proven, root := .controller,
    title := "A positive candidate-independent bypass cannot change a deterministic top-one winner already strict under serial current",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

end Foundation.Rung0
