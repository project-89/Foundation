/-
Rung 0 (familiar or new, decided by the race) — IF THE RACE IS WON BY THE BEST-MATCHING REGISTER, "THE WINNER PASSES
ITS BAR" IS THE SAME QUESTION AS "SOME REGISTER PASSES ITS BAR" WHEN ALL BARS ARE EQUAL; WITH UNEQUAL BARS THE TWO
DIFFER ONLY WHEN A REGISTER WITH A LOWER BAR THAN THE WINNER'S PASSES WHILE THE WINNER FAILS.

In the organism (organism.py, familiarity="race") the computer no longer scans every register in use for "does any key
match this cue up to its acceptance bar?" (v15's familiar-or-new). One race among all registers lights the register the
cue drives hardest; with keys of equal length the drive is proportional to the key match (FamiliarityGate.lean), so the
winner is the best match (up to the race's margin: TopOneMarginStability.lean). The cue is familiar iff the winner
passes its own bar. The bars are 0.401 for a young register and 0.583 for a mature one (filing.py).

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `winner_passes_of_some_passes_equal`: with one bar for all, if the winner has the largest match and some register
  passes, the winner passes. (The converse is immediate.)
* `disagree_needs_lower_bar`: with bars b, if some register i passes (b i <= m i) but the best-matching winner w fails
  (m w < b w), then b i < b w. With two bars, the rules disagree only when i is young, w is mature, and the cue's best
  match lies below the mature bar: a cue resembling a mature memory, but not enough to be accepted by it, that a young
  register would accept. The computed rule then files the cue with the young register (after re-racing past the
  rejected winner); the race rule files it as new.

SCOPE: the race is idealized as picking the largest match; finite margins, noise and the race's dynamics are not
modelled here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.RaceFamiliarity

open Foundation.Meta

variable {ι : Type*}

/-- **ONE BAR: THE WINNER PASSES IFF SOMEONE DOES.** -/
theorem winner_passes_of_some_passes_equal (m : ι → ℝ) (w : ι) (hw : ∀ i, m i ≤ m w) {β : ℝ}
    (h : ∃ i, β ≤ m i) : β ≤ m w := by
  obtain ⟨i, hi⟩ := h
  exact hi.trans (hw i)

/-- **UNEQUAL BARS: A DISAGREEMENT NEEDS A LOWER BAR THAN THE WINNER'S.** -/
theorem disagree_needs_lower_bar (m b : ι → ℝ) (w i : ι) (hw : ∀ j, m j ≤ m w)
    (hi : b i ≤ m i) (hfail : m w < b w) : b i < b w := by
  have := hw i
  linarith

/-! ## Bounded theorem-graph surface -/

def node_disagree_needs_lower_bar : NodeMeta :=
  { decl := ``disagree_needs_lower_bar, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: organism.py familiarity='race', the race's winner tested against its own acceptance bar replaces the scan of every register (DESIGN 11.64)",
                "receipt: filing.py ACCEPT_BAR_YOUNG 0.401, ACCEPT_BAR_MATURE 0.583"],
    title := "If the best-matching winner fails its bar while another register passes its own, that register's bar is lower: race-decided familiarity differs from the scan only for a young register accepting a cue that a mature one matches better but below its bar",
    paper := "RaceFamiliarity.lean; v15/DESIGN.md 11.64" }

def node_winner_passes_of_some_passes_equal : NodeMeta :=
  { decl := ``winner_passes_of_some_passes_equal, rung := 0, kind := .proven, root := .mathematics,
    title := "With one bar for all, if some register passes and the winner has the largest match, the winner passes",
    paper := "RaceFamiliarity.lean" }

end Foundation.Rung0.RaceFamiliarity
