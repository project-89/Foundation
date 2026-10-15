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

/-! ### A linked structural NPD directed-phase process -/

/-- A finite prefix of structural NPD component quotients equipped with phase,
mass, and directed-coupling states at every node count.  The compatibility
fields say that the state produced at a selected quotient is literally the
state used at its component-count level.  This is an abstract exact graph
family, not a theorem that Foundation's runtime component finder, FoldCurrent,
Fiedler proxy, or residual-power instrument constructs these fields. -/
structure NPDDirectedGeometricProcess where
  geometry : NPDGeometricComponentSystem
  depth : ℕ
  activeSize : ℕ → ℕ
  activeSize_pos : ∀ level ≤ depth, 0 < activeSize level
  activeSize_succ : ∀ level < depth,
    activeSize (level + 1) = geometry.componentCount (activeSize level)
  mass : ∀ n, Fin n → ℝ
  phase : ∀ n, EuclideanSpace ℝ (Fin n)
  coupling : ∀ n, Fin n → Fin n → ℝ
  radius : ∀ n, Fin n → ℝ
  mass_pos : ∀ n a, 0 < mass n a
  radius_nonneg : ∀ n a, 0 ≤ radius n a
  adjacency_iff_coupled : ∀ n a b,
    (geometry.level n).adj a b ↔
      coupling n a b ≠ 0 ∨ coupling n b a ≠ 0
  coherence_eq_phase : ∀ n a b,
    (geometry.level n).coherence a b =
      Real.cos (phase n a - phase n b)
  cluster : ∀ l : Fin depth,
    Fin (geometry.componentCount (activeSize l.val))
  approximatelyLocked : ∀ l : Fin depth,
    ApproximatelyLocked (geometry.level (activeSize l.val)).parentOf
      (phase (activeSize l.val))
      (phase (geometry.componentCount (activeSize l.val)))
      (radius (activeSize l.val))
  mass_compatible : ∀ l : Fin depth,
    mass (geometry.componentCount (activeSize l.val)) =
      clusterMass (geometry.level (activeSize l.val)).parentOf
        (mass (activeSize l.val))
  coupling_compatible : ∀ l : Fin depth,
    coupling (geometry.componentCount (activeSize l.val)) =
      normalizedDirectedCoupling (geometry.level (activeSize l.val)).parentOf
        (mass (activeSize l.val)) (coupling (activeSize l.val))

/-- The concrete directed quotient step at one active structural level. -/
noncomputable def NPDDirectedGeometricProcess.stepAt
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth) :
    DirectedAggregateQuotientStep where
  childCount := process.activeSize l.val
  parentCount := process.geometry.componentCount (process.activeSize l.val)
  parentOf := (process.geometry.level (process.activeSize l.val)).parentOf
  parent_surjective :=
    (process.geometry.level (process.activeSize l.val)).parent_surjective
  mass := process.mass (process.activeSize l.val)
  mass_pos := process.mass_pos (process.activeSize l.val)
  coupling := process.coupling (process.activeSize l.val)
  childPhase := process.phase (process.activeSize l.val)
  parentPhase :=
    process.phase (process.geometry.componentCount (process.activeSize l.val))
  radius := process.radius (process.activeSize l.val)
  radius_nonneg := process.radius_nonneg (process.activeSize l.val)
  approximatelyLocked := process.approximatelyLocked l
  cluster := process.cluster l

/-- Every active structural step obtains its aggregate estimate from the actual
directed quotient theorem. -/
theorem NPDDirectedGeometricProcess.local_aggregate_error
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth) :
    |(process.stepAt l).childAggregate -
        (process.stepAt l).coarseAggregate| ≤
      (process.stepAt l).localErrorBound :=
  (process.stepAt l).local_aggregate_error

/-- The coarse observable at level `l` is definitionally computed with the
mass and coupling state recorded at the component-count level. -/
theorem NPDDirectedGeometricProcess.coarseAggregate_eq_nextState
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth) :
    (process.stepAt l).coarseAggregate =
      directPhaseComponent
        (process.coupling
          (process.geometry.componentCount (process.activeSize l.val)))
        (process.cluster l)
        (process.phase
          (process.geometry.componentCount (process.activeSize l.val))) := by
  have h := congrArg
    (fun K ↦ directPhaseComponent K (process.cluster l)
      (process.phase
        (process.geometry.componentCount (process.activeSize l.val))))
    (process.coupling_compatible l).symm
  simpa [NPDDirectedGeometricProcess.stepAt,
    DirectedAggregateQuotientStep.coarseAggregate] using h

