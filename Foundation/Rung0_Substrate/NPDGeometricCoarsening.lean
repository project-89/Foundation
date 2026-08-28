/-
Rung 0 — a geometric quotient bridge to Foundation's structural NPD gate.

`NestedDepth` defines structural NPD from coherence-gated connected components;
it does not itself define an oscillator ODE.  `NonreciprocalFlow` defines a
finite directed phase field in the repository.  `NPDDirectedOscillatorLevel` binds one
mass/coupling/phase snapshot to one exact coherence-component assignment, and
the theorems below instantiate the weighted quotient at that boundary.  They do not claim that the runtime
component finder, a Fiedler certificate, or a sequence of accepted merges
satisfies these premises.  In particular, this is not a proof that the runtime
NPD instrument implements the directed snapshot below.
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

/-! ### A concrete structural component-count map for `NestedDepth.npd` -/

/-- A family of exact coherence-component assignments, one for every finite
node count.  The component count is data derived as the codomain cardinality of
each exact assignment; no depth or split conclusion is stored as a field. -/
structure NPDGeometricComponentSystem where
  componentCount : ℕ → ℕ
  level : ∀ n, NPDGeometricLevel n (componentCount n)

/-- Exact finite component assignments satisfy the size contract required by
the structural `npd` recursion. -/
theorem NPDGeometricComponentSystem.componentCount_le
    (system : NPDGeometricComponentSystem) (n : ℕ) :
    system.componentCount n ≤ n :=
  (system.level n).parent_le_child

/-- If the exact gated graph at size `n` is coherence-connected, its concrete
component count is below two and structural NPD is zero. -/
theorem NPDGeometricComponentSystem.npd_eq_zero_of_coherentConnected
    (system : NPDGeometricComponentSystem) (n : ℕ)
    (hconnected : CoherentConnected (system.level n).adj
      (system.level n).coherence (system.level n).threshold) :
    npd system.componentCount n = 0 := by
  apply npd_eq_zero_of_lt_two
  by_contra hnot
  have htwo : 2 ≤ system.componentCount n := by omega
  let i : Fin (system.componentCount n) := ⟨0, by omega⟩
  let j : Fin (system.componentCount n) := ⟨1, by omega⟩
  obtain ⟨a, ha⟩ := (system.level n).parent_surjective i
  obtain ⟨b, hb⟩ := (system.level n).parent_surjective j
  have hij : (system.level n).parentOf a = (system.level n).parentOf b :=
    ((system.level n).same_parent_iff_reachable a b).2 (hconnected a b)
  have hval := congrArg Fin.val hij
  simp [ha, hb, i, j] at hval

/-- A genuine gated split supplies two distinct exact components, so the
concrete structural NPD recursion counts at least one level. -/
theorem NPDGeometricComponentSystem.one_le_npd_of_splits
    (system : NPDGeometricComponentSystem) (n : ℕ)
    (hsplit : Splits (system.level n).adj
      (system.level n).coherence (system.level n).threshold) :
    1 ≤ npd system.componentCount n := by
  obtain ⟨a, b, hab⟩ := hsplit
  have hparents : (system.level n).parentOf a ≠ (system.level n).parentOf b := by
    intro heq
    exact hab (((system.level n).same_parent_iff_reachable a b).1 heq)
  apply one_le_npd_of_split
  have haval := ((system.level n).parentOf a).isLt
  have hbval := ((system.level n).parentOf b).isLt
  have hval : ((system.level n).parentOf a).val ≠
      ((system.level n).parentOf b).val := Fin.val_ne_of_ne hparents
  omega

/-- One bridge-bound directed oscillator snapshot sharing the NPD gate.  The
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

/-- Exact bridge-bound aggregation on a perfectly locked coherence-component
fiber, using the repository directed phase component and the mass-normalized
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

def node_npd_eq_zero_of_coherentConnected : NodeMeta :=
  { decl := ``NPDGeometricComponentSystem.npd_eq_zero_of_coherentConnected,
    rung := 0, kind := .proven,
    title := "Concrete geometric component-count bridge: an exact coherence-connected CoherentBond level has structural npd=0",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold structural bridge" }

def node_one_le_npd_of_geometric_splits : NodeMeta :=
  { decl := ``NPDGeometricComponentSystem.one_le_npd_of_splits,
    rung := 0, kind := .proven,
    title := "Concrete geometric component-count bridge: a genuine exact CoherentBond split gives structural npd at least one, with componentCount n <= n",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold structural bridge" }

def node_npdFold_locked_directed_aggregation : NodeMeta :=
  { decl := ``npdFold_locked_directed_aggregation, rung := 0, kind := .proven,
    title := "Bridge-bound NPD specialization: a positive-mass directed oscillator snapshot whose coupling support, cosine coherence, and exact CoherentBond components are explicit has exact locked mass-weighted quotient aggregation",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer F" }

def node_npdFold_approx_directed_aggregation : NodeMeta :=
  { decl := ``npdFold_approx_directed_aggregation, rung := 0, kind := .proven,
    title := "Bridge-bound NPD approximate specialization: the same coupling-supported cosine-coherence snapshot has explicit per-child-radius mass-weighted directed quotient error",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer F" }

end Foundation.Rung0
