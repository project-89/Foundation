/-
Rung 2 (matter / 3D) — diamond tetrahedral bond geometry.
The SEED node: smallest fully-provable fact, exercises the whole pipeline.

These are the simplex facts behind z=4 (the maximally-symmetric Dirac-protected
R³-spanning coordination): four bond vectors, pairwise inner product -1 (angle
arccos(-1/3) = 109.47°), each |δ|²=3, zero centroid.

STATUS: builds green on the pinned toolchain (Lean v4.31.0-rc1 + mathlib d568c8c).
`#print axioms` (run 2026-05-30) = [propext, Classical.choice, Quot.sound], no sorryAx.
CI is not yet enforcing this (gen_views + CI gates = P0 in STATE.md); until then the
green status is recorded, not automatically re-checked.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung2
open Foundation.Meta

/-- The four diamond nearest-neighbor bond vectors (unnormalized; |δ|²=3). -/
def δ : Fin 4 → Fin 3 → ℤ
  | 0 => ![ 1,  1,  1]
  | 1 => ![ 1, -1, -1]
  | 2 => ![-1,  1, -1]
  | 3 => ![-1, -1,  1]

/-- Off-diagonal bond inner products are all -1 ⇒ normalized angle arccos(-1/3). -/
theorem diamond_dot_offdiag (i j : Fin 4) (h : i ≠ j) :
    ∑ k, δ i k * δ j k = -1 := by
  fin_cases i <;> fin_cases j <;> simp_all [δ, Fin.sum_univ_three]

/-- Each bond vector has squared length 3. -/
theorem diamond_normSq (i : Fin 4) : ∑ k, δ i k * δ i k = 3 := by
  fin_cases i <;> simp [δ, Fin.sum_univ_three]

/-- The four bonds sum to zero (zero-centroid / inversion balance). -/
theorem diamond_sum_zero (k : Fin 3) : ∑ i, δ i k = 0 := by
  fin_cases k <;> simp [δ, Fin.sum_univ_four]

/-- Node record (the unforgeable DAG entry; `decl` is a name literal). -/
def node_diamond_simplex : NodeMeta :=
  { decl := ``diamond_dot_offdiag, rung := 2, kind := .proven, root := .mathematics,
    title := "Diamond tetrahedral simplex: pairwise bond dot = -1",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md" }

end Foundation.Rung2
