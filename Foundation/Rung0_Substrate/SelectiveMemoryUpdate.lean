import Foundation.Rung0_Substrate.AddressedBank

/-!
# Selective update in an exact orthonormal addressed bank

The theorem isolates the algebraic preservation mechanism: changing one payload coordinate changes
that address's readout and leaves every distinct address unchanged.  It assumes exact orthonormal
cues and a supplied update; it proves no learning rule or biological retention claim.
-/

namespace Foundation.Rung0

open Foundation.Meta

/-- Updating one payload changes the selected address to the new value. -/
theorem addressedBank_update_readout_target {ι V : Type*} [Fintype ι]
    [DecidableEq ι] [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (cue : ι → V) (payload : ι → ℝ) (hcue : Orthonormal ℝ cue)
    (target : ι) (newValue : ℝ) :
    priorReadout (addressedBank cue (Function.update payload target newValue)) (cue target) =
      newValue := by
  rw [cue_conditioned_linear_addressing cue _ hcue target]
  simp

/-- Updating one payload preserves every distinct address exactly. -/
theorem addressedBank_update_readout_other {ι V : Type*} [Fintype ι]
    [DecidableEq ι] [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (cue : ι → V) (payload : ι → ℝ) (hcue : Orthonormal ℝ cue)
    (target address : ι) (newValue : ℝ) (h : address ≠ target) :
    priorReadout (addressedBank cue (Function.update payload target newValue)) (cue address) =
      payload address := by
  rw [cue_conditioned_linear_addressing cue _ hcue address]
  simp [Function.update, h]

def node_addressedBank_update_readout_other : NodeMeta :=
  { decl := ``addressedBank_update_readout_other, rung := 0, kind := .proven, root := .scaffold,
    title := "SELECTIVE ADDRESSED-BANK REVISION: changing one scalar payload leaves every distinct orthonormal cue readout exactly unchanged; SCOPE: supplied coordinate update under exact orthogonality — no learned plasticity or Nursery behavior",
    paper := "LMHYP-0010 formal boundary; selective-update consequence of AddressedBank.lean" }

end Foundation.Rung0
