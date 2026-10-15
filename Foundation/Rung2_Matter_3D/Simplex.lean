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

/-- **Simplex UPPER bound (`equiangular ⇒ z ≤ d+1`).** Any family of `n` vectors in `ℝ^d` with a
common squared norm `s` and a common pairwise inner product `c < s` (equiangular with a common,
same-signed cosine) has `n ≤ d+1`. This is the missing companion to `bravais_rank_bound` (the floor
`z ≥ d+1` from spanning) and `equiangular_zero_sum_inner` (the pinned value `c = −s/d`): it is the
CEILING that makes "5 equiangular bonds do not exist in ℝ³" a theorem (`d=3 ⇒ n ≤ 4`).

Proof: the `n−1` difference vectors `δ i − δ i₀` are linearly independent. From a vanishing
combination `∑ a_i δ i = 0`, pairing with `δ j` gives `a_j (s − c) + c·(∑ a_i) = 0` for every `j`; with
`s ≠ c` all `a_j` are equal, so any dependence is constant-coefficient, and a dependence among the
differences (whose coefficients sum to zero) forces all coefficients zero. Independence of `n−1`
vectors in `ℝ^d` gives `n − 1 ≤ d`. -/
theorem equiangular_card_le_dim {n d : ℕ} (hn : 0 < n)
    (δ : Fin n → EuclideanSpace ℝ (Fin d)) (s c : ℝ) (hlt : c < s)
    (hnorm : ∀ i, (inner ℝ (δ i) (δ i) : ℝ) = s)
    (hangle : ∀ i j, i ≠ j → (inner ℝ (δ i) (δ j) : ℝ) = c) :
    n ≤ d + 1 := by
  classical
  have hsc : s - c ≠ 0 := sub_ne_zero.mpr (ne_of_gt hlt)
  -- STEP 1. Affine independence of δ via the "constant-coefficient" fact:
  -- ∑ aᵢ = 0 and ∑ aᵢ•δᵢ = 0 ⟹ all aᵢ equal ⟹ (sum zero) all aᵢ = 0.
  have haff : AffineIndependent ℝ δ := by
    rw [affineIndependent_iff]
    intro S w hw0 hwsum m hmS
    -- pairing ⟪∑_{i∈S} wᵢδᵢ, δ m⟫ = w m (s−c) + c (∑_{i∈S} wᵢ) = 0, and ∑ wᵢ = 0 ⟹ w m (s−c)=0.
    have h0 : (inner ℝ (∑ i ∈ S, w i • δ i) (δ m) : ℝ) = 0 := by
      rw [hwsum, inner_zero_left]
    rw [sum_inner] at h0
    have hterm : ∀ i ∈ S, (inner ℝ (w i • δ i) (δ m) : ℝ)
        = w i * (if i = m then s else c) := by
      intro i _
      rw [real_inner_smul_left]
      by_cases hE : i = m
      · rw [if_pos hE, hE, hnorm]
      · rw [if_neg hE, hangle i m hE]
    rw [Finset.sum_congr rfl hterm] at h0
    rw [← Finset.add_sum_erase _ _ hmS] at h0
    simp only [↓reduceIte] at h0
    have hrest : (∑ i ∈ S.erase m, w i * (if i = m then s else c))
        = c * (∑ i ∈ S.erase m, w i) := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl (fun i hi => by
        rw [if_neg (Finset.ne_of_mem_erase hi)]; ring)
    rw [hrest] at h0
    have hesum : (∑ i ∈ S.erase m, w i) = - w m := by
      have : w m + (∑ i ∈ S.erase m, w i) = 0 := by
        rw [Finset.add_sum_erase _ _ hmS]; exact hw0
      linarith
    rw [hesum] at h0
    -- h0 : w m * s + c * (-(w m)) = 0  ⟹ w m * (s - c) = 0
    have hwm : w m * (s - c) = 0 := by linear_combination h0
    rcases mul_eq_zero.mp hwm with h | h
    · exact h
    · exact absurd h hsc
  -- STEP 2. Affine independence ⟹ finrank (vectorSpan) = n - 1; ambient ≤ d ⟹ n ≤ d+1.
  obtain ⟨m, hm⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hcard : Fintype.card (Fin n) = m + 1 := by rw [Fintype.card_fin, hm]
  have hfr : Module.finrank ℝ (vectorSpan ℝ (Set.range δ)) = m :=
    haff.finrank_vectorSpan hcard
  have hle : Module.finrank ℝ (vectorSpan ℝ (Set.range δ))
      ≤ Module.finrank ℝ (EuclideanSpace ℝ (Fin d)) :=
    Submodule.finrank_le _
  rw [hfr, finrank_euclideanSpace_fin] at hle
  omega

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

