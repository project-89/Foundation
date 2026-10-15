/-
Rung 0 (substrate) — TYPED CURRENT–MEMORY SEPARATION.

This file gives the reciprocal coupling memory and antisymmetric phase current genuinely different
types.  Each is a subspace wrapper carrying its defining invariant, so exchanging them is ill-typed:

  * `ReciprocalMemory n` contains only symmetric coupling vectors;
  * `DirectedCurrent n` contains only antisymmetric coupling vectors.

The stored directed current drives phase while both coupling-coordinate velocities are zero.  The
trajectory theorem is deliberately an explicit supplied-coordinate positive control: it lifts one
phase path while reusing the same supplied typed memory and current.  Consequently its complete
memory coordinate, and every pure readout of that coordinate, agree at every pair of times by
construction.  This is not a theorem that pointwise zero velocity makes arbitrary solutions globally
constant, and it is not learned or empirical memory evidence.

The rank-one write theorem is equally narrow.  It changes only the typed reciprocal-memory coordinate
and detects a write only when the new reciprocal code overlaps the selected prior reciprocal code and
the reciprocal-code encoding is nonzero.  The existing `segregated_escape` theorem remains the
orthogonal hostile boundary; no all-write detector is claimed.
-/
import Foundation.Rung0_Substrate.NonreciprocalFlow
import Foundation.Rung0_Substrate.RetentionPlasticity

namespace Foundation.Rung0
open Foundation.Meta

set_option synthInstance.maxHeartbeats 200000

abbrev CurrentMemoryPhase (n : ℕ) := EuclideanSpace ℝ (Fin n)
abbrev CurrentMemoryCoupling (n : ℕ) := EuclideanSpace ℝ (Fin n × Fin n)

/-- Symmetric coupling vectors form the reciprocal-memory subspace. -/
noncomputable def reciprocalMemorySubspace (n : ℕ) :
    Submodule ℝ (CurrentMemoryCoupling n) where
  carrier := {v | ∀ i j : Fin n, v (i, j) = v (j, i)}
  zero_mem' := by
    intro i j
    rfl
  add_mem' := by
    intro x y hx hy i j
    change x (i, j) + y (i, j) = x (j, i) + y (j, i)
    rw [hx i j, hy i j]
  smul_mem' := by
    intro a x hx i j
    change a * x (i, j) = a * x (j, i)
    rw [hx i j]

/-- Antisymmetric coupling vectors form the directed-current subspace. -/
noncomputable def directedCurrentSubspace (n : ℕ) :
    Submodule ℝ (CurrentMemoryCoupling n) where
  carrier := {v | ∀ i j : Fin n, v (i, j) = -v (j, i)}
  zero_mem' := by
    intro i j
    simp
  add_mem' := by
    intro x y hx hy i j
    change x (i, j) + y (i, j) = -(x (j, i) + y (j, i))
    rw [hx i j, hy i j]
    ring
  smul_mem' := by
    intro a x hx i j
    change a * x (i, j) = -(a * x (j, i))
    rw [hx i j]
    ring

/-- A reciprocal-memory value is an invariant-carrying symmetric subspace wrapper. -/
abbrev ReciprocalMemory (n : ℕ) := ↥(reciprocalMemorySubspace n)

/-- A directed-current value is a distinct invariant-carrying antisymmetric wrapper. -/
abbrev DirectedCurrent (n : ℕ) := ↥(directedCurrentSubspace n)

abbrev CurrentMemoryState (n : ℕ) :=
  CurrentMemoryPhase n × (ReciprocalMemory n × DirectedCurrent n)

/-- Project a raw matrix into the reciprocal-memory wrapper through its symmetric part. -/
noncomputable def reciprocalMemoryOfMatrix {n : ℕ}
    (K : Fin n → Fin n → ℝ) : ReciprocalMemory n :=
  ⟨couplingVec (symPart K), by
    intro i j
    simp only [couplingVec_apply, symPart]
    ring⟩

/-- Project a raw matrix into the directed-current wrapper through its antisymmetric part. -/
noncomputable def directedCurrentOfMatrix {n : ℕ}
    (K : Fin n → Fin n → ℝ) : DirectedCurrent n :=
  ⟨couplingVec (antisymPart K), by
    intro i j
    simp only [couplingVec_apply]
    exact antisymPart_antisym K i j⟩

