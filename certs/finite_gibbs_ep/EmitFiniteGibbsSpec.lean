/-
Emit the computable carrier tables plus adjacent semantic operation labels for the
finite-Gibbs executable reference.  Python consumes this stdout directly; it does not
carry an independent spin or loss table.  The tables are definitionally shared; the
labels are explicit declarations rather than generated theorem code.
-/
import Foundation.Rung0_Substrate.FiniteGibbsEPReference

open Foundation.Rung0

def main : IO Unit := do
  let state0 : Fin 2 := ⟨0, by decide⟩
  let state1 : Fin 2 := ⟨1, by decide⟩
  IO.println ("schema=" ++ finiteGibbsReferenceSchema)
  IO.println "state_count=2"
  IO.println ("energy_op=" ++ finiteGibbsReferenceEnergyOp)
  IO.println ("weight_op=" ++ finiteGibbsReferenceWeightOp)
  IO.println ("nudge_op=" ++ finiteGibbsReferenceNudgeOp)
  IO.println s!"spin.0={binarySpinCode state0}"
  IO.println s!"spin.1={binarySpinCode state1}"
  IO.println s!"loss.0.0={binaryTargetLossCode state0 state0}"
  IO.println s!"loss.0.1={binaryTargetLossCode state0 state1}"
  IO.println s!"loss.1.0={binaryTargetLossCode state1 state0}"
  IO.println s!"loss.1.1={binaryTargetLossCode state1 state1}"
