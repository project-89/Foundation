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

/-- **Saturation / tightness of the floor (general d).** The bound `z ≥ d+1` is ACHIEVED: there
exist `d+1` bond vectors whose differences span `ℝ^d`. Witness = the corner simplex
`(0, e₀, …, e_{d−1})`, whose differences from the base are exactly the standard basis. So `z = d+1`
is the EXACT minimum coordination, not merely a lower bound. (Selection of z = d+1 by the *dynamics*
remains FRONTIER — see the file header.) -/
def bravaisWitness (d : ℕ) : Fin (d + 1) → (Fin d → ℝ) :=
  Fin.cons (0 : Fin d → ℝ) (fun j : Fin d => Pi.single j 1)

theorem bravais_bound_tight (d : ℕ) :
    ∃ δ : Fin (d + 1) → (Fin d → ℝ), vectorSpan ℝ (Set.range δ) = ⊤ := by
  refine ⟨bravaisWitness d, ?_⟩
  rw [vectorSpan_range_eq_span_range_vsub_right ℝ (bravaisWitness d) 0]
  apply top_unique
  rw [← (Pi.basisFun ℝ (Fin d)).span_eq]
  apply Submodule.span_mono
  rintro _ ⟨i, rfl⟩
  refine ⟨i.succ, ?_⟩
  simp only [bravaisWitness, Fin.cons_succ, Fin.cons_zero, vsub_eq_sub, sub_zero,
    Pi.basisFun_apply]

/-- The four diamond tetrahedral bond vectors, over ℝ (= `Diamond.lean`'s `δ` cast to ℝ):
`(1,1,1),(1,−1,−1),(−1,1,−1),(−1,−1,1)` — the z=4 simplex. -/
def δR : Fin 4 → (Fin 3 → ℝ) := ![![1,1,1], ![1,-1,-1], ![-1,1,-1], ![-1,-1,1]]

set_option linter.unnecessarySeqFocus false in
/-- **The diamond SATURATES the floor: the tetrahedron spans ℝ³** ⇒ z = 4 is *achieved*, not merely
allowed. Proven by the explicit combinations `e₀=−¼(d₂+d₃−d₁)`, `e₁=−¼(d₁+d₃−d₂)`, `e₂=−¼(d₁+d₂−d₃)`
of the three NN-differences `dᵢ = δᵢ − δ₀` (Gram/normal det = −16 ≠ 0). Together with
`diamond_z_ge_four` this is the FULL statement: a bipartite 2-site lattice spanning ℝ³ has `z ≥ 4`,
and `z = 4` is realized by the diamond simplex. -/
theorem diamond_tetrahedron_spans :
    vectorSpan ℝ (Set.range δR) = ⊤ := by
  rw [vectorSpan_range_eq_span_range_vsub_right ℝ δR 0]
  rw [eq_top_iff]
  rw [← (Pi.basisFun ℝ (Fin 3)).span_eq, Submodule.span_le]
  rintro _ ⟨i, rfl⟩
  set S := Submodule.span ℝ (Set.range fun i : Fin 4 => δR i -ᵥ δR 0) with hS
  have d1 : (fun i : Fin 4 => δR i -ᵥ δR 0) 1 ∈ S := Submodule.subset_span ⟨1, rfl⟩
  have d2 : (fun i : Fin 4 => δR i -ᵥ δR 0) 2 ∈ S := Submodule.subset_span ⟨2, rfl⟩
  have d3 : (fun i : Fin 4 => δR i -ᵥ δR 0) 3 ∈ S := Submodule.subset_span ⟨3, rfl⟩
  simp only [Pi.basisFun_apply]
  fin_cases i <;> simp only [Fin.isValue, Fin.mk_zero, Fin.mk_one]
  · have : Pi.single (0 : Fin 3) (1:ℝ)
        = (-1/4 : ℝ) • ((fun i : Fin 4 => δR i -ᵥ δR 0) 2
            + (fun i : Fin 4 => δR i -ᵥ δR 0) 3
            - (fun i : Fin 4 => δR i -ᵥ δR 0) 1) := by
      funext k; fin_cases k <;>
        simp [δR, vsub_eq_sub, Pi.single, Function.update] <;> ring
    rw [this]
    exact S.smul_mem _ (S.sub_mem (S.add_mem d2 d3) d1)
  · have : Pi.single (1 : Fin 3) (1:ℝ)
        = (-1/4 : ℝ) • ((fun i : Fin 4 => δR i -ᵥ δR 0) 1
            + (fun i : Fin 4 => δR i -ᵥ δR 0) 3
            - (fun i : Fin 4 => δR i -ᵥ δR 0) 2) := by
      funext k; fin_cases k <;>
        simp [δR, vsub_eq_sub, Pi.single, Function.update] <;> ring
    rw [this]
    exact S.smul_mem _ (S.sub_mem (S.add_mem d1 d3) d2)
  · show Pi.single (2 : Fin 3) (1:ℝ) ∈ ↑S
    have : Pi.single (2 : Fin 3) (1:ℝ)
        = (-1/4 : ℝ) • ((fun i : Fin 4 => δR i -ᵥ δR 0) 1
            + (fun i : Fin 4 => δR i -ᵥ δR 0) 2
            - (fun i : Fin 4 => δR i -ᵥ δR 0) 3) := by
      funext k; fin_cases k <;>
        simp [δR, vsub_eq_sub, Pi.single, Function.update] <;> ring
    rw [this]
    exact S.smul_mem _ (S.sub_mem (S.add_mem d1 d2) d3)

/-- Node records — the unforgeable DAG entries (`decl` is a name literal). All `proven`; honest
scope = the rank *floor* z ≥ d+1 AND its *tightness/saturation* (z=d+1 achieved, the diamond at
d=3), NOT the (open) dynamical selection of z = exactly d+1. -/
def node_bravais_bound : NodeMeta :=
  { decl := ``bravais_rank_bound, rung := 2, kind := .proven, root := .mathematics,
    title := "Bravais rank bound: bipartite NN bonds spanning ℝ^d ⇒ z ≥ d+1 (LT-85 Thm 2.1; floor under z=4)",
    paper := "papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §2 Thm 2.1 (LT-85)" }

def node_diamond_z_ge_four : NodeMeta :=
  { decl := ``diamond_z_ge_four, rung := 2, kind := .proven, root := .mathematics,
    title := "Diamond floor: bipartite 2-site lattice spanning ℝ³ ⇒ z ≥ 4 (LT-82 Thm 3.1; proven floor under the diamond)",
    paper := "papers/current/lattice_theory/3d_geometry_selection_theorem.md §3 Thm 3.1 (LT-82)" }

def node_bravais_tight : NodeMeta :=
  { decl := ``bravais_bound_tight, rung := 2, kind := .proven, root := .mathematics,
    title := "Bravais floor is TIGHT: ∃ d+1 vectors spanning ℝ^d (corner simplex) ⇒ z=d+1 is the EXACT minimum",
    paper := "papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §2.1 (LT-85, simplex saturation)" }

def node_diamond_spans : NodeMeta :=
  { decl := ``diamond_tetrahedron_spans, rung := 2, kind := .proven, root := .mathematics,
    title := "Diamond tetrahedron spans ℝ³ ⇒ z=4 ACHIEVED (saturates the z≥4 floor); with diamond_z_ge_four: z=4 exactly realized",
    paper := "papers/current/lattice_theory/3d_geometry_selection_theorem.md §2 (LT-82); d_dim §2.1 (LT-85)" }

end Foundation.Rung2