def reciprocalMemoryMatrix {n : ℕ}
    (memory : ReciprocalMemory n) : Fin n → Fin n → ℝ :=
  fun i j => memory.1 (i, j)

def directedCurrentMatrix {n : ℕ}
    (current : DirectedCurrent n) : Fin n → Fin n → ℝ :=
  fun i j => current.1 (i, j)

theorem reciprocalMemoryMatrix_symmetric {n : ℕ}
    (memory : ReciprocalMemory n) (i j : Fin n) :
    reciprocalMemoryMatrix memory i j = reciprocalMemoryMatrix memory j i :=
  memory.2 i j

theorem directedCurrentMatrix_antisymmetric {n : ℕ}
    (current : DirectedCurrent n) (i j : Fin n) :
    directedCurrentMatrix current i j = -directedCurrentMatrix current j i :=
  current.2 i j

theorem reciprocalMemoryOfMatrix_apply {n : ℕ}
    (K : Fin n → Fin n → ℝ) (i j : Fin n) :
    reciprocalMemoryMatrix (reciprocalMemoryOfMatrix K) i j = symPart K i j := rfl

theorem directedCurrentOfMatrix_apply {n : ℕ}
    (K : Fin n → Fin n → ℝ) (i j : Fin n) :
    directedCurrentMatrix (directedCurrentOfMatrix K) i j = antisymPart K i j := rfl

/-- A stored typed current is already exactly its antisymmetric projection. -/
theorem antisymPart_directedCurrentMatrix {n : ℕ}
    (current : DirectedCurrent n) :
    antisymPart (directedCurrentMatrix current) = directedCurrentMatrix current := by
  funext i j
  simp only [antisymPart]
  rw [directedCurrentMatrix_antisymmetric current j i]
  ring

noncomputable def separatedCurrentMemoryState {n : ℕ}
    (phase : CurrentMemoryPhase n) (memory : ReciprocalMemory n)
    (current : DirectedCurrent n) : CurrentMemoryState n :=
  (phase, (memory, current))

def currentMemoryPhase {n : ℕ} (state : CurrentMemoryState n) :
    CurrentMemoryPhase n := state.1

def currentMemoryReciprocal {n : ℕ} (state : CurrentMemoryState n) :
    ReciprocalMemory n := state.2.1

def currentMemoryDirected {n : ℕ} (state : CurrentMemoryState n) :
    DirectedCurrent n := state.2.2

/-- The stored typed directed current drives phase directly; neither coupling coordinate is written.
Its wrapper invariant proves that its matrix already equals its antisymmetric projection. -/
noncomputable def phaseOnlyCurrentField {n : ℕ}
    (state : CurrentMemoryState n) : CurrentMemoryState n :=
  (directNonreciprocalFlow
      (directedCurrentMatrix (currentMemoryDirected state))
      (currentMemoryPhase state),
    (0, 0))

@[simp] theorem phaseOnlyCurrentField_memoryVelocity {n : ℕ}
    (state : CurrentMemoryState n) :
    currentMemoryReciprocal (phaseOnlyCurrentField state) = 0 := rfl

@[simp] theorem phaseOnlyCurrentField_currentVelocity {n : ℕ}
    (state : CurrentMemoryState n) :
    currentMemoryDirected (phaseOnlyCurrentField state) = 0 := rfl

/-- At fixed phase and typed current, changing the reciprocal-memory coordinate cannot change the
phase velocity.  This is the load-bearing memory-fed-phase-drive hostile boundary. -/
theorem phaseOnlyCurrentField_phaseVelocity_memory_independent {n : ℕ}
    (phase : CurrentMemoryPhase n) (memory₁ memory₂ : ReciprocalMemory n)
    (current : DirectedCurrent n) :
    currentMemoryPhase
        (phaseOnlyCurrentField (separatedCurrentMemoryState phase memory₁ current)) =
      currentMemoryPhase
        (phaseOnlyCurrentField (separatedCurrentMemoryState phase memory₂ current)) := rfl

/-- Explicit supplied-coordinate positive-control trajectory. -/
noncomputable def phaseOnlyCurrentTrajectory {n : ℕ}
    (phaseTrajectory : ℝ → CurrentMemoryPhase n)
    (memory : ReciprocalMemory n) (current : DirectedCurrent n) (t : ℝ) :
    CurrentMemoryState n :=
  separatedCurrentMemoryState (phaseTrajectory t) memory current

