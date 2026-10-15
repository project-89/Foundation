/-
Rung 0 scratch — deterministic protected innovation updates.

Given a finite orthonormal family of protected cues, subtract its finite Hilbert projection from a
proposed new cue.  The resulting innovation is orthogonal to every protected cue.  Writing only
along this innovation preserves all protected linear readouts while its readout against the proposed
cue is exactly its squared norm.

SCOPE (do not round up).  This is deterministic finite-family Hilbert-space algebra.  The cue family
and proposed cue are supplied.  No theorem below learns representations, estimates noisy data,
guarantees nonzero innovation in a saturated space, proves empirical continual learning, or models a
complete Nursery update rule.  A proposed cue already equal to a protected cue is an explicit hostile
control: its innovation is zero.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.AddressedBank

namespace Foundation.Rung0

open Foundation.Meta

section ProtectedInnovation

variable {ι V : Type*} [Fintype ι]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Finite orthonormal-family coordinate projection, expressed through `addressedBank`. -/
noncomputable def protectedProjection (cue : ι → V) (x : V) : V :=
  addressedBank cue (fun i => inner ℝ x (cue i))

/-- The part of a proposed cue outside the protected family's finite coordinate projection. -/
noncomputable def protectedInnovation (cue : ι → V) (newCue : V) : V :=
  newCue - protectedProjection cue newCue

/-- Update a shared state only along the protected innovation. -/
noncomputable def protectedInnovationUpdate
    (cue : ι → V) (state newCue : V) (gain : ℝ) : V :=
  state + gain • protectedInnovation cue newCue

/-- The innovation has zero readout against each protected cue. -/
theorem protectedInnovation_orthogonal
    (cue : ι → V) (newCue : V) (hcue : Orthonormal ℝ cue) (address : ι) :
    inner ℝ (protectedInnovation cue newCue) (cue address) = 0 := by
  have hread := cue_conditioned_linear_addressing
    cue (fun i => inner ℝ newCue (cue i)) hcue address
  simp only [priorReadout] at hread
  rw [protectedInnovation, inner_sub_left, protectedProjection, hread, sub_self]

/-- Consequently the innovation is orthogonal to the entire protected coordinate projection. -/
theorem protectedInnovation_orthogonal_projection
    (cue : ι → V) (newCue : V) (hcue : Orthonormal ℝ cue) :
    inner ℝ (protectedInnovation cue newCue) (protectedProjection cue newCue) = 0 := by
  simp only [protectedProjection, addressedBank, inner_sum, inner_smul_right]
  apply Finset.sum_eq_zero
  intro i _
  rw [protectedInnovation_orthogonal cue newCue hcue i, mul_zero]

/-- Readout of the innovation against the proposed cue is exactly innovation energy. -/
theorem protectedInnovation_newCue_readout_eq_norm_sq
    (cue : ι → V) (newCue : V) (hcue : Orthonormal ℝ cue) :
    priorReadout (protectedInnovation cue newCue) newCue =
      ‖protectedInnovation cue newCue‖ ^ 2 := by
  have hdecomp :
      newCue = protectedProjection cue newCue + protectedInnovation cue newCue := by
    simp [protectedInnovation]
  unfold priorReadout
  calc
    inner ℝ (protectedInnovation cue newCue) newCue =
        inner ℝ (protectedInnovation cue newCue)
          (protectedProjection cue newCue + protectedInnovation cue newCue) :=
      congrArg (fun z => inner ℝ (protectedInnovation cue newCue) z) hdecomp
    _ = ‖protectedInnovation cue newCue‖ ^ 2 := by
      rw [inner_add_right,
        protectedInnovation_orthogonal_projection cue newCue hcue, zero_add,
        real_inner_self_eq_norm_sq]

/-- A write along protected innovation leaves every protected readout exactly unchanged. -/
theorem protectedInnovationUpdate_preserves_readout
    (cue : ι → V) (state newCue : V) (gain : ℝ)
    (hcue : Orthonormal ℝ cue) (address : ι) :
    priorReadout (protectedInnovationUpdate cue state newCue gain) (cue address) =
      priorReadout state (cue address) := by
  simp [protectedInnovationUpdate, priorReadout, inner_add_left, real_inner_smul_left,
    protectedInnovation_orthogonal cue newCue hcue address]

