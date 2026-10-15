import Foundation.Rung0_Substrate.AddressedBank

/-!
# Deterministic query-error bound for a finite addressed bank

This is a norm bound, not a noise-distribution, learning, or graceful-degradation theorem.
-/

namespace Foundation.Rung0

open Foundation.Meta
open InnerProductSpace

/-- Readout error under a perturbed query is at most bank norm times cue error. -/
theorem addressedBank_query_error_le {ι V : Type*} [Fintype ι]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (cue : ι → V) (payload : ι → ℝ) (hcue : Orthonormal ℝ cue)
    (address : ι) (query : V) :
    |priorReadout (addressedBank cue payload) query - payload address| ≤
      ‖addressedBank cue payload‖ * ‖query - cue address‖ := by
  rw [← cue_conditioned_linear_addressing cue payload hcue address]
  rw [show priorReadout (addressedBank cue payload) query -
      priorReadout (addressedBank cue payload) (cue address) =
      ⟪addressedBank cue payload, query - cue address⟫_ℝ by
    simp [priorReadout, inner_sub_right]]
  exact abs_real_inner_le_norm _ _

/-- Exact queries recover the previous zero-error theorem as the zero-radius endpoint. -/
theorem addressedBank_query_error_zero {ι V : Type*} [Fintype ι]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (cue : ι → V) (payload : ι → ℝ) (hcue : Orthonormal ℝ cue) (address : ι) :
    priorReadout (addressedBank cue payload) (cue address) - payload address = 0 := by
  rw [cue_conditioned_linear_addressing cue payload hcue address]
  simp

def node_addressedBank_query_error_le : NodeMeta :=
  { decl := ``addressedBank_query_error_le, rung := 0, kind := .proven, root := .scaffold,
    title := "ADDRESSED-BANK QUERY ROBUSTNESS BOUND: absolute scalar readout error is bounded by bank norm times cue perturbation norm; SCOPE: deterministic Lipschitz bound only — no noise law, learned robustness, or capacity curve",
    paper := "LMHYP-0006 formal boundary; Cauchy–Schwarz consequence of AddressedBank.lean" }

end Foundation.Rung0
