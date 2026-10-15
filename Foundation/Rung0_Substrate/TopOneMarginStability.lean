/-
Rung 0 — budget-one selection stability from an explicit winner margin.

R28 input boundary: this module was motivated by the post-outcome R28 autopsy at external commit
`b56dae71e74a8ba38e726401cef985210facdda4` (findings SHA-256 `d40468cf...`,
results SHA-256 `43d9fbf0...`).  Those statistics are evidence only.  The margin `δ` below is a
supplied pre-measurement parameter; no threshold is selected from R27 or R28.

The theorem is deliberately selector-agnostic.  A score has a strict winner after every uniform
perturbation bounded by `δ` when its winner/competitor gap exceeds `2δ`.  A deterministic selector
that returns a top-one element must therefore return the same winner.  A separate gate exposes
abstention when the supplied margin certificate is unavailable.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0

open Foundation.Meta

variable {α : Type*}

/-- `w` strictly beats every distinct candidate under `score`. -/
def IsStrictTopOne (score : α → ℝ) (w : α) : Prop :=
  ∀ j, j ≠ w → score j < score w

/-- `w` is a (possibly tied) top-one element. -/
def IsTopOne (score : α → ℝ) (w : α) : Prop :=
  ∀ j, score j ≤ score w

/-- A supplied authorization margin: every competitor plus `2δ` lies below the winner. -/
def HasWinnerMargin (score : α → ℝ) (w : α) (δ : ℝ) : Prop :=
  0 ≤ δ ∧ ∀ j, j ≠ w → score j + 2 * δ < score w

/-- Pointwise score drift is uniformly bounded by the supplied `δ`. -/
def UniformScorePerturbation (score score' : α → ℝ) (δ : ℝ) : Prop :=
  ∀ i, |score' i - score i| ≤ δ

theorem hasWinnerMargin_strict (score : α → ℝ) (w : α) (δ : ℝ)
    (hmargin : HasWinnerMargin score w δ) :
    IsStrictTopOne score w := by
  intro j hj
  have hgap := hmargin.2 j hj
  linarith [hmargin.1]

/-- The direct `2δ` theorem: a uniformly `δ`-perturbed score preserves the strict winner. -/
theorem topOne_stable_of_winnerMargin (score score' : α → ℝ) (w : α) (δ : ℝ)
    (hmargin : HasWinnerMargin score w δ)
    (hperturb : UniformScorePerturbation score score' δ) :
    IsStrictTopOne score' w := by
  intro j hj
  have hjb := (abs_le.mp (hperturb j)).2
  have hwb := (abs_le.mp (hperturb w)).1
  have hgap := hmargin.2 j hj
  linarith

theorem strictTopOne_eq_of_topOne (score : α → ℝ) {w v : α}
    (hw : IsStrictTopOne score w) (hv : IsTopOne score v) :
    v = w := by
  by_contra hvw
  have hlt := hw v hvw
  have hle := hv w
  linarith

/-- Any deterministic selector satisfying the top-one contract is invariant under the margin. -/
theorem topOneSelector_invariant
    (select : (α → ℝ) → α)
    (hselect : ∀ s, IsTopOne s (select s))
    (score score' : α → ℝ) (w : α) (δ : ℝ)
    (hmargin : HasWinnerMargin score w δ)
    (hperturb : UniformScorePerturbation score score' δ) :
    select score = select score' := by
  have hbase : select score = w :=
    strictTopOne_eq_of_topOne score (hasWinnerMargin_strict score w δ hmargin) (hselect score)
  have hnext : select score' = w :=
    strictTopOne_eq_of_topOne score'
      (topOne_stable_of_winnerMargin score score' w δ hmargin hperturb) (hselect score')
  exact hbase.trans hnext.symm

inductive BudgetOneDecision (α : Type*) where
  | select (winner : α)
  | abstain
  deriving DecidableEq

/-- A transparent abstention gate.  The caller supplies `δ`; the definition does not tune it. -/
noncomputable def marginAuthorizedTopOne [DecidableEq α]
    (score : α → ℝ) (w : α) (δ : ℝ) : BudgetOneDecision α := by
  classical
  exact if h : HasWinnerMargin score w δ then .select w else .abstain

theorem marginAuthorizedTopOne_select_iff [DecidableEq α]
    (score : α → ℝ) (w : α) (δ : ℝ) :
    marginAuthorizedTopOne score w δ = .select w ↔ HasWinnerMargin score w δ := by
  classical
  simp [marginAuthorizedTopOne]

theorem marginAuthorizedTopOne_abstains [DecidableEq α]
    (score : α → ℝ) (w : α) (δ : ℝ)
    (h : ¬ HasWinnerMargin score w δ) :
    marginAuthorizedTopOne score w δ = .abstain := by
  classical
  simp [marginAuthorizedTopOne, h]

def node_topOne_stable_of_winnerMargin : NodeMeta :=
  { decl := ``topOne_stable_of_winnerMargin, rung := 0, kind := .proven, root := .controller,
    title := "A winner/competitor gap above twice a supplied uniform score-error bound preserves the strict top-one winner; no empirical threshold is selected",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

def node_topOneSelector_invariant : NodeMeta :=
  { decl := ``topOneSelector_invariant, rung := 0, kind := .proven, root := .controller,
    title := "Every deterministic selector satisfying the top-one contract is invariant under an explicit winner margin and uniform perturbation bound",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

def node_marginAuthorizedTopOne_abstains : NodeMeta :=
  { decl := ``marginAuthorizedTopOne_abstains, rung := 0, kind := .proven, root := .controller,
    title := "Budget-one selection abstains when the supplied margin authorization is absent; the margin is an input, never tuned from R27/R28",
    paper := "R28 selection autopsy b56dae71e; evidence-only motivation" }

end Foundation.Rung0
