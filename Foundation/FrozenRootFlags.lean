/-
ROOT FLAGS FOR NODES IN FROZEN MODULES (rooting program, 2026-10-14).

Some Lean modules are frozen artifacts: a work packet records their SHA-256 and byte count
(`program/packets/*.json`, status `verified` or `present`), so their bytes must not change. Their nodes cannot carry
an in-file `root` flag. This table supplies the flag instead; `gen_views` reads it for any node whose in-file flag is
`unflagged`. The root-flag gate rejects an entry for a node that also has an in-file flag, and an entry naming no node.

Frozen modules covered:
- `EngineRuntimeBridge.lean` (FND-LEAN-MIND-BRIDGES, verified);
- `CycleWinding.lean` and `CycleBarrier.lean` (LM-N2-C9-THEORY);
- `FluidPacket.lean` (PHY-FLUID-MIGRATION).
-/
import Foundation.Meta
import Foundation.Rung0_Substrate.EngineRuntimeBridge
import Foundation.Rung0_Substrate.CycleWinding
import Foundation.Rung0_Substrate.CycleBarrier
import Foundation.Rung0_Substrate.FluidPacket

namespace Foundation.Meta

/-- Root flags for nodes declared in frozen modules, keyed by the node's `decl`. -/
def frozenRootFlags : List (Lean.Name × Root) := [
  -- EngineRuntimeBridge.lean
  (``Foundation.Rung0.EngineEnergySnapshot.refinement_preserves_carriers, .controller),
  (``Foundation.Rung0.EngineEnergySnapshot.refinement_reciprocal, .controller),
  (``Foundation.Rung0.EngineEnergySnapshot.runtimeKuramotoDriftAt_eq_neg_kuramotoGrad, .rooted),
  (``Foundation.Rung0.centeredFiniteEP_decomposition, .controller),
  (``Foundation.Rung0.centeredSettleError_abs_le, .controller),
  (``Foundation.Rung0.epMeasurementState_safe, .controller),
  (``Foundation.Rung0.epUpdateState_trainable_iff, .controller),
  -- CycleWinding.lean
  (``Foundation.Rung0.windingResidual_closure, .mathematics),
  (``Foundation.Rung0.anchoredUniformCycleHessian_posDef, .mathematics),
  (``Foundation.Rung0.c9StrictBranches_card, .mathematics),
  (``Foundation.Rung0.c9ReplicatedStrictBranches_card, .mathematics),
  (``Foundation.Rung0.c9ReplicatedDiagonal_card, .mathematics),
  (``Foundation.Rung0.c9ReplicatedOffDiagonal_card, .mathematics),
  (``Foundation.Rung0.c9CoordinatePartition_exact, .mathematics),
  (``Foundation.Rung0.c9ZeroMediumHessian_not_injective, .mathematics),
  (``Foundation.Rung0.c9BackgroundBasis_mem_hessianKernel, .mathematics),
  (``Foundation.Rung0.c9Principal_cos_pos_iff_mem, .mathematics),
  (``Foundation.Rung0.c9ConstraintBranchHessian_posDef, .mathematics),
  (``Foundation.Rung0.c9StrictIndex_cos_pos, .mathematics),
  (``Foundation.Rung0.isolationBoundary_of_globalQuadraticLower, .mathematics),
  -- CycleBarrier.lean
  (``Foundation.Rung0.positiveLowerEscapeBarrier_of_ballQuadraticLower, .mathematics),
  -- FluidPacket.lean
  (``Foundation.Rung0.fluidWeightedGradientDecomposition, .unrooted),
  (``Foundation.Rung0.fluidWeightedDirectionTerm_le_gradient, .unrooted)
]

end Foundation.Meta
