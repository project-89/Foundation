/-
Rung 0 — the geometric quotient specialized to Foundation's NPD gate and its
actual directed phase dynamics.

`NestedDepth` defines structural NPD from coherence-gated connected components;
it does not itself define an oscillator ODE.  `NonreciprocalFlow` defines the
actual finite directed phase field.  `NPDGeometricLevel` binds one finite
component assignment to the gate, and the theorems below instantiate the
weighted quotient at that boundary.  They do not claim that the runtime
component finder, a Fiedler certificate, or a sequence of accepted merges
satisfies these premises.
-/
import Mathlib
import Foundation.Rung0_Substrate.NestedDepth
import Foundation.Rung0_Substrate.ApproximateLockedQuotient

namespace Foundation.Rung0
open Foundation.Meta

variable {child parent : ℕ}

/-- One exact NPD coherence-component assignment.  Surjectivity rules out empty
parent clusters; the biconditional says the labels are exactly the gated
reachability components, not an arbitrary partition. -/
structure NPDGeometricLevel (child parent : ℕ) where
  adj : Fin child → Fin child → Prop
  coherence : Fin child → Fin child → ℝ
  threshold : ℝ
  parentOf : Fin child → Fin parent
  parent_surjective : Function.Surjective parentOf
  same_parent_iff_reachable : ∀ a b,
    parentOf a = parentOf b ↔
      Relation.ReflTransGen (CoherentBond adj coherence threshold) a b

/-- A genuine finite component assignment cannot have more nonempty parents
than children. -/
theorem NPDGeometricLevel.parent_le_child
    (level : NPDGeometricLevel child parent) : parent ≤ child := by
  simpa using Fintype.card_le_of_surjective level.parentOf level.parent_surjective

/-- A one-level geometric split supplies the `comp n ≥ 2` premise of the real
structural NPD recursion. -/
theorem NPDGeometricLevel.one_le_npd
    (_level : NPDGeometricLevel child parent) (comp : ℕ → ℕ)
    (hcomp : comp child = parent) (hsplit : 2 ≤ parent) :
    1 ≤ npd comp child := by
  apply one_le_npd_of_split
  simpa [hcomp]

/-- A single coherent block is the NPD-zero anchor at this level. -/
theorem NPDGeometricLevel.npd_eq_zero
    (_level : NPDGeometricLevel child parent) (comp : ℕ → ℕ)
    (hcomp : comp child = parent) (hblock : parent < 2) :
    npd comp child = 0 := by
  apply npd_eq_zero_of_lt_two
  rw [hcomp]
  omega

/-- Exact NPD-Fold aggregation on a perfectly locked coherence-component
fiber, using the actual directed phase component and the mass-normalized
directed quotient. -/
theorem npdFold_locked_directed_aggregation
    (level : NPDGeometricLevel child parent)
    (mass : Fin child → ℝ) (K : Fin child → Fin child → ℝ)
    (phi : EuclideanSpace ℝ (Fin parent)) (i : Fin parent) :
    massWeightedAggregateComponent level.parentOf mass K
        (prolongPhase level.parentOf phi) i =
      directPhaseComponent
        (normalizedDirectedCoupling level.parentOf mass K) i phi :=
  massWeightedAggregateComponent_locked level.parentOf mass K phi i

/-- Exact autonomous NPD quotient dynamics require the visible directed
row-lumpability premise; coherence locking by itself is insufficient. -/
theorem npdFold_locked_autonomous_of_lumpable
    (level : NPDGeometricLevel child parent)
    (mass : Fin child → ℝ) (K : Fin child → Fin child → ℝ)
    (phi : EuclideanSpace ℝ (Fin parent))
    (hlump : DirectedRowLumpable level.parentOf mass K) (a : Fin child) :
    directPhaseComponent K a (prolongPhase level.parentOf phi) =
      directPhaseComponent
        (normalizedDirectedCoupling level.parentOf mass K)
        (level.parentOf a) phi :=
  directPhaseComponent_locked_of_lumpable
    level.parentOf mass K phi hlump a

/-- Explicit approximate NPD-Fold error corollary.  No empirical merge
threshold, Fiedler gap, or residual-power bridge is inferred. -/
theorem npdFold_approx_directed_aggregation
    (level : NPDGeometricLevel child parent)
    (mass : Fin child → ℝ) (K : Fin child → Fin child → ℝ)
    (theta : EuclideanSpace ℝ (Fin child))
    (phi : EuclideanSpace ℝ (Fin parent)) (rho : Fin child → ℝ)
    (hlock : ApproximatelyLocked level.parentOf theta phi rho)
    (i : Fin parent) :
    |massWeightedAggregateComponent level.parentOf mass K theta i -
        directPhaseComponent
          (normalizedDirectedCoupling level.parentOf mass K) i phi| ≤
      directedAggregateErrorBound level.parentOf mass K rho i :=
  massWeightedAggregateComponent_approx_locked
    level.parentOf mass K theta phi rho hlock i

/-! ### Formal registry nodes -/

def node_npdFold_locked_directed_aggregation : NodeMeta :=
  { decl := ``npdFold_locked_directed_aggregation, rung := 0, kind := .proven,
    title := "Actual NPD specialization: a coherence-component assignment on the real CoherentBond gate inherits exact mass-weighted aggregation for the actual directed phase field",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer F" }

def node_npdFold_approx_directed_aggregation : NodeMeta :=
  { decl := ``npdFold_approx_directed_aggregation, rung := 0, kind := .proven,
    title := "Actual NPD approximate specialization: per-child phase radii control the mass-weighted directed quotient error with all constants exposed",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer F" }

end Foundation.Rung0
