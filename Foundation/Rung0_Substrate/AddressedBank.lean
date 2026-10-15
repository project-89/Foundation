/-
Rung 0 (substrate) — FINITE LINEAR ADDRESSING BY ORTHONORMAL CUES.

`RetentionPlasticity.lean` already gives the honest substrate readout

  priorReadout w c = inner ℝ w c.

This file asks the smallest exact addressing question supported by that primitive.  A finite bank
stores scalar payloads `payload i` by linear superposition along cue vectors `cue i`.  If the cues
are orthonormal, conditioning the existing readout on cue `i` returns exactly `payload i`; the other
addresses vanish from that readout.  In finite dimension, such mutually non-interfering addresses
cannot outnumber the ambient finrank.

SCOPE (do not round up).  This is exact finite-bank linear algebra.  Exact recovery itself needs no
finite-dimensional hypothesis; finite dimension enters precisely at the capacity bound.  The results
assume an already orthonormal cue family and an exact cue at query time.  They do NOT prove that
substrate dynamics learn the cues, settle to the bank, correct noisy/partial cues, retrieve
vector-valued payloads, or retain exact addressing for overlapping/nonorthogonal codes.  The capacity
result counts orthogonal linear addresses; it is not a Shannon bit-capacity or a nonlinear
associative-memory capacity.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.RetentionPlasticity

namespace Foundation.Rung0
open Foundation.Meta

section FiniteAddressing

variable {ι V : Type*} [Fintype ι]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- A finite scalar-payload bank: address `i` contributes `payload i` along its cue direction. -/
noncomputable def addressedBank (cue : ι → V) (payload : ι → ℝ) : V :=
  ∑ i, payload i • cue i

/-- **Cue-conditioned linear addressing.** For an orthonormal finite cue family, applying the
existing substrate readout to the bank and the selected cue recovers exactly that cue's payload.
The conclusion is pointwise in the requested address: no address is privileged in the bank. -/
theorem cue_conditioned_linear_addressing (cue : ι → V) (payload : ι → ℝ)
    (hcue : Orthonormal ℝ cue) (address : ι) :
    priorReadout (addressedBank cue payload) (cue address) = payload address := by
  unfold priorReadout addressedBank
  simpa using hcue.inner_left_fintype payload address

/-- **Orthogonal-address capacity bound.** A finite orthonormal cue family in a finite-dimensional
real inner-product space has at most `finrank ℝ V` addresses.  This is a dimension bound on exact,
mutually non-interfering linear cues, not an information-theoretic or noisy-retrieval capacity. -/
theorem orthonormal_address_capacity_le_finrank [FiniteDimensional ℝ V]
    (cue : ι → V) (hcue : Orthonormal ℝ cue) :
    Fintype.card ι ≤ Module.finrank ℝ V :=
  hcue.linearIndependent.fintype_card_le_finrank

end FiniteAddressing

/-! ### Node records — exact linear addressing, with scope fences. -/

def node_cue_conditioned_linear_addressing : NodeMeta :=
  { decl := ``cue_conditioned_linear_addressing, rung := 0, kind := .proven, root := .scaffold,
    title := "CUE-CONDITIONED LINEAR ADDRESSING: an exact cue readout of a finite orthonormal superposition bank returns precisely that cue's scalar payload; SCOPE: assumes exact orthonormal cues and linear superposition — no learning, settle, noisy/partial-cue correction, or nonorthogonal retrieval claim",
    paper := "formal consequence of priorReadout in RetentionPlasticity.lean; finite orthonormal-coordinate identity (valid beyond finite dimension)" }

def node_orthonormal_address_capacity_le_finrank : NodeMeta :=
  { decl := ``orthonormal_address_capacity_le_finrank, rung := 0, kind := .proven, root := .mathematics,
    title := "ORTHOGONAL ADDRESS CAPACITY: a finite orthonormal cue family has cardinality at most finrank ℝ V; SCOPE: counts exact mutually non-interfering linear addresses only — not Shannon bit-capacity, nonlinear associative-memory capacity, or robustness under overlapping cues",
    paper := "finite-dimensional linear independence of orthonormal families; scope companion to cue_conditioned_linear_addressing" }

end Foundation.Rung0
