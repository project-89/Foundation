/-
Rung 2 (matter / 3D) — the BRAVAIS RANK BOUND: a bipartite lattice with a 2-site primitive
cell spanning ℝ^d requires coordination z ≥ d+1.

This is the kernel-certified LOWER BOUND under the diamond's z=4 (LT-85 Thm 2.1 "Bravais Rank
Bound"; the d=3 instance is LT-82 Thm 3.1 "z=3 is locally planar in 3D ⇒ z≥4"). The nearest-
neighbour bond vectors δ_i, having a centroid (the bipartite / 2-site-cell condition makes the
Bravais lattice the span of their differences), supply only z−1 independent directions; spanning
ℝ^d forces z−1 ≥ d, i.e. **z ≥ d+1**. For d=3 this is **z ≥ 4** — the proven floor under the
diamond, saturated by the tetrahedral simplex of `Diamond.lean`.

HONEST SCOPE (do NOT round up): what is PROVEN here is the affine-rank fact — *if* the bond
vectors' differences span ℝ^d *then* z ≥ d+1. This proves z **cannot be less than** d+1; it does
NOT prove z = **exactly** d+1 (that the minimum is *selected* is the open complexity / free-energy
problem `F = E − T·S_complexity`, LT-82 §12 OP2 / LT-85 §11 OP2 — still FRONTIER). The physical
reading (bipartite ⇒ Bravais lattice = span of NN differences) is the modeling bridge, documented
not formalized; the `vectorSpan = ⊤` hypothesis is exactly "the NN-bond differences span ℝ^d".

Source: papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §2 Thm 2.1 (LT-85);
3d_geometry_selection_theorem.md §3 Thm 3.1 (LT-82, the d=3 instance).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung2
open Foundation.Meta Module

/-- **Bravais rank bound (LT-85 Thm 2.1).** For `z ≥ 1` nearest-neighbour bond vectors
`δ : Fin z → (Fin d → ℝ)`, if the bond differences span `ℝ^d` (`vectorSpan ℝ (range δ) = ⊤`),
then `z ≥ d+1`. The `+1` is the centroid degree of freedom: `z` points give only `z−1`
independent differences (`finrank (vectorSpan) ≤ z − 1`), so spanning ℝ^d forces `d ≤ z − 1`. -/
theorem bravais_rank_bound {d z : ℕ} (hz : 0 < z) (δ : Fin z → (Fin d → ℝ))
    (htop : vectorSpan ℝ (Set.range δ) = ⊤) : d + 1 ≤ z := by
  have : Nonempty (Fin z) := ⟨⟨0, hz⟩⟩
  have key := finrank_vectorSpan_range_add_one_le ℝ δ
  rwa [htop, finrank_top, Module.finrank_fin_fun, Fintype.card_fin] at key

/-- **d = 3 instance (LT-82 Thm 3.1): the diamond floor `z ≥ 4`.** A bipartite, 2-site-cell
lattice whose nearest-neighbour bonds span ℝ³ has coordination at least 4 — z=3 is locally
planar in 3D. This is the proven floor under the diamond; the tetrahedral simplex (`Diamond.lean`)
saturates it (z = 4). -/
theorem diamond_z_ge_four {z : ℕ} (hz : 0 < z) (δ : Fin z → (Fin 3 → ℝ))
    (htop : vectorSpan ℝ (Set.range δ) = ⊤) : 4 ≤ z := by
  have h := bravais_rank_bound hz δ htop
  omega

/-- Node records — the unforgeable DAG entries (`decl` is a name literal). Both `proven`; their
honest scope is the rank *floor* z ≥ d+1, NOT the (open) selection of z = exactly d+1. -/
def node_bravais_bound : NodeMeta :=
  { decl := ``bravais_rank_bound, rung := 2, kind := .proven,
    title := "Bravais rank bound: bipartite NN bonds spanning ℝ^d ⇒ z ≥ d+1 (LT-85 Thm 2.1; floor under z=4)",
    paper := "papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §2 Thm 2.1 (LT-85)" }

def node_diamond_z_ge_four : NodeMeta :=
  { decl := ``diamond_z_ge_four, rung := 2, kind := .proven,
    title := "Diamond floor: bipartite 2-site lattice spanning ℝ³ ⇒ z ≥ 4 (LT-82 Thm 3.1; proven floor under the diamond)",
    paper := "papers/current/lattice_theory/3d_geometry_selection_theorem.md §3 Thm 3.1 (LT-82)" }

end Foundation.Rung2
