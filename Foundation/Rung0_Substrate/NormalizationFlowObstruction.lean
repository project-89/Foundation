/-
Rung 0 (substrate) — exact ambient-flow obstruction for non-injective blocks.

This module states the narrow negative theorem honestly.  A genuine two-sided
`Flow` has inverse-time maps, so every finite-time slice is a homeomorphism and
therefore injective.  Consequently a genuinely non-injective block cannot equal
such a slice.  One sufficient route to block non-injectivity is explicit
factorization through a non-injective normalization with no restoring bypass.

BOUNDARY:
* Merely containing a non-injective normalization does not prove that a residual
  block is non-injective: a bypass can restore injectivity.
* The result does not obstruct a flow on normalized equivalence classes, a
  differential-algebraic system, a hybrid projection/reset system, or a
  genuinely discrete map.
* No ordinary or trained transformer is identified with the abstract `block`.
* Local Lipschitz regularity is a standard route to uniqueness, but this module
  assumes the stronger final object—a genuine global two-sided `Flow`—rather
  than claiming local regularity alone supplies backward/global existence.
-/
import Mathlib.Dynamics.Flow
import Foundation.Meta

namespace Foundation.Rung0

open Foundation.Meta Function

/-- A map `block` factors entirely through `normalization` when all ambient
information reaching the block output passes through the normalized state.
This premise intentionally excludes an injectivity-restoring residual bypass. -/
def FactorsThrough {α β γ : Type*}
    (block : α → γ) (normalization : α → β) : Prop :=
  ∃ post : β → γ, block = post ∘ normalization

/-- Any time slice of a genuine two-sided flow is injective.  Its inverse is
the slice at negative time, packaged by `Flow.toHomeomorph`. -/
theorem flowTime_injective
    {τ α : Type*} [AddCommGroup τ] [TopologicalSpace τ] [IsTopologicalAddGroup τ]
    [TopologicalSpace α] (φ : Flow τ α) (t : τ) : Injective (φ t) :=
  (φ.toHomeomorph t).injective

/-- Postprocessing cannot distinguish a pair already identified by the map on
its right. -/
theorem not_injective_comp_of_not_injective_right
    {α β γ : Type*} (normalization : α → β) (post : β → γ)
    (hnorm : ¬ Injective normalization) :
    ¬ Injective (post ∘ normalization) := by
  intro hcomp
  exact hnorm fun x y hxy => hcomp (congrArg post hxy)

/-- Explicit factorization through a non-injective map makes the whole block
non-injective.  This is the precise no-restoring-bypass premise. -/
theorem not_injective_of_factorsThrough
    {α β γ : Type*} (block : α → γ) (normalization : α → β)
    (hfactor : FactorsThrough block normalization)
    (hnorm : ¬ Injective normalization) :
    ¬ Injective block := by
  obtain ⟨post, rfl⟩ := hfactor
  exact not_injective_comp_of_not_injective_right normalization post hnorm

/-- Abstract uniqueness form of the obstruction.  Any candidate finite-time
map with a left inverse is injective, so it cannot equal a non-injective block. -/
theorem noninjectiveBlock_ne_map_of_leftInverse
    {α : Type*} (block forward backward : α → α)
    (hblock : ¬ Injective block) (hleft : LeftInverse backward forward) :
    block ≠ forward := by
  intro heq
  apply hblock
  rw [heq]
  exact hleft.injective

/-- **Ambient-flow obstruction.** A genuinely non-injective block cannot equal
a time slice of a genuine two-sided flow on the same ambient space. -/
theorem noninjectiveBlock_ne_flowTime
    {τ α : Type*} [AddCommGroup τ] [TopologicalSpace τ] [IsTopologicalAddGroup τ]
    [TopologicalSpace α] (block : α → α) (hblock : ¬ Injective block)
    (φ : Flow τ α) (t : τ) :
    block ≠ φ t := by
  intro heq
  apply hblock
  rw [heq]
  exact flowTime_injective φ t

/-- Factor-through specialization: if the ambient block factors entirely
through a non-injective normalization, with no injectivity-restoring bypass,
then it cannot equal a time slice of a genuine ambient two-sided flow. -/
theorem normalizationFactoredBlock_ne_flowTime
    {τ α β : Type*} [AddCommGroup τ] [TopologicalSpace τ] [IsTopologicalAddGroup τ]
    [TopologicalSpace α]
    (block : α → α) (normalization : α → β)
    (hfactor : FactorsThrough block normalization)
    (hnorm : ¬ Injective normalization) (φ : Flow τ α) (t : τ) :
    block ≠ φ t :=
  noninjectiveBlock_ne_flowTime block
    (not_injective_of_factorsThrough block normalization hfactor hnorm) φ t

def node_flowTime_injective : NodeMeta :=
  { decl := ``flowTime_injective, rung := 0, kind := .proven, root := .mathematics,
    title := "Every time slice of a genuine two-sided flow is injective (inverse time gives a homeomorphism)",
    paper := "LMHYP-0028; RSCH-a8e32efcd2d0b51859e4" }

def node_noninjectiveBlock_ne_flowTime : NodeMeta :=
  { decl := ``noninjectiveBlock_ne_flowTime, rung := 0, kind := .proven, root := .mathematics,
    title := "A genuinely non-injective ambient block cannot equal a time slice of a genuine two-sided flow",
    paper := "LMHYP-0028; RSCH-a8e32efcd2d0b51859e4" }

def node_normalizationFactoredBlock_ne_flowTime : NodeMeta :=
  { decl := ``normalizationFactoredBlock_ne_flowTime, rung := 0, kind := .proven, root := .mathematics,
    title := "No-restoring-bypass specialization: factorization through non-injective normalization obstructs an ambient flow time slice",
    paper := "LMHYP-0028; RSCH-a8e32efcd2d0b51859e4" }

end Foundation.Rung0
