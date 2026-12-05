/-
Rung 0 (substrate) — exact-real counterexamples for the current scalar engine writer.

The clean production method `CouplingField::apply_dk_fast` updates one directed
half-edge at a time.  It admits a write whenever only the proposed delta is finite,
then projects `K_slow + K_fast` back to the configured rails.  Its caller currently
invokes the method independently for every half-edge.

This module isolates two structural counterexamples below IEEE-754:

* equal *clamped* totals can conceal unequal raw fast components, after which a common
  scalar delta produces unequal post totals;
* if one half-edge applies a scalar delta and the reverse half silently skips, an
  initially equal pair becomes unequal because there is no pair-atomic rollback.

HONEST SCOPE: these theorems are exact-real countermodels of premises used at the
current source boundary.  They are not an f32 semantics, a proof about compiled Rust,
or a theorem that every engine execution violates reciprocity.  The adjacent pinned
Rust excerpt and Python certificate demonstrate concrete binary32 witnesses.  This is
registered rejection evidence, not production safety evidence and not a living-mind
claim.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

noncomputable section

/-- The information-destroying visible-total comparison used by the current debug
reciprocity guard: reconstruct the total and clamp it before comparing halves. -/
def engineVisibleClampedTotal
    (lower upper slow fast : ℝ) : ℝ :=
  max lower (min upper (slow + fast))

/-- Exact-real shadow of the arithmetic order in one accepted scalar
`apply_dk_fast` call.  It returns the stored fast residual, not a transaction
disposition. -/
def currentEngineFiniteScalarWrite
    (lower upper slow fast delta : ℝ) : ℝ :=
  let updatedFast := fast + delta
  let rawTotal := slow + updatedFast
  let clamped := max lower (min upper rawTotal)
  clamped - slow

/-- `none` models the current finite-delta guard silently skipping one scalar call.
The other half-edge may already have committed because the source boundary is not a
pair transaction. -/
def currentEngineMaybeScalarWrite
    (lower upper slow fast : ℝ) (delta : Option ℝ) : ℝ :=
  match delta with
  | none => fast
  | some dk => currentEngineFiniteScalarWrite lower upper slow fast dk

/-- Concrete rail-hidden asymmetry: the pre-write visible totals are both 10, but a
common `-15` delta leaves the two stored/reconstructed totals at 5 and 10.  Therefore
equality after clamping is too weak to justify independent reciprocal writes. -/
theorem currentEngine_railHiddenGuard_counterexample :
    engineVisibleClampedTotal 0 10 0 20 =
        engineVisibleClampedTotal 0 10 0 30 ∧
      0 + currentEngineFiniteScalarWrite 0 10 0 20 (-15) ≠
        0 + currentEngineFiniteScalarWrite 0 10 0 30 (-15) := by
  norm_num [engineVisibleClampedTotal, currentEngineFiniteScalarWrite]

/-- Concrete lack-of-rollback counterexample: both halves start at `1/2`; one accepts
`-1/8` while the reverse call silently skips.  The resulting pair is `3/8` versus
`1/2`. -/
theorem currentEngine_silentSkip_counterexample :
    currentEngineMaybeScalarWrite 0 1 0 (1 / 2) (some (-1 / 8)) ≠
      currentEngineMaybeScalarWrite 0 1 0 (1 / 2) none := by
  norm_num [currentEngineMaybeScalarWrite, currentEngineFiniteScalarWrite]

/-! ### Node records — proved rejection witnesses, not positive engine contracts. -/

def node_currentEngine_railHiddenGuard_counterexample : NodeMeta :=
  { decl := ``currentEngine_railHiddenGuard_counterexample
    rung := 0
    kind := .proven
    root := .controller
    title := "CURRENT ENGINE CANDIDATE REJECTION (EXACT-REAL COUNTEREXAMPLE): equality of rail-clamped totals can hide unequal components; the same accepted scalar delta then produces unequal reciprocal halves, so the clamped-total guard cannot justify a pair-preservation claim"
    paper := "docs/EP_RUNTIME_BRIDGE_ENGINE_REJECTION_2026-07-17.md sections 2-6" }

def node_currentEngine_silentSkip_counterexample : NodeMeta :=
  { decl := ``currentEngine_silentSkip_counterexample
    rung := 0
    kind := .proven
    root := .controller
    title := "CURRENT ENGINE CANDIDATE REJECTION (EXACT-REAL COUNTEREXAMPLE): independent half-edge calls plus a silent scalar skip can split an initially equal pair; no pair-atomic rollback or typed disposition is present in this model"
    paper := "docs/EP_RUNTIME_BRIDGE_ENGINE_REJECTION_2026-07-17.md sections 2-6" }

end

end Foundation.Rung0