/-- Successive active sizes are the actual component counts, and the coarse
observable uses the state recorded at precisely that component count.  Keeping
the cardinal equality visible avoids hiding dependent `Fin` transport. -/
theorem NPDDirectedGeometricProcess.coarseAggregate_and_successorSize
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth) :
    (process.stepAt l).coarseAggregate =
        directPhaseComponent
          (process.coupling
            (process.geometry.componentCount (process.activeSize l.val)))
          (process.cluster l)
          (process.phase
            (process.geometry.componentCount (process.activeSize l.val))) ∧
      process.activeSize (l.val + 1) =
        process.geometry.componentCount (process.activeSize l.val) :=
  ⟨process.coarseAggregate_eq_nextState l,
    process.activeSize_succ l.val l.isLt⟩

/-- The full quotient carrier recorded at an active level is the next stored
mass/coupling state, while the shared phase family is indexed at the same
successor cardinality.  No runtime constructor for this compatibility is
claimed. -/
theorem NPDDirectedGeometricProcess.successor_state_compatible
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth) :
    process.activeSize (l.val + 1) =
        process.geometry.componentCount (process.activeSize l.val) ∧
      process.mass (process.geometry.componentCount (process.activeSize l.val)) =
        clusterMass
          (process.geometry.level (process.activeSize l.val)).parentOf
          (process.mass (process.activeSize l.val)) ∧
      process.coupling
          (process.geometry.componentCount (process.activeSize l.val)) =
        normalizedDirectedCoupling
          (process.geometry.level (process.activeSize l.val)).parentOf
          (process.mass (process.activeSize l.val))
          (process.coupling (process.activeSize l.val)) :=
  ⟨process.activeSize_succ l.val l.isLt, process.mass_compatible l,
    process.coupling_compatible l⟩

/-- A coherence-connected active structural level simultaneously has zero
structural depth and the derived directed aggregate approximation. -/
theorem NPDDirectedGeometricProcess.connected_npd_zero_and_local_error
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth)
    (hconnected : CoherentConnected
      (process.geometry.level (process.activeSize l.val)).adj
      (process.geometry.level (process.activeSize l.val)).coherence
      (process.geometry.level (process.activeSize l.val)).threshold) :
    npd process.geometry.componentCount (process.activeSize l.val) = 0 ∧
      |(process.stepAt l).childAggregate -
          (process.stepAt l).coarseAggregate| ≤
        (process.stepAt l).localErrorBound :=
  ⟨process.geometry.npd_eq_zero_of_coherentConnected
      (process.activeSize l.val) hconnected,
    process.local_aggregate_error l⟩

/-- A genuine active structural split simultaneously contributes at least one
unit of structural NPD and retains the same derived aggregate estimate. -/
theorem NPDDirectedGeometricProcess.split_npd_positive_and_local_error
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth)
    (hsplit : Splits
      (process.geometry.level (process.activeSize l.val)).adj
      (process.geometry.level (process.activeSize l.val)).coherence
      (process.geometry.level (process.activeSize l.val)).threshold) :
    1 ≤ npd process.geometry.componentCount (process.activeSize l.val) ∧
      |(process.stepAt l).childAggregate -
          (process.stepAt l).coarseAggregate| ≤
        (process.stepAt l).localErrorBound :=
  ⟨process.geometry.one_le_npd_of_splits (process.activeSize l.val) hsplit,
    process.local_aggregate_error l⟩

/-! ### Formal registry nodes -/

def node_npd_eq_zero_of_coherentConnected : NodeMeta :=
  { decl := ``NPDGeometricComponentSystem.npd_eq_zero_of_coherentConnected,
    rung := 0, kind := .proven, root := .unrooted,
    title := "Concrete geometric component-count bridge: an exact coherence-connected CoherentBond level has structural npd=0",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold structural bridge" }

def node_one_le_npd_of_geometric_splits : NodeMeta :=
  { decl := ``NPDGeometricComponentSystem.one_le_npd_of_splits,
    rung := 0, kind := .proven, root := .unrooted,
    title := "Concrete geometric component-count bridge: a genuine exact CoherentBond split gives structural npd at least one, with componentCount n <= n",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold structural bridge" }

def node_npdFold_locked_directed_aggregation : NodeMeta :=
  { decl := ``npdFold_locked_directed_aggregation, rung := 0, kind := .proven, root := .unrooted,
    title := "Structural NPD directed-phase bridge: a positive-mass snapshot whose coupling support, cosine coherence, and exact CoherentBond components are explicit has exact locked mass-weighted quotient aggregation",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer F" }

def node_npdFold_approx_directed_aggregation : NodeMeta :=
  { decl := ``npdFold_approx_directed_aggregation, rung := 0, kind := .proven, root := .unrooted,
    title := "Structural NPD directed-phase bridge: the same coupling-supported cosine-coherence snapshot has explicit per-child-radius mass-weighted directed quotient error",
    paper := "RSCH-2f74eb67bf4fd7bd9b42; NPD-Fold geometric coarsening layer F" }

end Foundation.Rung0
