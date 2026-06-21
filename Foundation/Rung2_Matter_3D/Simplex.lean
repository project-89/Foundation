/-
Rung 2 (matter / 3D) — SIMPLEX EQUIANGULARITY: the z=d+1 coordination is the maximally-symmetric
equiangular, zero-sum bond set, and that pins its pairwise inner product.

The d-simplex (the `z=d+1` coordination — our diamond at d=3) is characterized by: `d+1` equal-norm
vectors that are pairwise EQUIANGULAR (common inner product) and sum to zero. The single algebraic
consequence, coordinate-free, is `s + d·c = 0` (common squared-norm `s`, common pairwise inner
product `c`): so `c = −s/d`. For the (unnormalized) diamond at d=3, `s=3, c=−1` and `3 + 3·(−1)=0`;
normalized this is the tetrahedral angle `arccos(c/s) = arccos(−1/3) = 109.47°`. This generalizes the
d=3 facts already in `Diamond.lean` (`δᵢ·δⱼ=−1`, `|δ|²=3`, `Σδ=0`) to all d (LT-85 §2.1/§3).

Lives in sub-namespace `Foundation.Rung2.Simplex` to avoid name clashes with `Diamond.lean`
(`diamond_sum_zero`/`_normSq`/`_dot_offdiag` exist there over ℤ; here they are the ℝ / inner-product
liftings used to instantiate the general theorem).
-/
import Mathlib
import Foundation.Meta

open scoped RealInnerProductSpace
open Finset

namespace Foundation.Rung2.Simplex
open Foundation.Meta

/-- **General-d simplex equiangularity.** A zero-sum family of `n+1` equiangular vectors (common
squared norm `s`, common pairwise inner product `c`) satisfies `s + n·c = 0`. Proof: expand
`0 = ⟪∑δ, ∑δ⟫ = (n+1)·(s + n·c)` (each row is one diagonal `s` plus `n` off-diagonal `c`); `n+1≠0`. -/
theorem equiangular_zero_sum_inner {ι : Type*} [Fintype ι] {n : ℕ}
    (hn : Fintype.card ι = n + 1)
    {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (δ : ι → V) (s c : ℝ) (hsum : ∑ i, δ i = 0)
    (hnorm : ∀ i, (inner ℝ (δ i) (δ i)) = s)
    (hangle : ∀ i j, i ≠ j → (inner ℝ (δ i) (δ j)) = c) :
    s + n * c = 0 := by
  classical
  have h0 : (inner ℝ (∑ i, δ i) (∑ j, δ j) : ℝ) = 0 := by
    rw [hsum, inner_zero_left]
  rw [sum_inner] at h0
  simp_rw [inner_sum] at h0
  have hrow : ∀ i : ι, (∑ j, (inner ℝ (δ i) (δ j) : ℝ)) = s + n * c := by
    intro i
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i)]
    rw [hnorm i]
    rw [Finset.sum_congr rfl (fun j hj => hangle i j (by
      simp only [Finset.mem_erase, Finset.mem_univ, and_true] at hj
      exact (Ne.symm hj)))]
    rw [Finset.sum_const, Finset.card_erase_of_mem (Finset.mem_univ i),
      Finset.card_univ, hn]
    simp only [Nat.add_sub_cancel, nsmul_eq_mul]
  rw [Finset.sum_congr rfl (fun i _ => hrow i), Finset.sum_const,
    Finset.card_univ, hn] at h0
  simp only [nsmul_eq_mul] at h0
  have hne : ((n : ℝ) + 1) ≠ 0 := by positivity
  rcases mul_eq_zero.mp h0 with h | h
  · exact absurd (by push_cast at h ⊢; linarith : ((n : ℝ) + 1) = 0) hne
  · exact h

/-- The four diamond nearest-neighbor bond vectors in `EuclideanSpace ℝ (Fin 3)` (unnormalized,
`|δ|²=3`): `(1,1,1),(1,−1,−1),(−1,1,−1),(−1,−1,1)` — the ℝ-lift of `Diamond.lean`'s `δ`. -/
def diamondδ : Fin 4 → EuclideanSpace ℝ (Fin 3)
  | 0 => !₂[ 1,  1,  1]
  | 1 => !₂[ 1, -1, -1]
  | 2 => !₂[-1,  1, -1]
  | 3 => !₂[-1, -1,  1]

theorem diamond_sum_zero : ∑ i, diamondδ i = 0 := by
  rw [Fin.sum_univ_four]
  ext k
  fin_cases k <;> simp [diamondδ]

theorem diamond_normSq (i : Fin 4) : (inner ℝ (diamondδ i) (diamondδ i) : ℝ) = 3 := by
  fin_cases i <;>
    · rw [PiLp.inner_apply]; simp [diamondδ, Fin.sum_univ_three]; norm_num

theorem diamond_dot_offdiag (i j : Fin 4) (h : i ≠ j) :
    (inner ℝ (diamondδ i) (diamondδ j) : ℝ) = -1 := by
  fin_cases i <;> fin_cases j <;>
    first
      | exact absurd rfl h
      | · rw [PiLp.inner_apply]; simp [diamondδ, Fin.sum_univ_three]

/-- **Diamond corollary (d=3).** The diamond's four tetrahedral bonds are an equiangular zero-sum
set with `s=3, c=−1`; the general theorem at `n=3` gives `s + 3·c = 3 + 3·(−1) = 0` — i.e. the
diamond's `δᵢ·δⱼ=−1` is forced by equiangularity + zero-sum, the d=3 instance of the simplex. -/
theorem diamond_equiangular : (3 : ℝ) + 3 * (-1) = 0 := by
  have hn : Fintype.card (Fin 4) = 3 + 1 := rfl
  exact equiangular_zero_sum_inner hn diamondδ 3 (-1)
    diamond_sum_zero diamond_normSq diamond_dot_offdiag

/-- Node records. -/
def node_simplex_equiangular : NodeMeta :=
  { decl := ``equiangular_zero_sum_inner, rung := 2, kind := .proven,
    title := "Simplex equiangularity: equal-norm, equiangular, zero-sum d+1 vectors ⇒ s + d·c = 0 (the maximally-symmetric z=d+1 simplex; LT-85 §2.1)",
    paper := "papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §2.1/§3 (LT-85)" }

def node_diamond_equiangular : NodeMeta :=
  { decl := ``diamond_equiangular, rung := 2, kind := .proven,
    title := "Diamond (d=3) instantiates simplex equiangularity: the tetrahedron's δᵢ·δⱼ=−1, |δ|²=3 give s+3c=0 (ties Diamond.lean to the general theorem)",
    paper := "papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §2.1 (LT-85); 3d_geometry_selection_theorem.md §2 (LT-82)" }

end Foundation.Rung2.Simplex