/-- **Diamond corollary of the UPPER bound (d=3): at most 4 equiangular bonds in ℝ³.** Any family
of `n` common-norm, common-inner-product (`c < s`) vectors in `ℝ³` has `n ≤ 4` — so a z=5 equiangular
coordination does NOT exist in three dimensions. This is the geometric selector that, intersected with
the physics corridor `z ∈ [4, 5]`, leaves `z = 4` (the tetrahedral simplex) as the only equiangular
option. Companion to `diamond_z_ge_four` (the floor `z ≥ 4`): together, equiangular ∧ spanning ⇒ z=4. -/
theorem equiangular_le_four_dim3 {n : ℕ} (hn : 0 < n)
    (δ : Fin n → EuclideanSpace ℝ (Fin 3)) (s c : ℝ) (hlt : c < s)
    (hnorm : ∀ i, (inner ℝ (δ i) (δ i) : ℝ) = s)
    (hangle : ∀ i j, i ≠ j → (inner ℝ (δ i) (δ j) : ℝ) = c) :
    n ≤ 4 :=
  equiangular_card_le_dim hn δ s c hlt hnorm hangle

/-- Node records. -/
def node_simplex_upper_bound : NodeMeta :=
  { decl := ``equiangular_card_le_dim, rung := 2, kind := .proven, root := .mathematics,
    title := "Simplex UPPER bound: n common-inner-product (c<s) vectors in ℝ^d ⇒ n ≤ d+1 (affine-independence of differences; the ceiling companion to the z≥d+1 floor — no 5 equiangular bonds in ℝ³)",
    paper := "docs/Z4_SELECTION_DERIVATION_2026-07-07.md §4 (this session); classical regular-simplex / Gram-rank bound" }

def node_simplex_upper_bound_d3 : NodeMeta :=
  { decl := ``equiangular_le_four_dim3, rung := 2, kind := .proven, root := .mathematics,
    title := "d=3 upper bound: at most 4 equiangular bonds in ℝ³ ⇒ z=5 equiangular coordination impossible; with diamond_z_ge_four (z≥4): equiangular ∧ spanning ⇒ z=4",
    paper := "docs/Z4_SELECTION_DERIVATION_2026-07-07.md §3.1,§4 (this session)" }

def node_simplex_equiangular : NodeMeta :=
  { decl := ``equiangular_zero_sum_inner, rung := 2, kind := .proven, root := .mathematics,
    title := "Simplex equiangularity: equal-norm, equiangular, zero-sum d+1 vectors ⇒ s + d·c = 0 (the maximally-symmetric z=d+1 simplex; LT-85 §2.1)",
    paper := "papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §2.1/§3 (LT-85)" }

def node_diamond_equiangular : NodeMeta :=
  { decl := ``diamond_equiangular, rung := 2, kind := .proven, root := .mathematics,
    title := "Diamond (d=3) instantiates simplex equiangularity: the tetrahedron's δᵢ·δⱼ=−1, |δ|²=3 give s+3c=0 (ties Diamond.lean to the general theorem)",
    paper := "papers/current/lattice_theory/d_dim_geometry_selection_theorem.md §2.1 (LT-85); 3d_geometry_selection_theorem.md §2 (LT-82)" }

end Foundation.Rung2.Simplex