/-- The finite projection belongs to the linear span of the protected cues. -/
theorem protectedProjection_mem_span (cue : ι → V) (x : V) :
    protectedProjection cue x ∈ Submodule.span ℝ (Set.range cue) := by
  rw [protectedProjection, addressedBank]
  apply Submodule.sum_mem
  intro i _
  exact Submodule.smul_mem _ _
    (Submodule.subset_span (Set.mem_range_self i))

/-- A proposed cue outside the protected span necessarily has nonzero innovation. -/
theorem protectedInnovation_ne_zero_of_not_mem_span
    (cue : ι → V) (newCue : V)
    (houtside : newCue ∉ Submodule.span ℝ (Set.range cue)) :
    protectedInnovation cue newCue ≠ 0 := by
  intro hzero
  apply houtside
  have heq : newCue = protectedProjection cue newCue := by
    apply sub_eq_zero.mp
    simpa [protectedInnovation] using hzero
  rw [heq]
  exact protectedProjection_mem_span cue newCue

/-- Hostile control: proposing an already-protected cue yields no innovation. -/
theorem protectedInnovation_protectedCue_eq_zero
    [DecidableEq ι] (cue : ι → V) (hcue : Orthonormal ℝ cue) (address : ι) :
    protectedInnovation cue (cue address) = 0 := by
  rw [protectedInnovation, sub_eq_zero]
  simp [protectedProjection, addressedBank, orthonormal_iff_ite.mp hcue]

/-- A zero-innovation proposal leaves the shared state unchanged for every gain. -/
theorem protectedInnovationUpdate_protectedCue_eq
    [DecidableEq ι] (cue : ι → V) (state : V) (gain : ℝ)
    (hcue : Orthonormal ℝ cue) (address : ι) :
    protectedInnovationUpdate cue state (cue address) gain = state := by
  simp [protectedInnovationUpdate,
    protectedInnovation_protectedCue_eq_zero cue hcue address]

end ProtectedInnovation

/-! ## Theorem-graph registration -/

def node_protectedInnovation_orthogonal_projection : NodeMeta :=
  { decl := ``protectedInnovation_orthogonal_projection, rung := 0, kind := .proven, root := .scaffold,
    title := "Protected innovation is orthogonal to its finite protected-cue projection",
    paper := "LMHYP-0009; LMHYP-0010; ProtectedInnovation formal qualification" }

def node_protectedInnovation_newCue_readout_eq_norm_sq : NodeMeta :=
  { decl := ``protectedInnovation_newCue_readout_eq_norm_sq, rung := 0, kind := .proven, root := .scaffold,
    title := "The proposed-cue readout of protected innovation equals its squared norm",
    paper := "LMHYP-0009; LMHYP-0010; ProtectedInnovation formal qualification" }

def node_protectedInnovationUpdate_preserves_readout : NodeMeta :=
  { decl := ``protectedInnovationUpdate_preserves_readout, rung := 0, kind := .proven, root := .scaffold,
    title := "A protected-innovation write exactly preserves every protected-cue readout",
    paper := "LMHYP-0009; LMHYP-0010; ProtectedInnovation formal qualification" }

def node_protectedInnovation_ne_zero_of_not_mem_span : NodeMeta :=
  { decl := ``protectedInnovation_ne_zero_of_not_mem_span, rung := 0, kind := .proven, root := .scaffold,
    title := "A proposed cue outside the protected span has nonzero protected innovation",
    paper := "LMHYP-0009; LMHYP-0010; ProtectedInnovation formal qualification" }

def node_protectedInnovation_protectedCue_eq_zero : NodeMeta :=
  { decl := ``protectedInnovation_protectedCue_eq_zero, rung := 0, kind := .proven, root := .scaffold,
    title := "An already-protected cue has zero protected innovation",
    paper := "LMHYP-0009; LMHYP-0010; ProtectedInnovation formal qualification" }

def node_protectedInnovationUpdate_protectedCue_eq : NodeMeta :=
  { decl := ``protectedInnovationUpdate_protectedCue_eq, rung := 0, kind := .proven, root := .scaffold,
    title := "An already-protected cue produces a no-op protected-innovation update",
    paper := "LMHYP-0009; LMHYP-0010; ProtectedInnovation formal qualification" }

end Foundation.Rung0
