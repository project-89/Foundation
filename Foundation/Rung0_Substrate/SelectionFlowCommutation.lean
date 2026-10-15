/-
Rung 0 — when budget-one selection commutes with directed residual-flow evaluation.

Candidate-pair preservation and a separate residual sign margin are explicit premises.  R28's
observed agreement rates motivate these obligations but do not prove them and do not choose their
margins.  No threshold may be selected from R27/R28.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.TopOneMarginStability
import Foundation.Rung0_Substrate.TransitiveTriadResidualAlgebra

namespace Foundation.Rung0

open Foundation.Meta

variable {α : Type*}

structure CandidatePair (α : Type*) where
  native : α
  path : α
  deriving DecidableEq

def selectedFlowDifference (flow : α → ℝ) (pair : CandidatePair α) : ℝ :=
  flow pair.native - flow pair.path

/-- Preserving the selected native/path pair preserves every candidate-level flow difference. -/
theorem selectedPair_preserves_flowDifference
    (flow : α → ℝ) {pair pair' : CandidatePair α} (hpair : pair' = pair) :
    selectedFlowDifference flow pair' = selectedFlowDifference flow pair := by
  subst pair'
  rfl

/-- A perturbation smaller than the absolute nonzero residual margin cannot flip its sign. -/
theorem residualSign_preserved_of_error_lt_abs {p p' : ℝ}
    (herror : |p' - p| < |p|) :
    (0 < p → 0 < p') ∧ (p < 0 → p' < 0) := by
  constructor
  · intro hp
    have h := (abs_lt.mp herror).1
    rw [abs_of_pos hp] at h
    linarith
  · intro hp
    have h := (abs_lt.mp herror).2
    rw [abs_of_neg hp] at h
    linarith

/-- Explicit channel-margin version for the R28 serial-plus-bypass decomposition. -/
theorem channelMargin_preserves_residualSign
    {serial bypass serial' bypass' : ℝ}
    (hmargin : |(serial' - serial) + (bypass' - bypass)| < |serial + bypass|) :
    (0 < serial + bypass → 0 < serial' + bypass') ∧
      (serial + bypass < 0 → serial' + bypass' < 0) := by
  have herr : |(serial' + bypass') - (serial + bypass)| < |serial + bypass| := by
    convert hmargin using 1 <;> ring
  exact residualSign_preserved_of_error_lt_abs herr

/-- Independent native and path winner-margin certificates preserve the selected candidate pair. -/
theorem pairedTopOneSelector_invariant
    (select : (α → ℝ) → α)
    (hselect : ∀ s, IsTopOne s (select s))
    (native native' path path' : α → ℝ)
    (wn wp : α) (δn δp : ℝ)
    (hn : HasWinnerMargin native wn δn)
    (hn' : UniformScorePerturbation native native' δn)
    (hp : HasWinnerMargin path wp δp)
    (hp' : UniformScorePerturbation path path' δp) :
    CandidatePair.mk (select native') (select path') =
      CandidatePair.mk (select native) (select path) := by
  rw [topOneSelector_invariant select hselect native native' wn δn hn hn',
    topOneSelector_invariant select hselect path path' wp δp hp hp']

/-- Selection/flow commutation: explicit score margins preserve the candidate pair, hence a fixed
candidate-level residual map is evaluated on the same two arms. -/
theorem selectionFlow_commutes_of_winnerMargins
    (select : (α → ℝ) → α)
    (hselect : ∀ s, IsTopOne s (select s))
    (flow : α → ℝ)
    (native native' path path' : α → ℝ)
    (wn wp : α) (δn δp : ℝ)
    (hn : HasWinnerMargin native wn δn)
    (hn' : UniformScorePerturbation native native' δn)
    (hp : HasWinnerMargin path wp δp)
    (hp' : UniformScorePerturbation path path' δp) :
    selectedFlowDifference flow (CandidatePair.mk (select native') (select path')) =
      selectedFlowDifference flow (CandidatePair.mk (select native) (select path)) := by
  apply selectedPair_preserves_flowDifference
  exact pairedTopOneSelector_invariant select hselect native native' path path'
    wn wp δn δp hn hn' hp hp'

def node_channelMargin_preserves_residualSign : NodeMeta :=
  { decl := ``channelMargin_preserves_residualSign, rung := 0, kind := .proven, root := .mathematics,
    title := "Serial-plus-bypass residual sign is preserved when the supplied total channel error is smaller than the supplied nonzero residual margin",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

def node_pairedTopOneSelector_invariant : NodeMeta :=
  { decl := ``pairedTopOneSelector_invariant, rung := 0, kind := .proven, root := .controller,
    title := "Independent native/path winner-margin certificates preserve the budget-one candidate pair",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

def node_selectionFlow_commutes_of_winnerMargins : NodeMeta :=
  { decl := ``selectionFlow_commutes_of_winnerMargins, rung := 0, kind := .proven, root := .controller,
    title := "Budget-one selection commutes with fixed candidate-level flow evaluation when both selected arms satisfy explicit winner-margin stability",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

end Foundation.Rung0