/-- If the supplied phase path follows the stored typed current, its explicit product lift follows
`phaseOnlyCurrentField`. -/
theorem phaseOnlyCurrentTrajectory_hasDerivAt {n : ℕ}
    (phaseTrajectory : ℝ → CurrentMemoryPhase n)
    (memory : ReciprocalMemory n) (current : DirectedCurrent n) (t : ℝ)
    (hphase : HasDerivAt phaseTrajectory
      (directNonreciprocalFlow (directedCurrentMatrix current)
        (phaseTrajectory t)) t) :
    HasDerivAt
      (phaseOnlyCurrentTrajectory phaseTrajectory memory current)
      (phaseOnlyCurrentField
        (phaseOnlyCurrentTrajectory phaseTrajectory memory current t)) t := by
  exact hphase.prodMk
    ((hasDerivAt_const t memory).prodMk (hasDerivAt_const t current))

/-- Matrix-constructor bridge to the accepted antisymmetric direct field. -/
theorem phaseOnlyCurrentTrajectory_ofMatrices_hasDerivAt {n : ℕ}
    (phaseTrajectory : ℝ → CurrentMemoryPhase n)
    (Kmemory Kcurrent : Fin n → Fin n → ℝ) (t : ℝ)
    (hphase : HasDerivAt phaseTrajectory
      (directNonreciprocalFlow (antisymPart Kcurrent) (phaseTrajectory t)) t) :
    HasDerivAt
      (phaseOnlyCurrentTrajectory phaseTrajectory
        (reciprocalMemoryOfMatrix Kmemory) (directedCurrentOfMatrix Kcurrent))
      (phaseOnlyCurrentField
        (phaseOnlyCurrentTrajectory phaseTrajectory
          (reciprocalMemoryOfMatrix Kmemory) (directedCurrentOfMatrix Kcurrent) t)) t := by
  apply phaseOnlyCurrentTrajectory_hasDerivAt
  exact hphase

/-- Complete typed memory equality for the explicit constructed lift.  This is definitionally true
because the coordinate is supplied to this positive-control trajectory; it is not an arbitrary-solution
invariance theorem. -/
theorem phaseOnlyCurrentTrajectory_suppliedMemory {n : ℕ}
    (phaseTrajectory : ℝ → CurrentMemoryPhase n)
    (memory : ReciprocalMemory n) (current : DirectedCurrent n) (s t : ℝ) :
    currentMemoryReciprocal
        (phaseOnlyCurrentTrajectory phaseTrajectory memory current s) =
      currentMemoryReciprocal
        (phaseOnlyCurrentTrajectory phaseTrajectory memory current t) := rfl

/-- Every pure readout of that complete supplied coordinate agrees along the same explicit
constructed lift. -/
theorem phaseOnlyCurrentTrajectory_suppliedMemoryReadout {n : ℕ} {A : Type*}
    (readout : ReciprocalMemory n → A)
    (phaseTrajectory : ℝ → CurrentMemoryPhase n)
    (memory : ReciprocalMemory n) (current : DirectedCurrent n) (s t : ℝ) :
    readout (currentMemoryReciprocal
        (phaseOnlyCurrentTrajectory phaseTrajectory memory current s)) =
      readout (currentMemoryReciprocal
        (phaseOnlyCurrentTrajectory phaseTrajectory memory current t)) := rfl

/-- Rank-one update of only the typed reciprocal-memory coordinate. -/
noncomputable def overlappingRankOneMemoryWrite {n : ℕ}
    (state : CurrentMemoryState n) (newCode : ReciprocalMemory n) (a : ℝ) :
    CurrentMemoryState n :=
  (currentMemoryPhase state,
    (currentMemoryReciprocal state + a • newCode,
      currentMemoryDirected state))

