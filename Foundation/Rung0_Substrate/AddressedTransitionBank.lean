import Foundation.Rung0_Substrate.AddressedBank

/-!
# Finite cue-addressed transition bank

This is the smallest exact formal bridge from cue addressing to a directed successor table.  A
finite map `next : ι → ι` is encoded by storing the scalar label of `next i` at cue `i`.  It assumes
the cues, map, and labels are already supplied; it proves no learning or dynamical transition.
-/

namespace Foundation.Rung0

open Foundation.Meta

/-- Encode the label of each address's declared successor along that address's cue. -/
noncomputable def addressedSuccessorBank {ι V : Type*} [Fintype ι]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (cue : ι → V) (next : ι → ι) (label : ι → ℝ) : V :=
  addressedBank cue (fun i => label (next i))

/-- Exact cue selection returns the label of the declared directed successor. -/
theorem cue_conditioned_successor_readout {ι V : Type*} [Fintype ι]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (cue : ι → V) (next : ι → ι) (label : ι → ℝ)
    (hcue : Orthonormal ℝ cue) (address : ι) :
    priorReadout (addressedSuccessorBank cue next label) (cue address) =
      label (next address) := by
  exact cue_conditioned_linear_addressing cue (fun i => label (next i)) hcue address

def node_cue_conditioned_successor_readout : NodeMeta :=
  { decl := ``cue_conditioned_successor_readout, rung := 0, kind := .proven, root := .scaffold,
    title := "CUE-ADDRESSED SUCCESSOR TABLE: exact orthonormal cue readout returns the scalar label of the declared directed successor; SCOPE: supplied finite map and exact cues only — no learning, dynamics, planning, or agency",
    paper := "LMHYP-0004 formal boundary; successor-bank consequence of AddressedBank.lean" }

end Foundation.Rung0
