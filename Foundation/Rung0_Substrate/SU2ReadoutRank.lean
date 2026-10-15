/-
Rung 0 (substrate) — DIMENSION SURROGATE FOR A SINGLE-OBSERVATION SU(2) READOUT.

THE STATEMENT. A single real-linear second-order observation of su(2) has three
real coordinates. At sequence length four there are six independent unordered
pair-order coefficients. No real-linear map from a six-dimensional coefficient
space to one three-dimensional observation can be injective.

LOAD-BEARING STEP. The dimension mismatch 6 > 3. The result is deliberately
about ONE LINEAR observation. It does not rule out nonlinear, cue-conditioned,
multi-time, multi-plaquette, or full group-word readers. It is therefore a
reader-class dimension surrogate, not yet a theorem about the concrete SU(2)
coefficient encoder or an information-theoretic impossibility for SU(2).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

/-- Six pair-order coefficients cannot be recovered injectively from one
three-coordinate real-linear observation. The dimensions model the `L = 4`
second-order pair count `choose 4 2 = 6` and `dim su(2) = 3`; this theorem does
not identify either function space with the concrete coefficient encoder or
Lie algebra. -/
theorem no_single_secondOrder_reader_6_to_3
    (A : (Fin 6 → ℝ) →ₗ[ℝ] (Fin 3 → ℝ)) :
    ¬ Function.Injective A := by
  intro hA
  have hdim := LinearMap.finrank_le_finrank_of_injective hA
  norm_num at hdim

def node_no_single_secondOrder_reader_6_to_3 : NodeMeta :=
  { decl := ``no_single_secondOrder_reader_6_to_3, rung := 0, kind := .proven, root := .mathematics,
    title := "6-TO-3 LINEAR READOUT DIMENSION SURROGATE: no real-linear map from Fin 6 coefficients to one Fin 3 observation is injective; connection to the concrete SU(2) encoder/Lie algebra and all nonlinear, conditioned, multi-time or multi-observation readers remain open",
    paper := "LIVING_SYSTEM_ROOTING_FRONTIER_2026-08-10.md F-B" }

end Foundation.Rung0
