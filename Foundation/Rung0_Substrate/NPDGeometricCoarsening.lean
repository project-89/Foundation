/-
Rung 0 — the geometric quotient specialized to Foundation's NPD gate and its
actual directed phase dynamics.

`NestedDepth` defines structural NPD from coherence-gated connected components;
it does not itself define an oscillator ODE.  `NonreciprocalFlow` defines the
actual finite directed phase field.  `NPDDirectedOscillatorLevel` binds one
mass/coupling/phase snapshot to one exact coherence-component assignment, and
the theorems below instantiate the weighted quotient at that boundary.  They do not claim that the runtime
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

/-- One actual directed oscillator snapshot bound to the NPD gate.  The
adjacency is exactly the undirected support of the directed coupling and the
coherence weight is the cosine of this snapshot's phase difference. -/
structure NPDDirectedOscillatorLevel (child parent : ℕ)
    extends NPDGeometricLevel child parent where
  mass : Fin child → ℝ
  phase : EuclideanSpace ℝ (Fin child)
  coupling : Fin child → Fin child → ℝ
  mass_pos : ∀ a, 0 < mass a
  adjacency_iff_coupled : ∀ a b,
    adj a b ↔ coupling a b ≠ 0 ∨ coupling b a ≠ 0
  coherence_eq_phase : ∀ a b,
    coherence a b = Real.cos (phase a - phase b)

/-- Exact NPD-Fold aggregation on a perfectly locked coherence-component
fiber, using the actual directed phase component and the mass-normalized
directed quotient. -/
theorem npdFold_locked_directed_aggregation
    (level : NPDDirectedOscillatorLevel child parent)
    (phi : EuclideanSpace ℝ (Fin parent))
    (hlocked : level.phase = prolongPhase level.parentOf phi)
    (i : Fin parent) :
    massWeightedAggregateComponent level.parentOf level.mass level.coupling
        level.phase i =
      directPhaseComponent
        (normalizedDirectedCoupling level.parentOf level.mass level.coupling) i phi := by
  rw [hlocked]
  exact massWeightedAggregateComponent_locked
    level.parentOf level.mass level.coupling phi i

/-- Exact autonomous NPD quotient dynamics require the visible directed
row-lumpability premise; coherence locking by itself is insufficient. -/
theorem npdFold_locked_autonomous_of_lumpable
    (level : NPDDirectedOscillatorLevel child parent)
    (phi : EuclideanSpace ℝ (Fin parent))
    (hlocked : level.phase = prolongPhase level.parentOf phi)
    (hlump : DirectedRowLumpable level.parentOf level.mass level.coupling)
    (a : Fin child) :
    directPhaseComponent level.coupling a level.phase =
      directPhaseComponent
        (normalizedDirectedCoupling level.parentOf level.mass level.coupling)
        (level.parentOf a) phi := by
  rw [hlocked]
  exact directPhaseComponent_locked_of_lumpable
    level.parentOf level.mass level.coupling phi hlump a

/-- Explicit approximate NPD-Fold error corollary.  No empirical merge
threshold, Fiedler gap, or residual-power bridge is inferred. -/
theorem npdFold_approx_directed_aggregation
    (level : NPDDirectedOscillatorLevel child parent)
    (phi : EuclideanSpace ℝ (Fin parent)) (rho : Fin child → ℝ)
    (hlock : ApproximatelyLocked level.parentOf level.phase phi rho)
    (i : Fin parent) :
    |massWeightedAggregateComponent level.parentOf level.mass level.coupling
        level.phase i -
        directPhaseComponent
          (normalizedDirectedCoupling level.parentOf level.mass level.coupling) i phi| ≤
      directedAggregateErrorBound level.parentOf level.mass level.coupling rho i :=
  massWeightedAggregateComponent_approx_locked
    level.parentOf level.mass level.coupling level.phase phi rho hlock i

/-! ### Formal registry nodes -/

def node_npdFold_locked_directed_aggregation : NodeMeta :=
  { decl := ``npdFold_locked_directed_aggregation, rung := 0, kind := .proven,
    title := "Bridge-bound NPD specialization: a positive-mass directed oscillator snapshot whose coupling support, cosine coherence, and exact CoherentBond components are explicit has exact locked mass-weighted quotient aggregation",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer F" }

def node_npdFold_approx_directed_aggregation : NodeMeta :=
  { decl := ``npdFold_approx_directed_aggregation, rung := 0, kind := .proven,
    title := "Bridge-bound NPD approximate specialization: the same coupling-supported cosine-coherence snapshot has explicit per-child-radius mass-weighted directed quotient error",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer F" }

end Foundation.Rung0