/-- The accepted algebra detects exactly a nonzero reciprocal-code encoding whose new code overlaps
the selected prior reciprocal code. -/
theorem overlappingRankOneMemoryWrite_changes_readout {n : ℕ}
    (state : CurrentMemoryState n)
    (priorCode newCode : ReciprocalMemory n) (a : ℝ)
    (hoverlap : inner ℝ newCode priorCode ≠ 0)
    (hencoding : inner ℝ (a • newCode) newCode ≠ 0) :
    priorReadout
        (currentMemoryReciprocal
          (overlappingRankOneMemoryWrite state newCode a)) priorCode ≠
      priorReadout (currentMemoryReciprocal state) priorCode := by
  have hmove : inner ℝ (a • newCode) priorCode ≠ 0 :=
    plastic_write_displaces priorCode newCode a hoverlap hencoding
  intro hsame
  have hzero :
      writeDisplacement (currentMemoryReciprocal state) (a • newCode)
        priorCode = 0 := by
    rw [writeDisplacement]
    exact sub_eq_zero.mpr hsame
  exact hmove
    ((writeDisplacement_eq (currentMemoryReciprocal state) (a • newCode)
      priorCode).symm.trans hzero)

/-- The existing `segregated_escape` witness directly refutes an all-write detector: a nonzero
encoding need not displace an orthogonal prior code.  This specializes the accepted witness and does
not manufacture a second one. -/
theorem not_every_nonzero_encoding_displaces_prior :
    ¬ ∀ (priorCode newCode write : EuclideanSpace ℝ (Fin 2)),
      inner ℝ write newCode ≠ 0 → inner ℝ write priorCode ≠ 0 := by
  intro hall
  rcases segregated_escape with ⟨priorCode, newCode, write, _, hprior, hencoding⟩
  exact (hall priorCode newCode write hencoding) hprior

section SwapMustFail
variable {n : ℕ} (phase : CurrentMemoryPhase n)
  (memory : ReciprocalMemory n) (current : DirectedCurrent n)

-- Hostile typing control: exchanging the two wrappers must not elaborate.
#check_failure separatedCurrentMemoryState phase current memory
end SwapMustFail

/-! ### Registry nodes -/

def node_reciprocalMemoryMatrix_symmetric : NodeMeta :=
  { decl := ``reciprocalMemoryMatrix_symmetric, rung := 0, kind := .proven, root := .unrooted,
    title := "TYPED RECIPROCAL MEMORY: every value of the symmetric subspace wrapper has an exactly symmetric matrix view; typing invariant only, not learned memory",
    paper := "LMFORMAL-0017" }

def node_directedCurrentMatrix_antisymmetric : NodeMeta :=
  { decl := ``directedCurrentMatrix_antisymmetric, rung := 0, kind := .proven, root := .unrooted,
    title := "TYPED DIRECTED CURRENT: every value of the antisymmetric subspace wrapper has an exactly antisymmetric matrix view; typing invariant only",
    paper := "LMFORMAL-0017" }

def node_antisymPart_directedCurrentMatrix : NodeMeta :=
  { decl := ``antisymPart_directedCurrentMatrix, rung := 0, kind := .proven, root := .unrooted,
    title := "STORED-CURRENT PROJECTION: the matrix view of a typed directed current already equals its antisymmetric projection exactly",
    paper := "LMFORMAL-0017" }

def node_phaseOnlyCurrentTrajectory_ofMatrices_hasDerivAt : NodeMeta :=
  { decl := ``phaseOnlyCurrentTrajectory_ofMatrices_hasDerivAt, rung := 0, kind := .proven, root := .unrooted,
    title := "CURRENT–MEMORY PRODUCT POSITIVE CONTROL: a supplied phase path following antisymPart Kcurrent lifts with zero typed coupling velocities; explicit constructed path only",
    paper := "LMFORMAL-0017" }

def node_phaseOnlyCurrentTrajectory_suppliedMemoryReadout : NodeMeta :=
  { decl := ``phaseOnlyCurrentTrajectory_suppliedMemoryReadout, rung := 0, kind := .proven, root := .unrooted,
    title := "SUPPLIED-MEMORY READOUT CONTROL: every pure readout agrees along the exact constructed lift because its complete typed memory coordinate is reused definitionally; no arbitrary-solution or empirical retention claim",
    paper := "LMFORMAL-0017" }

def node_overlappingRankOneMemoryWrite_changes_readout : NodeMeta :=
  { decl := ``overlappingRankOneMemoryWrite_changes_readout, rung := 0, kind := .proven, root := .unrooted,
    title := "OVERLAP-ONLY WRITE DETECTOR: a typed reciprocal rank-one write changes one selected prior-code readout under explicit nonzero overlap and reciprocal-code encoding; no all-write or orthogonal-write claim",
    paper := "LMFORMAL-0017" }

end Foundation.Rung0
