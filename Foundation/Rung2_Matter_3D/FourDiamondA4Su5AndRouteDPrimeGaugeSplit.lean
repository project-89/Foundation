/-
Rung 2 (matter / 3D) — 4D `4-DIAMOND` (`A₄ = SU(5)`, `z = 5`) EXACT DIM-4 LORENTZ PROTECTION
(`S₅` INVARIANT SPACE `finrank = 1`, `κ_LIV ≡ 0` VS. `O_h × ℤ₂` / `S₄` `finrank = 2`),
EXACT GIRTH-6 `60 / 30 / 12` CHAIR-HEXAGON COMBINATORICS & `κ¹..κ⁵` HOPPING-EXPANSION GAUGE
INDEPENDENCE, EXACT `A₄ = SU(5)` ROOT DECOMPOSITION (`6 + 2 + 12 = 20`), HYPERCHARGE CENTRALIZER
`= su(3)_c ⊕ su(2)_L ⊕ u(1)_Y` (`finrank = 12`, CURING `SU(4)`'S RANK-3 OBSTRUCTION) & GUT
WEINBERG ANGLE `sin²θ_W = 3 / 8`, AND EXACT 4D SM / 5D KK GAUGE BETA-FUNCTION, CASIMIR
ANTI-SCREENING & UNIVERSAL-FERMION SPLITTING-INVARIANCE THEOREMS (Module 44).

Directly builds on:
- `Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions` (Module 43: directly reuses
  `sumT3_1gen`, `sumT2_1gen`, `sumY2_1gen`, and `sm_one_gen_dynkin_universality` in Part 4, and
  cures Module 43's rank-3 `SU(4)` centralizer `su(2)_L` obstruction in Part 3 while extending
  Module 43's 3D diamond `κ¹..κ⁵` gauge-independence and `24 → 12` chair-hexagon theorem to the
  4D `4-diamond` `A₄` crystal with `60 → 30` chair hexagons and `12` per bond in Part 2).

HONEST EPISTEMIC SCOPE (100% explicit — no overclaiming):
- Every theorem below is an exact algebraic, linear-algebraic, combinatorial, or Lie-algebraic
  theorem about the stated mathematical structures (`root := .mathematics`).
- Part 1 proves exact 4-simplex geometry in the 4D zero-sum hyperplane `H₄ ⊂ ℝ⁵` (with explicit
  linear isomorphism `H₄ ≃ₗ[ℝ] (Fin 4 → ℝ)` built from an orthogonal basis, `Module.finrank ℝ H₄ = 4`, dot-product ratio
  `-1/4`, and isotropic rank-2 frame `∑_a v_a ⊗ v_a = 25 • id` on `H₄`), proves that EVERY
  `S₅`-invariant `5 × 5` matrix (equivalently commuting with all transpositions) restricts to an
  exact scalar `c • id` on `H₄` AND that the intrinsic `S₅`-equivariant endomorphism space on
  `H₄` has `Module.finrank ℝ = 1` (`= span{id}`, zero dim-4 velocity anisotropy), and contrasts
  this against BOTH `O_h × ℤ₂` on `ℝ⁴` (`Module.finrank ℝ = 2`, allowing `diag(c_s, c_s, c_s, c_t)`
  with explicit anisotropic witness `diag(1, 1, 1, 2)`) and the `S₄` subgroup fixing coordinate `4`
  on `H₄` (explicit non-scalar witness). It does NOT prove dynamical Wick rotation from Euclidean
  `SO(4)` to Lorentzian `SO(3,1)` or evaluate 1-loop lattice Feynman diagrams.
- Part 2 proves on the 4D `4-diamond` bipartite crystal (`bond4Z a j = if j = a then 4 else -1`
  in the zero-sum lattice `∑_j x_j = 0`) that: (a) NO odd-length closed walks exist (general
  `2m + 1` via mod-5 congruence, specialized to lengths 1, 3, 5), (b) NO non-backtracking closed
  2-walks or 4-walks exist (girth = 6), (c) EVERY non-backtracking closed 6-walk is a chair
  hexagon `(a, b, c, a, b, c)` with pairwise distinct `(a, b, c) ∈ (Fin 5)³`, (d) exact
  combinatorics: `60` oriented chair hexagons, `30` canonical unoriented chair hexagons with
  pairwise distinct 6-vertex sets in `ℤ⁵`, and `12` unoriented chair hexagons per bond, and
  (e) for arbitrary `U(1)` bond Peierls phases `phase : (Fin 5 → ℤ) → Fin 5 → ℝ`, ALL closed
  2-walks, ALL closed 4-walks, and ALL backtracking closed 6-walks have identically zero Peierls
  flux (`exp(i Φ) = 1`), while the `60` oriented chair hexagons exhibit exact reversal negation,
  strict local `U(1)` gauge invariance, exact `60 → 30` pairing `∑_{60} exp(i Φ) = ∑_{30} 2 cos Φ`,
  and an explicit Landau-gauge witness achieving `Φ = 25 B` (`Φ = π ≠ 0, cos Φ = -1 < 1` at
  `B = π / 25`). It does NOT construct the infinite-volume functional determinant `-ln det(1 - κ H[U])`.
- Part 3 proves the exact `A₄ = SU(5)` root-space decomposition under `ad_{genY5}` (`20 = 6 + 2 + 12`:
  `6` color roots of charge `0`, `2` weak roots of charge `0`, `12` leptoquark `X, Y` roots of
  charges `±5/6`), proves the exact centralizer of `genY5` in `sl(5, ℂ)` is the unique direct sum
  `sl(3)_c ⊕ sl(2)_L ⊕ ℂ · genY5` and in `su(5)` is the 12-dimensional compact Lie algebra
  `su(3)_c ⊕ su(2)_L ⊕ u(1)_Y` (`Module.finrank ℝ = 12 = 8 + 3 + 1`), exhibits an explicit
  non-Abelian `su(2)_L` triple `(weakT1, weakT2, weakT3)` commuting with BOTH `genY5` and all
  color `su(3)_c` matrices (explicitly curing Module 43's rank-3 `SU(4)` obstruction), and proves
  the exact trace normalizations `Tr(T₃²) = 1/2`, `Tr(Y²) = 5/6`, `Tr(T₃ Y) = 0`, `Tr(Q²) = 4/3`,
  `k_Y = 5/3`, and `sin²θ_W^GUT = 3/8`. It does NOT derive dynamical `SU(5)` symmetry breaking,
  proton-decay rates, or Yukawa unification.
- Part 4 constructs the exact 1-loop 4D SM beta coefficients `(41/10, -19/6, -7)` from
  `C₂ = (0, 2, 3)`, `N_g = 3`, `N_H = 1`, and Module 43's `sumT3_1gen, sumT2_1gen, sumY2_1gen`,
  proves the 5D KK gauge + eaten `A₅` scalar beta coefficient `bKK_gauge C₂ = -(7/2) C₂` evaluates
  to `(0, -7, -21/2)` (strictly anti-screening in exact Casimir ratio `0 : 2 : 3`), proves universal
  bulk SM generations shift all three beta coefficients equally (riding Module 43's Dynkin
  universality `= 2`), and proves that ANY universal shift `(Δb₄, Δb_KK)` leaves EVERY pairwise
  coupling difference `1/α_i(Λ) - 1/α_j(Λ)` and the 3-coupling unification locus strictly invariant
  while shifting the common UV inverse coupling uniformly. It does NOT perform numerical 2-loop
  RG integration or fix the physical compactification scale `M_c`.

WHAT IS PROVEN (4 parts, 4 registered Rung-2 `NodeMeta` records; `0 sorry`, `0 axiom`,
`0 native_decide`, `0 set_option`, `0` global instances; strictly standard Lean axioms
`[propext, Classical.choice, Quot.sound]`; all `root := .mathematics`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.AnomalyLedgerHoppingHexagonAndValleyObstructions

namespace Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit

open Foundation.Meta
open Foundation.Rung2.AnomalyLedgerHoppingHexagonAndValleyObstructions
open scoped Matrix

/-! ## Part 1 — Exact 4D `4-Diamond` (`z = 5`) Geometry & Exact `S₅` Dim-4 Lorentz Protection -/

section FourSimplexAndS5LorentzProtection

/-- The 4D physical zero-sum hyperplane `H₄ = { v : Fin 5 → ℝ | ∑ i, v i = 0 } ⊂ ℝ⁵`. -/
def H4Submodule : Submodule ℝ (Fin 5 → ℝ) where
  carrier := { v : Fin 5 → ℝ | ∑ i : Fin 5, v i = 0 }
  add_mem' := by
    intro u v hu hv
    show (∑ i : Fin 5, (u i + v i)) = 0
    rw [Finset.sum_add_distrib, hu, hv, add_zero]
  zero_mem' := by
    show (∑ _i : Fin 5, (0 : ℝ)) = 0
    simp
  smul_mem' := by
    intro c v hv
    show (∑ i : Fin 5, c * v i) = 0
    rw [← Finset.mul_sum, hv, mul_zero]

/-- Explicit orthogonal basis of the 4D zero-sum hyperplane `H₄ ⊂ ℝ⁵`:
`e₀ = (1,-1,0,0,0)`, `e₁ = (1,1,-2,0,0)`, `e₂ = (1,1,1,-3,0)`, `e₃ = (1,1,1,1,-4)`. -/
def h4BasisVec : Fin 4 → (Fin 5 → ℝ)
  | 0 => ![1, -1, 0, 0, 0]
  | 1 => ![1, 1, -2, 0, 0]
  | 2 => ![1, 1, 1, -3, 0]
  | 3 => ![1, 1, 1, 1, -4]

/-- Exact squared Euclidean norms of the 4 orthogonal basis vectors `h4BasisVec`: `![2, 6, 12, 20]`. -/
def h4BasisNormSq : Fin 4 → ℝ := ![2, 6, 12, 20]

/-- Every `h4BasisVec k` lies in `H₄` (`∑ i, e_k i = 0`), and the four vectors are pairwise
orthogonal with exact squared norms `![2, 6, 12, 20]`. -/
theorem h4BasisVec_mem_and_orthogonal :
    (∀ k : Fin 4, h4BasisVec k ∈ H4Submodule) ∧
    (∀ k l : Fin 4, (∑ i : Fin 5, h4BasisVec k i * h4BasisVec l i) =
      if k = l then h4BasisNormSq k else 0) := by
  constructor
  · intro k
    show (∑ i : Fin 5, h4BasisVec k i) = 0
    fin_cases k <;> simp [h4BasisVec, Fin.sum_univ_five] <;> norm_num
  · intro k l
    fin_cases k <;> fin_cases l <;>
      simp [h4BasisVec, h4BasisNormSq, Fin.sum_univ_five] <;> norm_num

/-- Explicit linear equivalence `H₄ ≃ₗ[ℝ] (Fin 4 → ℝ)` built from the orthogonal basis `h4BasisVec`,
certifying `H₄` is an exact copy of `ℝ⁴` with `Module.finrank ℝ H4Submodule = 4`. -/
noncomputable def h4EquivFin4 : H4Submodule ≃ₗ[ℝ] (Fin 4 → ℝ) where
  toFun v k := (∑ i : Fin 5, v.1 i * h4BasisVec k i) / h4BasisNormSq k
  map_add' u v := by
    funext k
    simp only [Submodule.coe_add, Pi.add_apply, add_mul, Finset.sum_add_distrib, add_div]
  map_smul' c v := by
    funext k
    simp only [Submodule.coe_smul, Pi.smul_apply, smul_eq_mul, RingHom.id_apply, mul_assoc,
      ← Finset.mul_sum, mul_div_assoc]
  invFun c := ⟨fun i => ∑ k : Fin 4, c k * h4BasisVec k i, by
    show (∑ i : Fin 5, ∑ k : Fin 4, c k * h4BasisVec k i) = 0
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun k _ => ?_
    rw [← Finset.mul_sum, h4BasisVec_mem_and_orthogonal.1 k, mul_zero]⟩
  left_inv v := by
    apply Subtype.ext
    funext i
    have hv' : (∑ j : Fin 5, v.1 j) = 0 := v.2
    rw [Fin.sum_univ_five] at hv'
    fin_cases i <;>
      simp [Fin.sum_univ_four, Fin.sum_univ_five, h4BasisVec, h4BasisNormSq] <;>
      linarith
  right_inv c := by
    funext k
    fin_cases k <;>
      simp [Fin.sum_univ_four, Fin.sum_univ_five, h4BasisVec, h4BasisNormSq] <;>
      ring

/-- Exact real dimension of the zero-sum physical spacetime hyperplane: `Module.finrank ℝ H₄ = 4`. -/
theorem h4Submodule_finrank : Module.finrank ℝ H4Submodule = 4 := by
  rw [LinearEquiv.finrank_eq h4EquivFin4, Module.finrank_fin_fun]

/-- Exact integer-scaled 4-simplex (`4-diamond`, `z = 5`) bond vectors in the zero-sum hyperplane
`∑_j v_a j = 0`: `bond4Z a j = 4` if `j = a`, else `-1` (zero square roots). -/
def bond4Z (a : Fin 5) (j : Fin 5) : ℤ :=
  if j = a then 4 else -1

/-- Real-valued 4-simplex (`4-diamond`, `z = 5`) bond vectors `bond4R a j = (bond4Z a j : ℝ)`. -/
def bond4R (a : Fin 5) (j : Fin 5) : ℝ :=
  (bond4Z a j : ℝ)

/-- Rank-2 bond completeness tensor `∑_{a : Fin 5} v_a ⊗ v_a` on `ℝ⁵`. -/
def bond4Rank2Tensor : Matrix (Fin 5) (Fin 5) ℝ :=
  Matrix.of fun i j => ∑ a : Fin 5, bond4R a i * bond4R a j

/-- **Exact 4D Regular 4-Simplex (`4-Diamond`, `z = 5`) Geometry:**
1. Every bond `v_a = bond4R a` lies in `H₄` (`∑_j v_a j = 0`) and the 5 bonds sum to `0`;
2. Exact inner products: `v_a · v_a = 20`, `v_a · v_b = -5` (`a ≠ b`), so cosine ratio `= -1/4`;
3. Exact rank-2 completeness tensor `(∑_a v_a ⊗ v_a)_{ij} = if i = j then 20 else -5`, which
   restricts to the exact isotropic scalar operator **`25 • id`** on 4D spacetime `H₄`! -/
theorem four_simplex_geometry_and_isotropy :
    (∀ a : Fin 5, bond4R a ∈ H4Submodule) ∧
    (∀ j : Fin 5, (∑ a : Fin 5, bond4R a j) = 0) ∧
    (∀ a b : Fin 5, (∑ j : Fin 5, bond4R a j * bond4R b j) = if a = b then 20 else -5) ∧
    (∀ a b : Fin 5, a ≠ b →
      (∑ j : Fin 5, bond4R a j * bond4R b j) / (∑ j : Fin 5, bond4R a j * bond4R a j) =
        -(1 / 4 : ℝ)) ∧
    (∀ i j : Fin 5, bond4Rank2Tensor i j = if i = j then 20 else -5) ∧
    (∀ v : Fin 5 → ℝ, v ∈ H4Submodule → bond4Rank2Tensor.mulVec v = (25 : ℝ) • v) := by
  have hmem : ∀ a : Fin 5, bond4R a ∈ H4Submodule := by
    intro a
    show (∑ j : Fin 5, bond4R a j) = 0
    fin_cases a <;> simp [bond4R, bond4Z, Fin.sum_univ_five] <;> norm_num
  have hsum : ∀ j : Fin 5, (∑ a : Fin 5, bond4R a j) = 0 := by
    intro j
    fin_cases j <;> simp [bond4R, bond4Z, Fin.sum_univ_five] <;> norm_num
  have hdot : ∀ a b : Fin 5, (∑ j : Fin 5, bond4R a j * bond4R b j) = if a = b then 20 else -5 := by
    intro a b
    fin_cases a <;> fin_cases b <;> simp [bond4R, bond4Z, Fin.sum_univ_five] <;> norm_num
  have hcos : ∀ a b : Fin 5, a ≠ b →
      (∑ j : Fin 5, bond4R a j * bond4R b j) / (∑ j : Fin 5, bond4R a j * bond4R a j) =
        -(1 / 4 : ℝ) := by
    intro a b hab
    rw [hdot a b, if_neg hab, hdot a a, if_pos rfl]
    norm_num
  have hten : ∀ i j : Fin 5, bond4Rank2Tensor i j = if i = j then 20 else -5 := by
    intro i j
    fin_cases i <;> fin_cases j <;>
      simp [bond4Rank2Tensor, bond4R, bond4Z, Fin.sum_univ_five] <;> norm_num
  have hiso : ∀ v : Fin 5 → ℝ, v ∈ H4Submodule → bond4Rank2Tensor.mulVec v = (25 : ℝ) • v := by
    intro v hv
    have hvsum : (∑ j : Fin 5, v j) = 0 := hv
    funext i
    simp only [Matrix.mulVec, dotProduct, Pi.smul_apply, smul_eq_mul]
    calc (∑ j : Fin 5, bond4Rank2Tensor i j * v j)
        = ∑ j : Fin 5, ((if i = j then (25 : ℝ) else 0) - 5) * v j := by
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [hten i j]
            split_ifs <;> ring
      _ = (∑ j : Fin 5, (if i = j then (25 : ℝ) else 0) * v j) -
            5 * (∑ j : Fin 5, v j) := by
            simp_rw [sub_mul, Finset.sum_sub_distrib, ← Finset.mul_sum]
      _ = 25 * v i := by
            rw [hvsum, mul_zero, sub_zero]
            simp
  exact ⟨hmem, hsum, hdot, hcos, hten, hiso⟩

/-- Orthogonal `5 × 5` permutation matrix `permMat5 σ` acting on `Fin 5 → ℝ` by
`(permMat5 σ).mulVec v i = v (σ⁻¹ i)`. -/
def permMat5 (σ : Equiv.Perm (Fin 5)) : Matrix (Fin 5) (Fin 5) ℝ :=
  Matrix.of fun i j => if i = σ j then 1 else 0

/-- Basic properties of `permMat5 σ`: action on vectors, orthogonality, preservation of `H₄`, and
multiplicativity `permMat5 (σ * τ) = permMat5 σ * permMat5 τ`. -/
theorem permMat5_properties (σ : Equiv.Perm (Fin 5)) :
    (∀ v : Fin 5 → ℝ, ∀ i : Fin 5, (permMat5 σ).mulVec v i = v (σ⁻¹ i)) ∧
    (permMat5 σ * (permMat5 σ)ᵀ = 1) ∧
    (∀ v : Fin 5 → ℝ, v ∈ H4Submodule → (permMat5 σ).mulVec v ∈ H4Submodule) ∧
    (∀ τ : Equiv.Perm (Fin 5), permMat5 (σ * τ) = permMat5 σ * permMat5 τ) := by
  have hmulVec : ∀ v : Fin 5 → ℝ, ∀ i : Fin 5, (permMat5 σ).mulVec v i = v (σ⁻¹ i) := by
    intro v i
    simp only [Matrix.mulVec, dotProduct, permMat5, Matrix.of_apply]
    have hrewrite : ∀ j : Fin 5, (if i = σ j then (1 : ℝ) else 0) * v j =
        if j = σ⁻¹ i then v j else 0 := by
      intro j
      by_cases h : j = σ⁻¹ i
      · subst h; simp
      · have hne : i ≠ σ j := fun hi => h (by simp [hi])
        rw [if_neg hne, if_neg h]; ring
    simp_rw [hrewrite]; simp
  have horth : permMat5 σ * (permMat5 σ)ᵀ = 1 := by
    ext i j
    simp only [Matrix.mul_apply, Matrix.transpose_apply, permMat5, Matrix.of_apply,
      Matrix.one_apply]
    have hrewrite : ∀ k : Fin 5, (if i = σ k then (1 : ℝ) else 0) *
        (if j = σ k then (1 : ℝ) else 0) = if k = σ⁻¹ i then (if i = j then 1 else 0) else 0 := by
      intro k
      by_cases hk : k = σ⁻¹ i
      · subst hk
        by_cases hij : i = j
        · subst hij; simp
        · simp [hij, Ne.symm hij]
      · have hne : i ≠ σ k := fun hi => hk (by simp [hi])
        rw [if_neg hne, if_neg hk]; ring
    simp_rw [hrewrite]; simp
  have hpres : ∀ v : Fin 5 → ℝ, v ∈ H4Submodule → (permMat5 σ).mulVec v ∈ H4Submodule := by
    intro v hv
    show (∑ i : Fin 5, (permMat5 σ).mulVec v i) = 0
    simp_rw [hmulVec]
    rw [Equiv.sum_comp σ⁻¹ v]
    exact hv
  have hcomp : ∀ τ : Equiv.Perm (Fin 5), permMat5 (σ * τ) = permMat5 σ * permMat5 τ := by
    intro τ
    ext i j
    simp only [Matrix.mul_apply, permMat5, Matrix.of_apply, Equiv.Perm.coe_mul, Function.comp_apply]
    have hrewrite : ∀ k : Fin 5, (if i = σ k then (1 : ℝ) else 0) *
        (if k = τ j then (1 : ℝ) else 0) = if k = τ j then (if i = σ (τ j) then 1 else 0) else 0 := by
      intro k
      by_cases hk : k = τ j
      · subst hk; simp
      · simp [hk]
    simp_rw [hrewrite]; simp
  exact ⟨hmulVec, horth, hpres, hcomp⟩

/-- Commutation with a single permutation matrix `permMat5 σ` is equivalent to entrywise invariance
`∀ i j, T (σ i) (σ j) = T i j`. -/
lemma comm_permMat5_iff (T : Matrix (Fin 5) (Fin 5) ℝ) (σ : Equiv.Perm (Fin 5)) :
    T * permMat5 σ = permMat5 σ * T ↔ ∀ i j : Fin 5, T (σ i) (σ j) = T i j := by
  have hL : ∀ i j : Fin 5, (T * permMat5 σ) i j = T i (σ j) := by
    intro i j
    simp only [Matrix.mul_apply, permMat5, Matrix.of_apply]
    have hrewrite : ∀ k : Fin 5, T i k * (if k = σ j then (1 : ℝ) else 0) =
        if k = σ j then T i k else 0 := by
      intro k; split_ifs <;> ring
    simp_rw [hrewrite]; simp
  have hR : ∀ i j : Fin 5, (permMat5 σ * T) i j = T (σ⁻¹ i) j := by
    intro i j
    simp only [Matrix.mul_apply, permMat5, Matrix.of_apply]
    have hrewrite : ∀ k : Fin 5, (if i = σ k then (1 : ℝ) else 0) * T k j =
        if k = σ⁻¹ i then T k j else 0 := by
      intro k
      by_cases hk : k = σ⁻¹ i
      · subst hk; simp
      · have hne : i ≠ σ k := fun hi => hk (by simp [hi])
        rw [if_neg hne, if_neg hk]; ring
    simp_rw [hrewrite]; simp
  constructor
  · intro h i j
    have hij := congrFun (congrFun h (σ i)) j
    rw [hL, hR] at hij
    simpa using hij
  · intro h
    ext i j
    rw [hL, hR]
    have hij := h (σ⁻¹ i) j
    simpa using hij

/-- Predicate for an `S₅`-invariant `5 × 5` real matrix (`T * P_σ = P_σ * T` for all `σ ∈ S₅`). -/
def IsS5Invariant5 (T : Matrix (Fin 5) (Fin 5) ℝ) : Prop :=
  ∀ σ : Equiv.Perm (Fin 5), T * permMat5 σ = permMat5 σ * T

/-- **Exact `S₅`-Invariant Matrix Structure Theorem:**
for ANY `T : Matrix (Fin 5) (Fin 5) ℝ`, the following four conditions are equivalent:
1. `IsS5Invariant5 T` (commutes with all 120 permutation matrices in `S₅`);
2. `∀ σ : Equiv.Perm (Fin 5), ∀ i j, T (σ i) (σ j) = T i j`;
3. `T` commutes with all transpositions `Equiv.swap a b`;
4. `∃ a b : ℝ, ∀ i j : Fin 5, T i j = if i = j then a else b` (i.e. `T = (a - b) • 1 + b • J₅`,
   automatically symmetric!). -/
theorem s5_invariant_matrix_characterization (T : Matrix (Fin 5) (Fin 5) ℝ) :
    (IsS5Invariant5 T ↔ ∀ σ : Equiv.Perm (Fin 5), ∀ i j : Fin 5, T (σ i) (σ j) = T i j) ∧
    (IsS5Invariant5 T ↔ ∀ a b : Fin 5, T * permMat5 (Equiv.swap a b) = permMat5 (Equiv.swap a b) * T) ∧
    (IsS5Invariant5 T ↔ ∃ a b : ℝ, ∀ i j : Fin 5, T i j = if i = j then a else b) := by
  have h1 : IsS5Invariant5 T ↔ ∀ σ : Equiv.Perm (Fin 5), ∀ i j : Fin 5, T (σ i) (σ j) = T i j := by
    unfold IsS5Invariant5
    exact forall_congr' fun σ => comm_permMat5_iff T σ
  have hswap_to_ab : (∀ a b : Fin 5, T * permMat5 (Equiv.swap a b) = permMat5 (Equiv.swap a b) * T) →
      ∃ a b : ℝ, ∀ i j : Fin 5, T i j = if i = j then a else b := by
    intro hsw
    have hsw' : ∀ a b i j : Fin 5, T (Equiv.swap a b i) (Equiv.swap a b j) = T i j :=
      fun a b => (comm_permMat5_iff T (Equiv.swap a b)).mp (hsw a b)
    refine ⟨T 0 0, T 0 1, fun i j => ?_⟩
    by_cases hij : i = j
    · subst hij
      rw [if_pos rfl]
      have h := hsw' 0 i 0 0
      simpa only [Equiv.swap_apply_left] using h
    · rw [if_neg hij]
      let τ₁ : Equiv.Perm (Fin 5) := Equiv.swap 0 i
      let k : Fin 5 := τ₁ 1
      have hki : k ≠ i := by
        intro h
        have h10 : (1 : Fin 5) = 0 := τ₁.injective (by simpa [k, τ₁] using h)
        exact absurd h10 (by decide)
      let τ₂ : Equiv.Perm (Fin 5) := Equiv.swap k j
      have hτ2i : τ₂ i = i := Equiv.swap_apply_of_ne_of_ne hki.symm hij
      have hτ2k : τ₂ k = j := Equiv.swap_apply_left k j
      have step1 : T i j = T i k := by
        have h := hsw' k j i k
        simpa only [τ₂, hτ2i, hτ2k] using h
      have step2 : T i k = T 0 1 := by
        have h := hsw' 0 i 0 1
        simpa only [τ₁, k, Equiv.swap_apply_left] using h
      exact step1.trans step2
  have hab_to_s5 : (∃ a b : ℝ, ∀ i j : Fin 5, T i j = if i = j then a else b) →
      IsS5Invariant5 T := by
    rintro ⟨a, b, hT⟩
    rw [h1]
    intro σ i j
    rw [hT (σ i) (σ j), hT i j]
    simp [σ.injective.eq_iff]
  refine ⟨h1, ?_, ?_⟩
  · constructor
    · intro h a b; exact h (Equiv.swap a b)
    · intro hsw; exact hab_to_s5 (hswap_to_ab hsw)
  · constructor
    · intro h; exact hswap_to_ab fun a b => h (Equiv.swap a b)
    · exact hab_to_s5

/-- **Exact `S₅`-Invariant Matrix Restriction to 4D Spacetime `H₄` is Scalar:**
every `S₅`-invariant `5 × 5` matrix `T` preserves `H₄` and acts on `H₄` as the exact scalar
multiple `(T 0 0 - T 0 1) • id` (unique scalar `c = T 0 0 - T 0 1`)! -/
theorem s5_invariant_matrix_on_H4_is_scalar (T : Matrix (Fin 5) (Fin 5) ℝ)
    (hT : IsS5Invariant5 T) :
    (∀ v : Fin 5 → ℝ, v ∈ H4Submodule → T.mulVec v ∈ H4Submodule) ∧
    (∀ v : Fin 5 → ℝ, v ∈ H4Submodule → T.mulVec v = (T 0 0 - T 0 1) • v) ∧
    (∃! c : ℝ, ∀ v : Fin 5 → ℝ, v ∈ H4Submodule → T.mulVec v = c • v) := by
  obtain ⟨a, b, hab⟩ := (s5_invariant_matrix_characterization T).2.2.mp hT
  have ha : T 0 0 = a := by simpa using hab 0 0
  have hb : T 0 1 = b := by simpa using hab 0 1
  have hact : ∀ v : Fin 5 → ℝ, v ∈ H4Submodule → T.mulVec v = (a - b) • v := by
    intro v hv
    have hvsum : (∑ j : Fin 5, v j) = 0 := hv
    funext i
    simp only [Matrix.mulVec, dotProduct, Pi.smul_apply, smul_eq_mul]
    calc (∑ j : Fin 5, T i j * v j)
        = ∑ j : Fin 5, ((if i = j then a - b else 0) + b) * v j := by
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [hab i j]; split_ifs <;> ring
      _ = (∑ j : Fin 5, (if i = j then a - b else 0) * v j) + b * (∑ j : Fin 5, v j) := by
            simp_rw [add_mul, Finset.sum_add_distrib, ← Finset.mul_sum]
      _ = (a - b) * v i := by
            rw [hvsum, mul_zero, add_zero]
            simp
  have hact' : ∀ v : Fin 5 → ℝ, v ∈ H4Submodule → T.mulVec v = (T 0 0 - T 0 1) • v := by
    rw [ha, hb]; exact hact
  refine ⟨fun v hv => by rw [hact' v hv]; exact H4Submodule.smul_mem _ hv, hact', ?_⟩
  refine ⟨T 0 0 - T 0 1, hact', fun c hc => ?_⟩
  have h0 := congrFun (hc (h4BasisVec 0) (h4BasisVec_mem_and_orthogonal.1 0)) 0
  have h1 := congrFun (hact' (h4BasisVec 0) (h4BasisVec_mem_and_orthogonal.1 0)) 0
  simp only [Pi.smul_apply, smul_eq_mul, h4BasisVec, Matrix.cons_val_zero, mul_one] at h0 h1
  linarith

/-- Orthogonal projection `projH4 : (Fin 5 → ℝ) →ₗ[ℝ] H4Submodule` sending `v ↦ v - (1/5)(∑ v) · 1`. -/
noncomputable def projH4 : (Fin 5 → ℝ) →ₗ[ℝ] H4Submodule where
  toFun v := ⟨fun i => v i - (∑ j : Fin 5, v j) / 5, by
    show (∑ i : Fin 5, (v i - (∑ j : Fin 5, v j) / 5)) = 0
    rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    ring⟩
  map_add' u v := by
    apply Subtype.ext; funext i
    simp only [Submodule.coe_add, Pi.add_apply, Finset.sum_add_distrib]
    ring
  map_smul' c v := by
    apply Subtype.ext; funext i
    simp only [Submodule.coe_smul, Pi.smul_apply, smul_eq_mul, RingHom.id_apply, ← Finset.mul_sum]
    ring

/-- The restricted `S₅` permutation representation `permH4 σ : H₄ →ₗ[ℝ] H₄`. -/
def permH4 (σ : Equiv.Perm (Fin 5)) : H4Submodule →ₗ[ℝ] H4Submodule where
  toFun v := ⟨(permMat5 σ).mulVec v.1, (permMat5_properties σ).2.2.1 v.1 v.2⟩
  map_add' u v := by
    apply Subtype.ext
    simp only [Submodule.coe_add, Matrix.mulVec_add]
  map_smul' c v := by
    apply Subtype.ext
    simp only [Submodule.coe_smul, Matrix.mulVec_smul, RingHom.id_apply]

/-- Intrinsic submodule of ALL `S₅`-equivariant linear endomorphisms of 4D spacetime `H₄`. -/
def s5InvariantEndH4 : Submodule ℝ (H4Submodule →ₗ[ℝ] H4Submodule) where
  carrier := { f : H4Submodule →ₗ[ℝ] H4Submodule |
    ∀ σ : Equiv.Perm (Fin 5), f.comp (permH4 σ) = (permH4 σ).comp f }
  add_mem' := by
    intro f g hf hg σ
    ext v i
    have hfv := congrFun (congrArg Subtype.val (LinearMap.congr_fun (hf σ) v)) i
    have hgv := congrFun (congrArg Subtype.val (LinearMap.congr_fun (hg σ) v)) i
    simp only [LinearMap.comp_apply, LinearMap.add_apply, Submodule.coe_add, Pi.add_apply,
      permH4, LinearMap.coe_mk, AddHom.coe_mk, Matrix.mulVec_add] at hfv hgv ⊢
    linarith
  zero_mem' := by
    intro σ; ext v i; simp [permH4]
  smul_mem' := by
    intro c f hf σ
    ext v i
    have hfv := congrFun (congrArg Subtype.val (LinearMap.congr_fun (hf σ) v)) i
    simp only [LinearMap.comp_apply, LinearMap.smul_apply, Submodule.coe_smul, Pi.smul_apply,
      smul_eq_mul, permH4, LinearMap.coe_mk, AddHom.coe_mk, Matrix.mulVec_smul] at hfv ⊢
    rw [hfv]

/-- **Exact Intrinsic `S₅` Dim-4 Lorentz Protection Theorem (`s5_invariant_linear_on_H4_is_scalar`):**
1. EVERY `S₅`-equivariant linear operator `f : H₄ →ₗ[ℝ] H₄` (whether or not it was given as a
   `5 × 5` matrix!) satisfies `f ∈ s5InvariantEndH4 ↔ ∃ c : ℝ, f = c • LinearMap.id` on 4D spacetime `H₄`;
2. Exact 1-dimensional invariant space **`Module.finrank ℝ s5InvariantEndH4 = 1`** (`κ_LIV ≡ 0`:
   zero spatial-vs-temporal velocity anisotropy permitted by `S₅` symmetry!). -/
theorem s5_invariant_linear_on_H4_is_scalar :
    (∀ f : H4Submodule →ₗ[ℝ] H4Submodule, f ∈ s5InvariantEndH4 ↔ ∃ c : ℝ, f = c • LinearMap.id) ∧
    Module.finrank ℝ s5InvariantEndH4 = 1 := by
  have hchar : ∀ f : H4Submodule →ₗ[ℝ] H4Submodule,
      f ∈ s5InvariantEndH4 ↔ ∃ c : ℝ, f = c • LinearMap.id := by
    intro f
    constructor
    · intro hf
      -- Lift `f` to a `5 × 5` matrix `T` via the `S₅`-equivariant orthogonal projection `projH4`
      let liftMap : (Fin 5 → ℝ) →ₗ[ℝ] (Fin 5 → ℝ) := (H4Submodule.subtype.comp f).comp projH4
      let T : Matrix (Fin 5) (Fin 5) ℝ := LinearMap.toMatrix' liftMap
      have hproj_perm : ∀ (σ : Equiv.Perm (Fin 5)) (v : Fin 5 → ℝ),
          projH4 ((permMat5 σ).mulVec v) = permH4 σ (projH4 v) := by
        intro σ v
        apply Subtype.ext; funext i
        have hact := (permMat5_properties σ).1
        simp only [projH4, permH4, LinearMap.coe_mk, AddHom.coe_mk, hact]
        rw [Equiv.sum_comp σ⁻¹ v]
      have hproj_id : ∀ v : H4Submodule, projH4 v.1 = v := by
        intro v
        apply Subtype.ext; funext i
        have hv : (∑ j : Fin 5, v.1 j) = 0 := v.2
        simp [projH4, hv]
      have hT_s5 : IsS5Invariant5 T := by
        intro σ
        apply Matrix.toLin'.injective
        apply LinearMap.ext
        intro v
        have h1 : (T * permMat5 σ).mulVec v = T.mulVec ((permMat5 σ).mulVec v) :=
          (Matrix.mulVec_mulVec v T (permMat5 σ)).symm
        have h2 : (permMat5 σ * T).mulVec v = (permMat5 σ).mulVec (T.mulVec v) :=
          (Matrix.mulVec_mulVec v (permMat5 σ) T).symm
        simp only [Matrix.toLin'_apply, h1, h2]
        have hT_eq : ∀ u : Fin 5 → ℝ, T.mulVec u = liftMap u := fun u =>
          LinearMap.congr_fun (Matrix.toLin'_toMatrix' liftMap) u
        rw [hT_eq, hT_eq]
        have hcomm := LinearMap.congr_fun (hf σ) (projH4 v)
        have hval := congrArg Subtype.val hcomm
        funext i
        simp only [liftMap, LinearMap.comp_apply, Submodule.coe_subtype, hproj_perm σ v]
        simpa only [LinearMap.comp_apply, permH4, LinearMap.coe_mk, AddHom.coe_mk] using
          congrFun hval i
      obtain ⟨_, hact, _⟩ := s5_invariant_matrix_on_H4_is_scalar T hT_s5
      refine ⟨T 0 0 - T 0 1, ?_⟩
      ext v i
      have hT_eq : T.mulVec v.1 = liftMap v.1 :=
        LinearMap.congr_fun (Matrix.toLin'_toMatrix' liftMap) v.1
      have hfv : (f v).1 = T.mulVec v.1 := by
        rw [hT_eq]
        simp only [liftMap, LinearMap.comp_apply, Submodule.coe_subtype, hproj_id v]
      have hi := congrFun (hfv.trans (hact v.1 v.2)) i
      simpa only [LinearMap.smul_apply, LinearMap.id_apply, Submodule.coe_smul, Pi.smul_apply,
        smul_eq_mul] using hi
    · rintro ⟨c, rfl⟩ σ
      ext v i
      simp [permH4, Matrix.mulVec_smul]
  let eH4 : s5InvariantEndH4 ≃ₗ[ℝ] ℝ :=
    { toFun := fun f => (f.1 ⟨h4BasisVec 0, h4BasisVec_mem_and_orthogonal.1 0⟩).1 0
      map_add' := fun f g => by simp
      map_smul' := fun r f => by simp
      invFun := fun c => ⟨c • LinearMap.id, (hchar _).mpr ⟨c, rfl⟩⟩
      left_inv := fun f => by
        obtain ⟨c, hc⟩ := (hchar f.1).mp f.2
        apply Subtype.ext
        change (f.1 ⟨h4BasisVec 0, h4BasisVec_mem_and_orthogonal.1 0⟩).1 0 • LinearMap.id = f.1
        rw [hc]
        congr 1
        simp [h4BasisVec]
      right_inv := fun c => by
        simp [h4BasisVec] }
  have hdim : Module.finrank ℝ s5InvariantEndH4 = 1 := by
    rw [LinearEquiv.finrank_eq eH4, Module.finrank_self]
  exact ⟨hchar, hdim⟩

/-! ### Explicit Contrast: `3D Diamond × 1D Time` (`O_h × ℤ₂` on `ℝ⁴`, `finrank = 2`) & `S₄ ⊂ S₅` on `H₄` -/

/-- Generators of the spatial-plus-time symmetry group `O_h × ℤ₂` on `ℝ⁴` (`0,1,2` spatial, `3` time):
spatial permutations `swap 0 1`, `swap 1 2`, spatial sign flips `diag(-1,1,1,1)`, `diag(1,-1,1,1)`,
`diag(1,1,-1,1)`, and time reversal `diag(1,1,1,-1)`. -/
def ohTimeGen : Fin 6 → Matrix (Fin 4) (Fin 4) ℝ
  | 0 => !![0, 1, 0, 0; 1, 0, 0, 0; 0, 0, 1, 0; 0, 0, 0, 1]
  | 1 => !![1, 0, 0, 0; 0, 0, 1, 0; 0, 1, 0, 0; 0, 0, 0, 1]
  | 2 => Matrix.diagonal ![-1, 1, 1, 1]
  | 3 => Matrix.diagonal ![1, -1, 1, 1]
  | 4 => Matrix.diagonal ![1, 1, -1, 1]
  | 5 => Matrix.diagonal ![1, 1, 1, -1]

/-- Spatial isotropic basis tensor `diag(1, 1, 1, 0)` on `ℝ⁴`. -/
def spatialIso4 : Matrix (Fin 4) (Fin 4) ℝ := Matrix.diagonal ![1, 1, 1, 0]

/-- Temporal basis tensor `diag(0, 0, 0, 1)` on `ℝ⁴`. -/
def temporalIso4 : Matrix (Fin 4) (Fin 4) ℝ := Matrix.diagonal ![0, 0, 0, 1]

/-- Submodule of `O_h × ℤ₂`-invariant `4 × 4` real rank-2 tensors on `ℝ⁴ = ℝ³_space × ℝ_time`. -/
def ohTimeInvariantSubmodule : Submodule ℝ (Matrix (Fin 4) (Fin 4) ℝ) where
  carrier := { M | ∀ k : Fin 6, M * ohTimeGen k = ohTimeGen k * M }
  add_mem' := by
    intro A B hA hB k
    rw [add_mul, mul_add, hA k, hB k]
  zero_mem' := by intro k; simp
  smul_mem' := by
    intro c A hA k
    rw [Matrix.smul_mul, Matrix.mul_smul, hA k]

/-- Explicit `S₄`-invariant (coordinate-4-fixing) `5 × 5` matrix `E_{4,4}` that commutes with every
`permMat5 σ` fixing `4`, yet restricts to a NON-SCALAR linear map on `H₄`! -/
def s4AnisoMatrix5 : Matrix (Fin 5) (Fin 5) ℝ :=
  Matrix.of fun i j => if i = 4 ∧ j = 4 then 1 else 0

private lemma ohTimeGen_orth (k : Fin 6) : ohTimeGen k * (ohTimeGen k)ᵀ = 1 := by
  fin_cases k
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [ohTimeGen, Matrix.mul_apply, Fin.sum_univ_four]
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [ohTimeGen, Matrix.mul_apply, Fin.sum_univ_four]
  all_goals
    simp only [ohTimeGen, Matrix.diagonal_transpose, Matrix.diagonal_mul_diagonal]
    ext i j; fin_cases i <;> fin_cases j <;> simp

private lemma mem_ohTimeInvariant_iff (M : Matrix (Fin 4) (Fin 4) ℝ) :
    M ∈ ohTimeInvariantSubmodule ↔ ∃ c_s c_t : ℝ, M = Matrix.diagonal ![c_s, c_s, c_s, c_t] := by
  constructor
  · intro hM
    have h0 := hM 0; have h1 := hM 1; have h2 := hM 2
    have h3 := hM 3; have h4 := hM 4; have h5 := hM 5
    have hdiag_comm : ∀ (d : Fin 4 → ℝ) (i j : Fin 4),
        M * Matrix.diagonal d = Matrix.diagonal d * M → d i ≠ d j → M i j = 0 := by
      intro d i j hcomm hne
      have h := congrFun (congrFun hcomm i) j
      simp only [Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have hmul : M i j * (d j - d i) = 0 := by linear_combination h
      exact (mul_eq_zero.mp hmul).resolve_right (sub_ne_zero.mpr hne.symm)
    have hoff : ∀ i j : Fin 4, i ≠ j → M i j = 0 := by
      intro i j hij
      fin_cases i
      · exact hdiag_comm ![-1, 1, 1, 1] 0 j h2 (by fin_cases j <;> simp_all <;> norm_num)
      · exact hdiag_comm ![1, -1, 1, 1] 1 j h3 (by fin_cases j <;> simp_all <;> norm_num)
      · exact hdiag_comm ![1, 1, -1, 1] 2 j h4 (by fin_cases j <;> simp_all <;> norm_num)
      · exact hdiag_comm ![1, 1, 1, -1] 3 j h5 (by fin_cases j <;> simp_all <;> norm_num)
    have hd01 : M 0 0 = M 1 1 := by
      have h := congrFun (congrFun h0 0) 1
      simpa [ohTimeGen, Matrix.mul_apply, Fin.sum_univ_four] using h
    have hd12 : M 1 1 = M 2 2 := by
      have h := congrFun (congrFun h1 1) 2
      simpa [ohTimeGen, Matrix.mul_apply, Fin.sum_univ_four] using h
    refine ⟨M 0 0, M 3 3, ?_⟩
    ext i j
    by_cases hij : i = j
    · subst hij
      fin_cases i <;> simp [hd01, hd12]
    · simp [hij, hoff i j hij]
  · rintro ⟨cs, ct, rfl⟩ k
    fin_cases k
    · ext i j; fin_cases i <;> fin_cases j <;>
        simp [ohTimeGen, Matrix.mul_apply, Fin.sum_univ_four]
    · ext i j; fin_cases i <;> fin_cases j <;>
        simp [ohTimeGen, Matrix.mul_apply, Fin.sum_univ_four]
    all_goals
      simp only [ohTimeGen, Matrix.diagonal_mul_diagonal]
      congr 1; funext i; ring

/-- **Exact Dim-4 LIV Obstruction Contrast (`O_h × ℤ₂` on `ℝ⁴` has `finrank = 2`, `S₄ ⊂ S₅` on `H₄`
is non-scalar):**
1. On `3D diamond × 1D time` (`ℝ⁴`), a `4 × 4` tensor commutes with all `O_h × ℤ₂` generators iff
   `M = diag(c_s, c_s, c_s, c_t)` (`Module.finrank ℝ ohTimeInvariantSubmodule = 2`), admitting the
   anisotropic witness `diag(1, 1, 1, 2)` (`c_s = 1 ≠ 2 = c_t`, NOT a scalar multiple of `1`);
2. Likewise, restricting `S₅` to the `S₄` subgroup fixing coordinate `4` on `H₄` allows the
   `S₄`-equivariant operator `v ↦ projH4 (s4AnisoMatrix5.mulVec v)`, which annihilates `e₀` while
   scaling `e₃` by `4/5 ≠ 0` — hence is NOT scalar on `H₄`! -/
theorem oh_time_and_s4_allow_velocity_anisotropy :
    (∀ k : Fin 6, ohTimeGen k * (ohTimeGen k)ᵀ = 1) ∧
    (∀ M : Matrix (Fin 4) (Fin 4) ℝ,
      M ∈ ohTimeInvariantSubmodule ↔ ∃ c_s c_t : ℝ, M = Matrix.diagonal ![c_s, c_s, c_s, c_t]) ∧
    Module.finrank ℝ ohTimeInvariantSubmodule = 2 ∧
    (Matrix.diagonal ![(1 : ℝ), 1, 1, 2] ∈ ohTimeInvariantSubmodule ∧
      ∀ c : ℝ, Matrix.diagonal ![(1 : ℝ), 1, 1, 2] ≠ c • (1 : Matrix (Fin 4) (Fin 4) ℝ)) ∧
    (∃ f : H4Submodule →ₗ[ℝ] H4Submodule,
      (∀ σ : Equiv.Perm (Fin 5), σ 4 = 4 → f.comp (permH4 σ) = (permH4 σ).comp f) ∧
      ¬ ∃ c : ℝ, f = c • LinearMap.id) := by
  have horth := ohTimeGen_orth
  have hchar := mem_ohTimeInvariant_iff
  have hli : LinearIndependent ℝ ![spatialIso4, temporalIso4] := by
    rw [Fintype.linearIndependent_iff]
    intro g hg i
    have h00 := congrFun (congrFun hg 0) 0
    have h33 := congrFun (congrFun hg 3) 3
    simp [Fin.sum_univ_two, spatialIso4, temporalIso4] at h00 h33
    fin_cases i <;> dsimp <;> linarith
  have hspan : ohTimeInvariantSubmodule =
      Submodule.span ℝ (Set.range ![spatialIso4, temporalIso4]) := by
    ext M
    rw [hchar M, Submodule.mem_span_range_iff_exists_fun]
    constructor
    · rintro ⟨cs, ct, rfl⟩
      refine ⟨![cs, ct], ?_⟩
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [Fin.sum_univ_two, spatialIso4, temporalIso4]
    · rintro ⟨c, rfl⟩
      refine ⟨c 0, c 1, ?_⟩
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [Fin.sum_univ_two, spatialIso4, temporalIso4]
  have hdim : Module.finrank ℝ ohTimeInvariantSubmodule = 2 := by
    rw [hspan, finrank_span_eq_card hli, Fintype.card_fin]
  have hwit_mem : Matrix.diagonal ![(1 : ℝ), 1, 1, 2] ∈ ohTimeInvariantSubmodule :=
    (hchar _).mpr ⟨1, 2, rfl⟩
  have hwit_ne : ∀ c : ℝ,
      Matrix.diagonal ![(1 : ℝ), 1, 1, 2] ≠ c • (1 : Matrix (Fin 4) (Fin 4) ℝ) := by
    intro c hc
    have h00 := congrFun (congrFun hc 0) 0
    have h33 := congrFun (congrFun hc 3) 3
    simp at h00 h33
    linarith
  -- Explicit S₄-invariant non-scalar operator on H₄: `v ↦ projH4 (s4AnisoMatrix5.mulVec v)`
  let fS4 : H4Submodule →ₗ[ℝ] H4Submodule :=
    (projH4.comp (Matrix.toLin' s4AnisoMatrix5)).comp H4Submodule.subtype
  have hfS4_comm : ∀ σ : Equiv.Perm (Fin 5), σ 4 = 4 →
      fS4.comp (permH4 σ) = (permH4 σ).comp fS4 := by
    intro σ hσ4
    have hσ4inv : σ⁻¹ 4 = 4 := by
      have := congrArg (fun x => σ⁻¹ x) hσ4
      simpa using this.symm
    ext v i
    have hact := (permMat5_properties σ).1
    have hmul : ∀ u : Fin 5 → ℝ, ∀ j : Fin 5,
        s4AnisoMatrix5.mulVec u j = if j = 4 then u 4 else 0 := by
      intro u j
      simp only [Matrix.mulVec, dotProduct, s4AnisoMatrix5, Matrix.of_apply]
      by_cases hj : j = 4
      · subst hj; simp
      · simp [hj]
    simp only [fS4, LinearMap.comp_apply, Submodule.coe_subtype, Matrix.toLin'_apply,
      projH4, permH4, LinearMap.coe_mk, AddHom.coe_mk, hact, hmul, hσ4inv,
      Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
    by_cases hi : i = 4
    · subst hi; rw [if_pos rfl, if_pos hσ4inv]
    · have hne : σ⁻¹ i ≠ 4 := fun h => hi (by simpa [hσ4] using congrArg σ h)
      rw [if_neg hi, if_neg hne]
  have hfS4_not_scalar : ¬ ∃ c : ℝ, fS4 = c • LinearMap.id := by
    rintro ⟨c, hc⟩
    have he0 := congrFun (congrArg Subtype.val
      (LinearMap.congr_fun hc ⟨h4BasisVec 0, h4BasisVec_mem_and_orthogonal.1 0⟩)) 0
    have he3 := congrFun (congrArg Subtype.val
      (LinearMap.congr_fun hc ⟨h4BasisVec 3, h4BasisVec_mem_and_orthogonal.1 3⟩)) 4
    simp [fS4, projH4, s4AnisoMatrix5, h4BasisVec, Matrix.mulVec, dotProduct,
      Fin.sum_univ_five] at he0 he3
    linarith
  exact ⟨horth, hchar, hdim, ⟨hwit_mem, hwit_ne⟩, ⟨fS4, hfS4_comm, hfS4_not_scalar⟩⟩

/-- **Headline Theorem 1 (Part 1 — Exact 4D `4-Diamond` `z = 5` Geometry & Exact `S₅` Dim-4 Lorentz Protection):** -/
theorem four_diamond_s5_dim4_lorentz_protection :
    (Module.finrank ℝ H4Submodule = 4) ∧
    ((∀ a : Fin 5, bond4R a ∈ H4Submodule) ∧
     (∀ j : Fin 5, (∑ a : Fin 5, bond4R a j) = 0) ∧
     (∀ a b : Fin 5, (∑ j : Fin 5, bond4R a j * bond4R b j) = if a = b then 20 else -5) ∧
     (∀ a b : Fin 5, a ≠ b →
       (∑ j : Fin 5, bond4R a j * bond4R b j) / (∑ j : Fin 5, bond4R a j * bond4R a j) =
         -(1 / 4 : ℝ)) ∧
     (∀ i j : Fin 5, bond4Rank2Tensor i j = if i = j then 20 else -5) ∧
     (∀ v : Fin 5 → ℝ, v ∈ H4Submodule → bond4Rank2Tensor.mulVec v = (25 : ℝ) • v)) ∧
    (∀ T : Matrix (Fin 5) (Fin 5) ℝ,
      (IsS5Invariant5 T ↔ ∀ a b : Fin 5, T * permMat5 (Equiv.swap a b) = permMat5 (Equiv.swap a b) * T) ∧
      (IsS5Invariant5 T ↔ ∃ a b : ℝ, ∀ i j : Fin 5, T i j = if i = j then a else b) ∧
      (IsS5Invariant5 T → ∀ v : Fin 5 → ℝ, v ∈ H4Submodule → T.mulVec v = (T 0 0 - T 0 1) • v)) ∧
    ((∀ f : H4Submodule →ₗ[ℝ] H4Submodule, f ∈ s5InvariantEndH4 ↔ ∃ c : ℝ, f = c • LinearMap.id) ∧
     Module.finrank ℝ s5InvariantEndH4 = 1) ∧
    ((∀ k : Fin 6, ohTimeGen k * (ohTimeGen k)ᵀ = 1) ∧
     (∀ M : Matrix (Fin 4) (Fin 4) ℝ,
        M ∈ ohTimeInvariantSubmodule ↔ ∃ c_s c_t : ℝ, M = Matrix.diagonal ![c_s, c_s, c_s, c_t]) ∧
     Module.finrank ℝ ohTimeInvariantSubmodule = 2 ∧
     (Matrix.diagonal ![(1 : ℝ), 1, 1, 2] ∈ ohTimeInvariantSubmodule ∧
       ∀ c : ℝ, Matrix.diagonal ![(1 : ℝ), 1, 1, 2] ≠ c • (1 : Matrix (Fin 4) (Fin 4) ℝ)) ∧
     (∃ f : H4Submodule →ₗ[ℝ] H4Submodule,
       (∀ σ : Equiv.Perm (Fin 5), σ 4 = 4 → f.comp (permH4 σ) = (permH4 σ).comp f) ∧
       ¬ ∃ c : ℝ, f = c • LinearMap.id)) :=
  ⟨h4Submodule_finrank,
   four_simplex_geometry_and_isotropy,
   fun T => ⟨(s5_invariant_matrix_characterization T).2.1,
     (s5_invariant_matrix_characterization T).2.2,
     fun hT => (s5_invariant_matrix_on_H4_is_scalar T hT).2.1⟩,
   s5_invariant_linear_on_H4_is_scalar,
   oh_time_and_s4_allow_velocity_anisotropy⟩

end FourSimplexAndS5LorentzProtection

/-! ## Part 2 — Exact `4-Diamond` (`z = 5`) Girth-6 `60 / 30 / 12` Chair-Hexagon & `κ¹..κ⁵` Gauge Independence -/

section FourDiamondGirth6HoppingExpansion

/-- Every coordinate of `bond4Z a` satisfies `bond4Z a j = 5 * q - 1` (congruent to `-1 mod 5`). -/
lemma bond4Z_congruent_neg_one_mod_five (a j : Fin 5) :
    ∃ q : ℤ, bond4Z a j = 5 * q - 1 := by
  unfold bond4Z
  split_ifs
  · exact ⟨1, by norm_num⟩
  · exact ⟨0, by norm_num⟩

/-- Zero-sum property of integer `4-diamond` bond vectors: `∑_j bond4Z a j = 0`. -/
theorem bond4Z_sum_zero (a : Fin 5) : (∑ j : Fin 5, bond4Z a j) = 0 := by
  fin_cases a <;> decide

/-- Exact dot-product indicator on `4-diamond`: `δ₄(u) · δ₄(x) = 25 · 1_{u=x} − 5`. -/
theorem bond4Z_dot_indicator (u x : Fin 5) :
    (∑ j : Fin 5, bond4Z u j * bond4Z x j) = (if u = x then (25 : ℤ) else 0) - 5 := by
  fin_cases u <;> fin_cases x <;> decide

/-- **Exact bond-sum multiplicity identity on `4-diamond`:**
for ANY `k : ℕ`, ANY `a : Fin k → Fin 5`, and ANY `x : Fin 5`,
`(∑_{i : Fin k} δ₄(a_i)) · δ₄(x) = 25 · #{i | a_i = x} − 5 k`. -/
theorem bond4Z_sum_dot_eq_count {k : ℕ} (a : Fin k → Fin 5) (x : Fin 5) :
    (∑ j : Fin 5, (∑ i : Fin k, bond4Z (a i) j) * bond4Z x j) =
      25 * ((Finset.univ.filter (fun i : Fin k => a i = x)).card : ℤ) - 5 * (k : ℤ) := by
  have hswap :
      (∑ j : Fin 5, (∑ i : Fin k, bond4Z (a i) j) * bond4Z x j) =
        ∑ i : Fin k, ∑ j : Fin 5, bond4Z (a i) j * bond4Z x j := by
    simp_rw [Finset.sum_mul]
    exact Finset.sum_comm
  rw [hswap]
  simp_rw [bond4Z_dot_indicator]
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    Finset.sum_ite, Finset.sum_const, Finset.sum_const_zero, add_zero, nsmul_eq_mul,
    mul_comm _ (25 : ℤ), mul_comm _ (5 : ℤ)]

/-- **Equal-length `4-diamond` bond sums uniquely determine the bond multiset:**
`∑_{i : Fin k} δ₄(a_i) = ∑_{i : Fin k} δ₄(b_i)` forces equal multiplicities for every `x : Fin 5`. -/
theorem bond4Z_sum_eq_implies_count_eq {k : ℕ} (a b : Fin k → Fin 5)
    (h : ∀ j : Fin 5, ∑ i : Fin k, bond4Z (a i) j = ∑ i : Fin k, bond4Z (b i) j) :
    ∀ x : Fin 5,
      (Finset.univ.filter (fun i : Fin k => a i = x)).card =
      (Finset.univ.filter (fun i : Fin k => b i = x)).card := by
  intro x
  have hdot :
      (∑ j : Fin 5, (∑ i : Fin k, bond4Z (a i) j) * bond4Z x j) =
      (∑ j : Fin 5, (∑ i : Fin k, bond4Z (b i) j) * bond4Z x j) := by
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [h j]
  rw [bond4Z_sum_dot_eq_count a x, bond4Z_sum_dot_eq_count b x] at hdot
  omega

/-- **Exact Bipartite Mod-5 Exclusion of ALL Odd-Length Closed Walks (`2m + 1`) on `4-Diamond`:**
an alternating sum of `m + 1` positive and `m` negative `4-diamond` bonds is `≡ -1 (mod 5)` in
every coordinate and can NEVER vanish! -/
theorem bond4Z_no_closed_walk_odd_general {m : ℕ} (a : Fin (m + 1) → Fin 5) (b : Fin m → Fin 5) :
    ¬ (∀ j : Fin 5, (∑ i : Fin (m + 1), bond4Z (a i) j) - (∑ i : Fin m, bond4Z (b i) j) = 0) := by
  intro h
  have h0 := h 0
  have hmodA : (∑ i : Fin (m + 1), bond4Z (a i) 0) % 5 = (-(m + 1 : ℤ)) % 5 := by
    have hcongr : (∑ i : Fin (m + 1), (bond4Z (a i) 0 + 1)) % 5 = 0 := by
      have hdiv : ∀ i : Fin (m + 1), (5 : ℤ) ∣ (bond4Z (a i) 0 + 1) := by
        intro i
        obtain ⟨q, hq⟩ := bond4Z_congruent_neg_one_mod_five (a i) 0
        exact ⟨q, by linarith⟩
      exact Int.emod_eq_zero_of_dvd (Finset.dvd_sum fun i _ => hdiv i)
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin] at hcongr
    simp only [nsmul_eq_mul, mul_one] at hcongr
    omega
  have hmodB : (∑ i : Fin m, bond4Z (b i) 0) % 5 = (-(m : ℤ)) % 5 := by
    have hcongr : (∑ i : Fin m, (bond4Z (b i) 0 + 1)) % 5 = 0 := by
      have hdiv : ∀ i : Fin m, (5 : ℤ) ∣ (bond4Z (b i) 0 + 1) := by
        intro i
        obtain ⟨q, hq⟩ := bond4Z_congruent_neg_one_mod_five (b i) 0
        exact ⟨q, by linarith⟩
      exact Int.emod_eq_zero_of_dvd (Finset.dvd_sum fun i _ => hdiv i)
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin] at hcongr
    simp only [nsmul_eq_mul, mul_one] at hcongr
    omega
  omega

/-- No closed walks of lengths 1, 3, or 5 exist on `4-diamond`. -/
theorem bond4Z_no_closed_walk_1_3_5 :
    (∀ a : Fin 5, ¬ (∀ j : Fin 5, bond4Z a j = 0)) ∧
    (∀ a b c : Fin 5, ¬ (∀ j : Fin 5, bond4Z a j - bond4Z b j + bond4Z c j = 0)) ∧
    (∀ a b c d e : Fin 5, ¬ (∀ j : Fin 5,
      bond4Z a j - bond4Z b j + bond4Z c j - bond4Z d j + bond4Z e j = 0)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro a h
    obtain ⟨qa, hqa⟩ := bond4Z_congruent_neg_one_mod_five a 0
    have h0 := h 0; omega
  · intro a b c h
    obtain ⟨qa, hqa⟩ := bond4Z_congruent_neg_one_mod_five a 0
    obtain ⟨qb, hqb⟩ := bond4Z_congruent_neg_one_mod_five b 0
    obtain ⟨qc, hqc⟩ := bond4Z_congruent_neg_one_mod_five c 0
    have h0 := h 0; omega
  · intro a b c d e h
    obtain ⟨qa, hqa⟩ := bond4Z_congruent_neg_one_mod_five a 0
    obtain ⟨qb, hqb⟩ := bond4Z_congruent_neg_one_mod_five b 0
    obtain ⟨qc, hqc⟩ := bond4Z_congruent_neg_one_mod_five c 0
    obtain ⟨qd, hqd⟩ := bond4Z_congruent_neg_one_mod_five d 0
    obtain ⟨qe, hqe⟩ := bond4Z_congruent_neg_one_mod_five e 0
    have h0 := h 0; omega

/-- **No non-backtracking closed 2-walk on `4-diamond`:** `δ₄(a) − δ₄(b) = 0 → a = b`. -/
theorem bond4Z_no_closed_walk_2 {a b : Fin 5}
    (h : ∀ j : Fin 5, bond4Z a j - bond4Z b j = 0) : a = b := by
  have hcnt := bond4Z_sum_eq_implies_count_eq (k := 1) (fun _ => a) (fun _ => b)
    (fun j => by simpa using sub_eq_zero.mp (h j)) a
  have hpos : 0 < (Finset.univ.filter (fun _ : Fin 1 => b = a)).card := by
    rw [← hcnt]; simp
  obtain ⟨_, hi⟩ := Finset.card_pos.mp hpos
  exact (Finset.mem_filter.mp hi).2.symm

/-- **Exact Closed 4-Walk Dichotomy on `4-Diamond` (Girth ≥ 6):**
every closed 4-walk `δ₄(a₀) − δ₄(b₀) + δ₄(a₁) − δ₄(b₁) = 0` MUST backtrack:
`(a₀ = b₀ ∧ a₁ = b₁) ∨ (a₀ = b₁ ∧ a₁ = b₀)`. -/
theorem bond4Z_closed_walk_4_dichotomy {a₀ b₀ a₁ b₁ : Fin 5}
    (h : ∀ j : Fin 5, bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j = 0) :
    (a₀ = b₀ ∧ a₁ = b₁) ∨ (a₀ = b₁ ∧ a₁ = b₀) := by
  have hsum : ∀ j : Fin 5,
      (∑ i : Fin 2, bond4Z ((![a₀, a₁] : Fin 2 → Fin 5) i) j) =
      (∑ i : Fin 2, bond4Z ((![b₀, b₁] : Fin 2 → Fin 5) i) j) := by
    intro j
    have hj := h j
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
    linarith
  have hcnt := bond4Z_sum_eq_implies_count_eq (k := 2) ![a₀, a₁] ![b₀, b₁] hsum a₀
  have hpos : 0 < (Finset.univ.filter (fun i : Fin 2 => (![b₀, b₁] : Fin 2 → Fin 5) i = a₀)).card := by
    rw [← hcnt]
    exact Finset.card_pos.mpr ⟨(0 : Fin 2), by simp⟩
  obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
  have heq : (![b₀, b₁] : Fin 2 → Fin 5) i = a₀ := (Finset.mem_filter.mp hi).2
  fin_cases i
  · have h0 : a₀ = b₀ := heq.symm
    subst h0
    exact Or.inl ⟨rfl, bond4Z_no_closed_walk_2 fun j => by linarith [h j]⟩
  · have h0 : a₀ = b₁ := heq.symm
    subst h0
    exact Or.inr ⟨rfl, bond4Z_no_closed_walk_2 fun j => by linarith [h j]⟩

/-- Immediate girth-6 corollary: no non-backtracking closed 4-walk exists on `4-diamond`. -/
theorem bond4Z_no_nonbacktracking_walk_4 :
    ¬ ∃ a₀ b₀ a₁ b₁ : Fin 5,
      (∀ j : Fin 5, bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j = 0) ∧
      a₀ ≠ b₀ ∧ b₀ ≠ a₁ ∧ a₁ ≠ b₁ ∧ b₁ ≠ a₀ := by
  rintro ⟨a₀, b₀, a₁, b₁, hcl, h0, _, _, h3⟩
  rcases bond4Z_closed_walk_4_dichotomy hcl with ⟨hab, _⟩ | ⟨hab, _⟩
  · exact h0 hab
  · exact h3 hab.symm

/-- **Complete Classification of ALL Non-Backtracking Closed 6-Walks on `4-Diamond`:**
every closed 6-walk `δ₄(a₀) − δ₄(b₀) + δ₄(a₁) − δ₄(b₁) + δ₄(a₂) − δ₄(b₂) = 0` with
`a₀ ≠ b₀`, `b₀ ≠ a₁`, `a₁ ≠ b₁`, `b₂ ≠ a₀` MUST be a chair hexagon
`b₁ = a₀, a₂ = b₀, b₂ = a₁` with `a₀, b₀, a₁` pairwise distinct (automatically implying
`b₁ ≠ a₂` and `a₂ ≠ b₂` as well). -/
theorem bond4Z_closed_walk_6_classification {a₀ b₀ a₁ b₁ a₂ b₂ : Fin 5}
    (h : ∀ j : Fin 5,
      bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j + bond4Z a₂ j - bond4Z b₂ j = 0)
    (h0 : a₀ ≠ b₀) (h1 : b₀ ≠ a₁) (h2 : a₁ ≠ b₁) (h5 : b₂ ≠ a₀) :
    a₀ ≠ b₀ ∧ b₀ ≠ a₁ ∧ a₁ ≠ a₀ ∧ b₁ = a₀ ∧ a₂ = b₀ ∧ b₂ = a₁ := by
  have hsum : ∀ j : Fin 5,
      (∑ i : Fin 3, bond4Z ((![a₀, a₁, a₂] : Fin 3 → Fin 5) i) j) =
      (∑ i : Fin 3, bond4Z ((![b₀, b₁, b₂] : Fin 3 → Fin 5) i) j) := by
    intro j
    have hj := h j
    simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons]
    linarith
  have hcnt := bond4Z_sum_eq_implies_count_eq (k := 3) ![a₀, a₁, a₂] ![b₀, b₁, b₂] hsum
  have hmem_b : ∀ x : Fin 5, (x = a₀ ∨ x = a₁ ∨ x = a₂) → (x = b₀ ∨ x = b₁ ∨ x = b₂) := by
    intro x hx
    have hpos : 0 < (Finset.univ.filter (fun i : Fin 3 => (![b₀, b₁, b₂] : Fin 3 → Fin 5) i = x)).card := by
      rw [← hcnt x]
      rcases hx with rfl | rfl | rfl
      · exact Finset.card_pos.mpr ⟨(0 : Fin 3), by simp⟩
      · exact Finset.card_pos.mpr ⟨(1 : Fin 3), by simp⟩
      · exact Finset.card_pos.mpr ⟨(2 : Fin 3), by simp⟩
    obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
    have heq : (![b₀, b₁, b₂] : Fin 3 → Fin 5) i = x := (Finset.mem_filter.mp hi).2
    fin_cases i
    · exact Or.inl heq.symm
    · exact Or.inr (Or.inl heq.symm)
    · exact Or.inr (Or.inr heq.symm)
  have hmem_a : ∀ x : Fin 5, (x = b₀ ∨ x = b₁ ∨ x = b₂) → (x = a₀ ∨ x = a₁ ∨ x = a₂) := by
    intro x hx
    have hpos : 0 < (Finset.univ.filter (fun i : Fin 3 => (![a₀, a₁, a₂] : Fin 3 → Fin 5) i = x)).card := by
      rw [hcnt x]
      rcases hx with rfl | rfl | rfl
      · exact Finset.card_pos.mpr ⟨(0 : Fin 3), by simp⟩
      · exact Finset.card_pos.mpr ⟨(1 : Fin 3), by simp⟩
      · exact Finset.card_pos.mpr ⟨(2 : Fin 3), by simp⟩
    obtain ⟨i, hi⟩ := Finset.card_pos.mp hpos
    have heq : (![a₀, a₁, a₂] : Fin 3 → Fin 5) i = x := (Finset.mem_filter.mp hi).2
    fin_cases i
    · exact Or.inl heq.symm
    · exact Or.inr (Or.inl heq.symm)
    · exact Or.inr (Or.inr heq.symm)
  have hb1 : b₁ = a₀ := by
    rcases hmem_b a₀ (Or.inl rfl) with heq | heq | heq
    · exact absurd heq h0
    · exact heq.symm
    · exact absurd heq.symm h5
  have ha2 : a₂ = b₀ := by
    rcases hmem_a b₀ (Or.inl rfl) with heq | heq | heq
    · exact absurd heq.symm h0
    · exact absurd heq h1
    · exact heq.symm
  have hb2 : b₂ = a₁ := by
    rcases hmem_b a₁ (Or.inr (Or.inl rfl)) with heq | heq | heq
    · exact absurd heq.symm h1
    · exact absurd heq h2
    · exact heq.symm
  have ha1a0 : a₁ ≠ a₀ := by rw [← hb1]; exact h2
  exact ⟨h0, h1, ha1a0, hb1, ha2, hb2⟩

/-- The 6 visited lattice sites (in the zero-sum lattice `ℤ⁵`) of the `4-diamond` chair hexagon
`+δ₄(a) − δ₄(b) + δ₄(c) − δ₄(a) + δ₄(b) − δ₄(c)` starting at `0`. -/
def chairHex4VertexZ (a b c : Fin 5) : Fin 6 → Fin 5 → ℤ
  | 0 => fun _ => 0
  | 1 => fun j => bond4Z a j
  | 2 => fun j => bond4Z a j - bond4Z b j
  | 3 => fun j => bond4Z a j - bond4Z b j + bond4Z c j
  | 4 => fun j => bond4Z c j - bond4Z b j
  | 5 => fun j => bond4Z c j

/-- All `60` oriented chair-hexagon triples `(a, b, c) ∈ (Fin 5)³` (`5 × 4 × 3 = 60`). -/
def orientedChairHex4 : Finset (Fin 5 × Fin 5 × Fin 5) :=
  Finset.univ.filter fun t => t.1 ≠ t.2.1 ∧ t.2.1 ≠ t.2.2 ∧ t.2.2 ≠ t.1

/-- Canonical `30` unoriented chair-hexagon triples `(a, b, c)` incident to `0` with `a < c`
(`C(5, 2) × 3 = 10 × 3 = 30`). -/
def unorientedChairHex4 : Finset (Fin 5 × Fin 5 × Fin 5) :=
  Finset.univ.filter fun t => t.1 < t.2.2 ∧ t.2.1 ≠ t.1 ∧ t.2.1 ≠ t.2.2

/-- Canonical unoriented chair hexagons on `4-diamond` sharing a fixed incident bond `a : Fin 5`
(`4 × 3 = 12`). -/
def chairHex4ThroughBond (a : Fin 5) : Finset (Fin 5 × Fin 5 × Fin 5) :=
  unorientedChairHex4.filter fun t => t.1 = a ∨ t.2.2 = a

/-- The 6-vertex set (in `ℤ⁵`) visited by the `4-diamond` chair hexagon `(a, b, c)`. -/
def chairHex4VertexSet (t : Fin 5 × Fin 5 × Fin 5) : Finset (Fin 5 → ℤ) :=
  Finset.univ.image (chairHex4VertexZ t.1 t.2.1 t.2.2)

/-- Reversing traversal orientation `(a, b, c) ↦ (c, b, a)` visits the exact same 6-vertex set. -/
theorem chairHex4_reversal_same_vertex_set (a b c : Fin 5) :
    chairHex4VertexSet (a, b, c) = chairHex4VertexSet (c, b, a) := by
  ext v
  simp only [chairHex4VertexSet, Finset.mem_image, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨k, rfl⟩
    fin_cases k
    · exact ⟨0, rfl⟩
    · exact ⟨5, rfl⟩
    · exact ⟨4, rfl⟩
    · exact ⟨3, by funext j; simp [chairHex4VertexZ]; ring⟩
    · exact ⟨2, rfl⟩
    · exact ⟨1, rfl⟩
  · rintro ⟨k, rfl⟩
    fin_cases k
    · exact ⟨0, rfl⟩
    · exact ⟨5, rfl⟩
    · exact ⟨4, rfl⟩
    · exact ⟨3, by funext j; simp [chairHex4VertexZ]; ring⟩
    · exact ⟨2, rfl⟩
    · exact ⟨1, rfl⟩

/-- Exact squared Euclidean norms of the 6 vertices of a `4-diamond` chair hexagon:
`0` (`k=0`), `20` (`k=1,5`), `50` (`k=2,4`), and `70` (`k=3`). -/
lemma chairHex4VertexZ_normSq {a b c : Fin 5} (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a)
    (k : Fin 6) :
    (∑ j : Fin 5, chairHex4VertexZ a b c k j ^ 2) =
      match k with
      | 0 => 0
      | 1 => 20
      | 2 => 50
      | 3 => 70
      | 4 => 50
      | 5 => 20 := by
  have hdd : ∀ u : Fin 5, (∑ j : Fin 5, bond4Z u j * bond4Z u j) = 20 := fun u => by
    simpa using bond4Z_dot_indicator u u
  have hdo : ∀ u v : Fin 5, u ≠ v → (∑ j : Fin 5, bond4Z u j * bond4Z v j) = -5 := fun u v huv => by
    simpa [huv] using bond4Z_dot_indicator u v
  fin_cases k
  · simp [chairHex4VertexZ]
  · simp only [chairHex4VertexZ, sq]; exact hdd a
  · calc (∑ j : Fin 5, (bond4Z a j - bond4Z b j) ^ 2)
        = (∑ j : Fin 5, bond4Z a j * bond4Z a j) -
            2 * (∑ j : Fin 5, bond4Z a j * bond4Z b j) +
            (∑ j : Fin 5, bond4Z b j * bond4Z b j) := by
          simp_rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun j _ => by ring
      _ = 50 := by rw [hdd a, hdd b, hdo a b hab]; norm_num
  · calc (∑ j : Fin 5, (bond4Z a j - bond4Z b j + bond4Z c j) ^ 2)
        = (∑ j : Fin 5, bond4Z a j * bond4Z a j) +
            (∑ j : Fin 5, bond4Z b j * bond4Z b j) +
            (∑ j : Fin 5, bond4Z c j * bond4Z c j) -
            2 * (∑ j : Fin 5, bond4Z a j * bond4Z b j) +
            2 * (∑ j : Fin 5, bond4Z a j * bond4Z c j) -
            2 * (∑ j : Fin 5, bond4Z b j * bond4Z c j) := by
          simp only [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
          refine Finset.sum_congr rfl fun j _ => by ring
      _ = 70 := by rw [hdd a, hdd b, hdd c, hdo a b hab, hdo a c hca.symm, hdo b c hbc]; norm_num
  · calc (∑ j : Fin 5, (bond4Z c j - bond4Z b j) ^ 2)
        = (∑ j : Fin 5, bond4Z c j * bond4Z c j) -
            2 * (∑ j : Fin 5, bond4Z c j * bond4Z b j) +
            (∑ j : Fin 5, bond4Z b j * bond4Z b j) := by
          simp_rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun j _ => by ring
      _ = 50 := by rw [hdd c, hdd b, hdo c b hbc.symm]; norm_num
  · simp only [chairHex4VertexZ, sq]; exact hdd c

/-- All 6 visited lattice sites of a `4-diamond` chair hexagon `(a, b, c)` with pairwise distinct
bond directions are pairwise distinct (a simple 6-cycle in `ℤ⁵`). -/
theorem chairHex4VertexZ_injective {a b c : Fin 5}
    (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a) :
    Function.Injective (chairHex4VertexZ a b c) := by
  have hδinj : Function.Injective bond4Z := fun u v huv =>
    bond4Z_no_closed_walk_2 fun j => by rw [congrFun huv j, sub_self]
  intro i j hij
  have hns : (∑ m : Fin 5, chairHex4VertexZ a b c i m ^ 2) =
      (∑ m : Fin 5, chairHex4VertexZ a b c j m ^ 2) := by rw [hij]
  rw [chairHex4VertexZ_normSq hab hbc hca i, chairHex4VertexZ_normSq hab hbc hca j] at hns
  fin_cases i <;> fin_cases j <;> try rfl
  all_goals
    first
    | omega
    | (exfalso; apply hca; exact (hδinj hij).symm)
    | (exfalso; apply hca; exact hδinj hij)
    | (exfalso; apply hca; apply hδinj; funext m; have hm := congrFun hij m;
       simp [chairHex4VertexZ] at hm; linarith)

/-- **Exact `4-Diamond` (`z = 5`) Chair-Hexagon Combinatorics (`60 / 30 / 12`):**
- `orientedChairHex4.card = 60` (`5 × 4 × 3`);
- `unorientedChairHex4.card = 30` (`60 / 2`), with ALL `30` yielding pairwise distinct 6-vertex
  sets in `ℤ⁵`;
- `∀ a : Fin 5, (chairHex4ThroughBond a).card = 12` (`4 × 3`, matching `m = R₀(12 β m⁵)`). -/
theorem four_diamond_chair_hexagon_combinatorics :
    orientedChairHex4.card = 60 ∧
    unorientedChairHex4.card = 30 ∧
    (∀ a : Fin 5, (chairHex4ThroughBond a).card = 12) ∧
    (∀ t₁ ∈ unorientedChairHex4, ∀ t₂ ∈ unorientedChairHex4,
      chairHex4VertexSet t₁ = chairHex4VertexSet t₂ → t₁ = t₂) := by
  refine ⟨by decide, by decide, by decide, ?_⟩
  intro t₁ ht₁ t₂ ht₂ hset
  rcases t₁ with ⟨a₁, b₁, c₁⟩
  rcases t₂ with ⟨a₂, b₂, c₂⟩
  have h1 := (Finset.mem_filter.mp ht₁).2
  have h2 := (Finset.mem_filter.mp ht₂).2
  have hδinj : Function.Injective bond4Z := fun u v huv =>
    bond4Z_no_closed_walk_2 fun j => by rw [congrFun huv j, sub_self]
  have hnorm20 : ∀ (a b c : Fin 5), a ≠ b → b ≠ c → c ≠ a → ∀ k : Fin 6,
      (∑ j : Fin 5, chairHex4VertexZ a b c k j ^ 2) = 20 ↔ (k = 1 ∨ k = 5) := by
    intro a b c hab hbc hca k
    rw [chairHex4VertexZ_normSq hab hbc hca k]
    fin_cases k <;> decide
  have hnorm70 : ∀ (a b c : Fin 5), a ≠ b → b ≠ c → c ≠ a → ∀ k : Fin 6,
      (∑ j : Fin 5, chairHex4VertexZ a b c k j ^ 2) = 70 ↔ k = 3 := by
    intro a b c hab hbc hca k
    rw [chairHex4VertexZ_normSq hab hbc hca k]
    fin_cases k <;> decide
  have hmem_ac : ∀ x : Fin 5, (x = a₁ ∨ x = c₁) → (x = a₂ ∨ x = c₂) := by
    intro x hx
    have hv : bond4Z x ∈ chairHex4VertexSet (a₁, b₁, c₁) := by
      rw [chairHex4VertexSet, Finset.mem_image]
      rcases hx with rfl | rfl
      · exact ⟨1, Finset.mem_univ _, rfl⟩
      · exact ⟨5, Finset.mem_univ _, rfl⟩
    rw [hset, chairHex4VertexSet, Finset.mem_image] at hv
    obtain ⟨k, _, hk⟩ := hv
    have hns : (∑ j : Fin 5, chairHex4VertexZ a₂ b₂ c₂ k j ^ 2) = 20 := by
      have hsq : ∀ j, chairHex4VertexZ a₂ b₂ c₂ k j ^ 2 = bond4Z x j * bond4Z x j := by
        intro j; rw [congrFun hk j, sq]
      simp_rw [hsq]
      simpa using bond4Z_dot_indicator x x
    rcases (hnorm20 a₂ b₂ c₂ h2.2.1.symm h2.2.2 (ne_of_gt h2.1) k).mp hns with rfl | rfl
    · exact Or.inl (hδinj hk.symm)
    · exact Or.inr (hδinj hk.symm)
  have ha1 := hmem_ac a₁ (Or.inl rfl)
  have hc1 := hmem_ac c₁ (Or.inr rfl)
  have hac : a₁ = a₂ ∧ c₁ = c₂ := by
    rcases ha1 with rfl | rfl <;> rcases hc1 with hca | hcc
    · exact absurd hca (ne_of_gt h1.1)
    · exact ⟨rfl, hcc⟩
    · exact absurd (lt_trans h1.1 (by simpa [hca] using h2.1)) (lt_irrefl _)
    · exact absurd hcc (ne_of_gt h1.1)
  rcases hac with ⟨rfl, rfl⟩
  have hv3 : chairHex4VertexZ a₁ b₁ c₁ 3 ∈ chairHex4VertexSet (a₁, b₂, c₁) := by
    rw [← hset, chairHex4VertexSet, Finset.mem_image]
    exact ⟨3, Finset.mem_univ _, rfl⟩
  rw [chairHex4VertexSet, Finset.mem_image] at hv3
  obtain ⟨k, _, hk⟩ := hv3
  have hns70 : (∑ j : Fin 5, chairHex4VertexZ a₁ b₂ c₁ k j ^ 2) = 70 := by
    rw [hk]
    exact (hnorm70 a₁ b₁ c₁ h1.2.1.symm h1.2.2 (ne_of_gt h1.1) 3).mpr rfl
  have hk3 : k = 3 := (hnorm70 a₁ b₂ c₁ h2.2.1.symm h2.2.2 (ne_of_gt h2.1) k).mp hns70
  subst hk3
  have hb : b₁ = b₂ := by
    apply hδinj
    funext j
    have hj := congrFun hk j
    simp only [chairHex4VertexZ] at hj
    linarith
  subst hb
  rfl

/-! ### Site-Tracked Peierls Flux on `4-Diamond` (`κ¹..κ⁵` Vanishing & `60 → 30` `2 cos Φ` at `κ⁶`) -/

/-- Signed Peierls gauge flux along an `A`-rooted 2-step `4-diamond` walk `(a, b)` at A-site `x`. -/
def walkFlux2_4d (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ) (a b : Fin 5) : ℝ :=
  let x₁ : Fin 5 → ℤ := fun j => x j + bond4Z a j - bond4Z b j
  phase x a - phase x₁ b

/-- Signed Peierls gauge flux along an `A`-rooted 4-step `4-diamond` walk `(a₀, b₀, a₁, b₁)` at `x`. -/
def walkFlux4_4d (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ) (a₀ b₀ a₁ b₁ : Fin 5) : ℝ :=
  let x₁ : Fin 5 → ℤ := fun j => x j + bond4Z a₀ j - bond4Z b₀ j
  let x₂ : Fin 5 → ℤ := fun j => x₁ j + bond4Z a₁ j - bond4Z b₁ j
  phase x a₀ - phase x₁ b₀ + phase x₁ a₁ - phase x₂ b₁

/-- Signed Peierls gauge flux along an `A`-rooted 6-step `4-diamond` walk `(a₀, b₀, a₁, b₁, a₂, b₂)` at `x`. -/
def walkFlux6_4d (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ)
    (a₀ b₀ a₁ b₁ a₂ b₂ : Fin 5) : ℝ :=
  let x₁ : Fin 5 → ℤ := fun j => x j + bond4Z a₀ j - bond4Z b₀ j
  let x₂ : Fin 5 → ℤ := fun j => x₁ j + bond4Z a₁ j - bond4Z b₁ j
  let x₃ : Fin 5 → ℤ := fun j => x₂ j + bond4Z a₂ j - bond4Z b₂ j
  phase x a₀ - phase x₁ b₀ + phase x₁ a₁ - phase x₂ b₁ + phase x₂ a₂ - phase x₃ b₂

/-- Signed Peierls gauge flux around the `4-diamond` chair hexagon `(a, b, c, a, b, c)` at `x`. -/
def chairHex4Flux (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ) (a b c : Fin 5) : ℝ :=
  walkFlux6_4d phase x a b c a b c

/-- **Exact Length-2 Hopping Gauge Independence (`κ²`) on `4-Diamond`:**
every closed 2-walk has `a = b`, `walkFlux2_4d = 0`, and `exp(i · walkFlux2_4d) = 1`. -/
theorem closed_walk2_4d_flux_zero (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ)
    {a b : Fin 5} (hclosed : ∀ j : Fin 5, bond4Z a j - bond4Z b j = 0) :
    a = b ∧ walkFlux2_4d phase x a b = 0 ∧
    Complex.exp (Complex.I * (walkFlux2_4d phase x a b : ℂ)) = 1 := by
  have hab : a = b := bond4Z_no_closed_walk_2 hclosed
  subst hab
  have h0 : walkFlux2_4d phase x a a = 0 := by
    unfold walkFlux2_4d
    have hx : (fun j => x j + bond4Z a j - bond4Z a j) = x := by funext j; ring
    rw [hx, sub_self]
  exact ⟨rfl, h0, by simp [h0]⟩

/-- **Exact Length-4 Hopping Gauge Independence (`κ⁴`) on `4-Diamond`:**
every closed 4-walk has `walkFlux4_4d = 0` and `exp(i · walkFlux4_4d) = 1` for EVERY `phase`. -/
theorem closed_walk4_4d_flux_zero (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ)
    {a₀ b₀ a₁ b₁ : Fin 5}
    (hclosed : ∀ j : Fin 5, bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j = 0) :
    ((a₀ = b₀ ∧ a₁ = b₁) ∨ (a₀ = b₁ ∧ a₁ = b₀)) ∧
    walkFlux4_4d phase x a₀ b₀ a₁ b₁ = 0 ∧
    Complex.exp (Complex.I * (walkFlux4_4d phase x a₀ b₀ a₁ b₁ : ℂ)) = 1 := by
  have hdich := bond4Z_closed_walk_4_dichotomy hclosed
  have hflux : walkFlux4_4d phase x a₀ b₀ a₁ b₁ = 0 := by
    rcases hdich with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · unfold walkFlux4_4d; dsimp only
      have hx1 : (fun j => x j + bond4Z a₀ j - bond4Z a₀ j) = x := by funext j; ring
      have hx2 : (fun j => x j + bond4Z a₀ j - bond4Z a₀ j + bond4Z a₁ j - bond4Z a₁ j) = x := by
        funext j; ring
      rw [hx1, hx2]; ring
    · unfold walkFlux4_4d; dsimp only
      have hx2 : (fun j => x j + bond4Z a₀ j - bond4Z a₁ j + bond4Z a₁ j - bond4Z a₀ j) = x := by
        funext j; ring
      rw [hx2]; ring
  exact ⟨hdich, hflux, by simp [hflux]⟩

/-- **Every backtracking closed 6-walk on `4-diamond` has identically zero Peierls flux.** -/
theorem backtracking_closed_walk6_4d_flux_zero (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ)
    {a₀ b₀ a₁ b₁ a₂ b₂ : Fin 5}
    (hclosed : ∀ j : Fin 5,
      bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j + bond4Z a₂ j - bond4Z b₂ j = 0)
    (hbt : a₀ = b₀ ∨ b₀ = a₁ ∨ a₁ = b₁ ∨ b₁ = a₂ ∨ a₂ = b₂ ∨ b₂ = a₀) :
    walkFlux6_4d phase x a₀ b₀ a₁ b₁ a₂ b₂ = 0 := by
  rcases hbt with rfl | rfl | rfl | rfl | rfl | rfl
  · have h4 := (closed_walk4_4d_flux_zero phase x (a₀ := a₁) (b₀ := b₁) (a₁ := a₂) (b₁ := b₂)
      (fun j => by linarith [hclosed j])).2.1
    unfold walkFlux6_4d; unfold walkFlux4_4d at h4; dsimp only at h4 ⊢
    have hx1 : (fun j => x j + bond4Z a₀ j - bond4Z a₀ j) = x := by funext j; ring
    have hx2 : (fun j => x j + bond4Z a₀ j - bond4Z a₀ j + bond4Z a₁ j - bond4Z b₁ j) =
        (fun j => x j + bond4Z a₁ j - bond4Z b₁ j) := by funext j; ring
    have hx3 : (fun j => x j + bond4Z a₀ j - bond4Z a₀ j + bond4Z a₁ j - bond4Z b₁ j +
        bond4Z a₂ j - bond4Z b₂ j) =
        (fun j => x j + bond4Z a₁ j - bond4Z b₁ j + bond4Z a₂ j - bond4Z b₂ j) := by funext j; ring
    rw [hx1, hx2, hx3]; linarith
  · have h4 := (closed_walk4_4d_flux_zero phase x (a₀ := a₀) (b₀ := b₁) (a₁ := a₂) (b₁ := b₂)
      (fun j => by linarith [hclosed j])).2.1
    unfold walkFlux6_4d; unfold walkFlux4_4d at h4; dsimp only at h4 ⊢
    have hx2 : (fun j => x j + bond4Z a₀ j - bond4Z b₀ j + bond4Z b₀ j - bond4Z b₁ j) =
        (fun j => x j + bond4Z a₀ j - bond4Z b₁ j) := by funext j; ring
    have hx3 : (fun j => x j + bond4Z a₀ j - bond4Z b₀ j + bond4Z b₀ j - bond4Z b₁ j +
        bond4Z a₂ j - bond4Z b₂ j) =
        (fun j => x j + bond4Z a₀ j - bond4Z b₁ j + bond4Z a₂ j - bond4Z b₂ j) := by funext j; ring
    rw [hx2, hx3]; linarith
  · have h4 := (closed_walk4_4d_flux_zero phase x (a₀ := a₀) (b₀ := b₀) (a₁ := a₂) (b₁ := b₂)
      (fun j => by linarith [hclosed j])).2.1
    unfold walkFlux6_4d; unfold walkFlux4_4d at h4; dsimp only at h4 ⊢
    have hx2 : (fun j => x j + bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z a₁ j) =
        (fun j => x j + bond4Z a₀ j - bond4Z b₀ j) := by funext j; ring
    have hx3 : (fun j => x j + bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z a₁ j +
        bond4Z a₂ j - bond4Z b₂ j) =
        (fun j => x j + bond4Z a₀ j - bond4Z b₀ j + bond4Z a₂ j - bond4Z b₂ j) := by funext j; ring
    rw [hx2, hx3]; linarith
  · have h4 := (closed_walk4_4d_flux_zero phase x (a₀ := a₀) (b₀ := b₀) (a₁ := a₁) (b₁ := b₂)
      (fun j => by linarith [hclosed j])).2.1
    unfold walkFlux6_4d; unfold walkFlux4_4d at h4; dsimp only at h4 ⊢
    have hx3 : (fun j => ((x j + bond4Z a₀ j - bond4Z b₀ j) + bond4Z a₁ j - bond4Z b₁ j) +
        bond4Z b₁ j - bond4Z b₂ j) =
        (fun j => (x j + bond4Z a₀ j - bond4Z b₀ j) + bond4Z a₁ j - bond4Z b₂ j) := by funext j; ring
    rw [hx3]; linarith
  · have h4 := (closed_walk4_4d_flux_zero phase x (a₀ := a₀) (b₀ := b₀) (a₁ := a₁) (b₁ := b₁)
      (fun j => by linarith [hclosed j])).2.1
    unfold walkFlux6_4d; unfold walkFlux4_4d at h4; dsimp only at h4 ⊢
    have hx3 : (fun j => ((x j + bond4Z a₀ j - bond4Z b₀ j) + bond4Z a₁ j - bond4Z b₁ j) +
        bond4Z a₂ j - bond4Z a₂ j) =
        (fun j => (x j + bond4Z a₀ j - bond4Z b₀ j) + bond4Z a₁ j - bond4Z b₁ j) := by funext j; ring
    rw [hx3]; linarith
  · have h4d := bond4Z_closed_walk_4_dichotomy (a₀ := a₁) (b₀ := b₁) (a₁ := a₂) (b₁ := b₀)
      (fun j => by linarith [hclosed j])
    unfold walkFlux6_4d; dsimp only
    have hx3 : (fun j => ((x j + bond4Z b₂ j - bond4Z b₀ j) + bond4Z a₁ j - bond4Z b₁ j) +
        bond4Z a₂ j - bond4Z b₂ j) = x := by funext j; linarith [hclosed j]
    rw [hx3]
    rcases h4d with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · have hx2 : (fun j => (x j + bond4Z b₂ j - bond4Z a₂ j) + bond4Z a₁ j - bond4Z a₁ j) =
          (fun j => x j + bond4Z b₂ j - bond4Z a₂ j) := by funext j; ring
      rw [hx2]; ring
    · ring

/-- **Exact Orientation-Reversal Negation of `4-Diamond` Chair-Hexagon Flux:**
`chairHex4Flux phase x c b a = -chairHex4Flux phase x a b c`. -/
theorem chairHex4Flux_reverse (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ) (a b c : Fin 5) :
    chairHex4Flux phase x c b a = -chairHex4Flux phase x a b c := by
  unfold chairHex4Flux walkFlux6_4d; dsimp only
  have h2ab : (fun j => (x j + bond4Z a j - bond4Z b j) + bond4Z c j - bond4Z a j) =
      (fun j => x j + bond4Z c j - bond4Z b j) := by funext j; ring
  have h3ab : (fun j => ((x j + bond4Z a j - bond4Z b j) + bond4Z c j - bond4Z a j) +
      bond4Z b j - bond4Z c j) = x := by funext j; ring
  have h2cb : (fun j => (x j + bond4Z c j - bond4Z b j) + bond4Z a j - bond4Z c j) =
      (fun j => x j + bond4Z a j - bond4Z b j) := by funext j; ring
  have h3cb : (fun j => ((x j + bond4Z c j - bond4Z b j) + bond4Z a j - bond4Z c j) +
      bond4Z b j - bond4Z a j) = x := by funext j; ring
  rw [h2ab, h3ab, h2cb, h3cb]; ring

/-- **Strict Local `U(1)` Gauge Invariance of `4-Diamond` Chair-Hexagon Flux:**
under `phase'(y, d) = phase y d + χ_B(y + δ₄(d)) - χ_A(y)`, `chairHex4Flux` is strictly invariant. -/
theorem chairHex4Flux_gauge_invariant (phase : (Fin 5 → ℤ) → Fin 5 → ℝ)
    (χ_A χ_B : (Fin 5 → ℤ) → ℝ) (x : Fin 5 → ℤ) (a b c : Fin 5) :
    chairHex4Flux (fun y d => phase y d + χ_B (fun j => y j + bond4Z d j) - χ_A y) x a b c =
      chairHex4Flux phase x a b c := by
  unfold chairHex4Flux walkFlux6_4d; dsimp only
  have h2 : (fun j => (x j + bond4Z a j - bond4Z b j) + bond4Z c j - bond4Z a j) =
      (fun j => x j + bond4Z c j - bond4Z b j) := by funext j; ring
  have h3 : (fun j => ((x j + bond4Z a j - bond4Z b j) + bond4Z c j - bond4Z a j) +
      bond4Z b j - bond4Z c j) = x := by funext j; ring
  rw [h2, h3]
  have hb1 : (fun j => x j + bond4Z a j - bond4Z b j + bond4Z b j) =
      (fun j => x j + bond4Z a j) := by funext j; ring
  have hb2 : (fun j => x j + bond4Z a j - bond4Z b j + bond4Z c j - bond4Z a j + bond4Z a j) =
      (fun j => x j + bond4Z a j - bond4Z b j + bond4Z c j) := by funext j; ring
  have hb3 : (fun j => x j + bond4Z a j - bond4Z b j + bond4Z c j - bond4Z a j + bond4Z b j) =
      (fun j => x j + bond4Z c j) := by funext j; ring
  have hb4 : (fun j => x j + bond4Z a j - bond4Z b j + bond4Z c j - bond4Z a j + bond4Z b j -
      bond4Z c j + bond4Z c j) = (fun j => x j + bond4Z c j) := by funext j; ring
  rw [hb1, hb2, hb3, hb4]; ring

/-- Pairing `(a, b, c)` with `(c, b, a)` yields `2 cos(chairHex4Flux phase x a b c)`. -/
theorem chairHex4_pair_exp_eq_two_cos (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ)
    (a b c : Fin 5) :
    Complex.exp (Complex.I * (chairHex4Flux phase x a b c : ℂ)) +
      Complex.exp (Complex.I * (chairHex4Flux phase x c b a : ℂ)) =
      ((2 * Real.cos (chairHex4Flux phase x a b c) : ℝ) : ℂ) := by
  rw [chairHex4Flux_reverse phase x a b c, Complex.ofReal_neg]
  set θ : ℝ := chairHex4Flux phase x a b c
  have h1 : Complex.I * (θ : ℂ) = (θ : ℂ) * Complex.I := mul_comm _ _
  have h2 : Complex.I * (-(θ : ℂ)) = (-(θ : ℂ)) * Complex.I := mul_comm _ _
  rw [h1, h2, Complex.exp_mul_I, Complex.exp_mul_I, Complex.cos_neg, Complex.sin_neg]
  push_cast; ring

/-- **Exact `60 → 30` Oriented/Unoriented Chair-Hexagon Hopping Trace Identity at `κ⁶`:**
summing `exp(i · chairHex4Flux)` over all `60` oriented chair hexagons equals summing
`2 cos(chairHex4Flux)` over the `30` unoriented chair hexagons. -/
theorem oriented_chairHex4_sum_eq_two_cos (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ) :
    (∑ t ∈ orientedChairHex4,
      Complex.exp (Complex.I * (chairHex4Flux phase x t.1 t.2.1 t.2.2 : ℂ))) =
    ∑ t ∈ unorientedChairHex4,
      ((2 * Real.cos (chairHex4Flux phase x t.1 t.2.1 t.2.2) : ℝ) : ℂ) := by
  let rev : Fin 5 × Fin 5 × Fin 5 → Fin 5 × Fin 5 × Fin 5 := fun t => (t.2.2, t.2.1, t.1)
  have hrev_inj : Function.Injective rev := by
    rintro ⟨a₁, b₁, c₁⟩ ⟨a₂, b₂, c₂⟩ h
    simp only [rev, Prod.mk.injEq] at h
    rcases h with ⟨rfl, rfl, rfl⟩; rfl
  have hdisj : Disjoint unorientedChairHex4 (unorientedChairHex4.image rev) := by
    rw [Finset.disjoint_left]
    intro t ht1 ht2
    rw [Finset.mem_image] at ht2
    rcases ht2 with ⟨s, hs, rfl⟩
    exact (lt_asymm (Finset.mem_filter.mp hs).2.1) (Finset.mem_filter.mp ht1).2.1
  have hunion : orientedChairHex4 = unorientedChairHex4 ∪ unorientedChairHex4.image rev := by
    ext ⟨a, b, c⟩
    simp only [orientedChairHex4, unorientedChairHex4, Finset.mem_union, Finset.mem_filter,
      Finset.mem_univ, true_and, Finset.mem_image]
    constructor
    · rintro ⟨hab, hbc, hca⟩
      rcases lt_or_gt_of_ne hca.symm with hlt | hgt
      · exact Or.inl ⟨hlt, hab.symm, hbc⟩
      · exact Or.inr ⟨(c, b, a), ⟨hgt, hbc, hab.symm⟩, rfl⟩
    · rintro (⟨hlt, hba, hbc⟩ | ⟨⟨a', b', c'⟩, ⟨hlt, hba', hbc'⟩, hEq⟩)
      · exact ⟨hba.symm, hbc, ne_of_gt hlt⟩
      · simp only [rev, Prod.mk.injEq] at hEq
        rcases hEq with ⟨rfl, rfl, rfl⟩
        exact ⟨hbc'.symm, hba', ne_of_lt hlt⟩
  rw [hunion, Finset.sum_union hdisj, Finset.sum_image (fun _ _ _ _ h => hrev_inj h),
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun t _ => ?_
  simpa only [rev] using chairHex4_pair_exp_eq_two_cos phase x t.1 t.2.1 t.2.2

/-- Uniform-field Landau-gauge Peierls phase `A(x, a) = B · (x₀ + δ₄(a)₀ / 2) · δ₄(a)₁` on `4-diamond`. -/
noncomputable def landauPhase4 (B : ℝ) (x : Fin 5 → ℤ) (a : Fin 5) : ℝ :=
  B * ((x 0 : ℝ) + (bond4Z a 0 : ℝ) / 2) * (bond4Z a 1 : ℝ)

/-- **Explicit Non-Vacuity Landau-Gauge Witness on `4-Diamond` at `κ⁶`:**
for EVERY `B : ℝ` and EVERY base A-site `x`, the canonical unoriented chair hexagon
`(0, 2, 1) ∈ unorientedChairHex4` encloses exact projected area `25`, giving
`chairHex4Flux (landauPhase4 B) x 0 2 1 = 25 * B`. At `B = π / 25`, `Φ = π ≠ 0` and `cos Φ = -1 < 1`. -/
theorem landau4_chairHex4Flux_witness :
    ((0, 2, 1) ∈ unorientedChairHex4) ∧
    (∀ (B : ℝ) (x : Fin 5 → ℤ), chairHex4Flux (landauPhase4 B) x 0 2 1 = 25 * B) ∧
    chairHex4Flux (landauPhase4 (Real.pi / 25)) (fun _ => 0) 0 2 1 = Real.pi ∧
    chairHex4Flux (landauPhase4 (Real.pi / 25)) (fun _ => 0) 0 2 1 ≠ 0 ∧
    Real.cos (chairHex4Flux (landauPhase4 (Real.pi / 25)) (fun _ => 0) 0 2 1) = -1 ∧
    Real.cos (chairHex4Flux (landauPhase4 (Real.pi / 25)) (fun _ => 0) 0 2 1) < 1 := by
  have hgen : ∀ (B : ℝ) (x : Fin 5 → ℤ), chairHex4Flux (landauPhase4 B) x 0 2 1 = 25 * B := by
    intro B x
    unfold chairHex4Flux walkFlux6_4d landauPhase4 bond4Z
    simp only [Fin.isValue, ite_true, Fin.reduceEq, ite_false]
    push_cast
    ring
  have hpi : chairHex4Flux (landauPhase4 (Real.pi / 25)) (fun _ => 0) 0 2 1 = Real.pi := by
    rw [hgen]; ring
  refine ⟨by decide, hgen, hpi, ?_, ?_, ?_⟩
  · rw [hpi]; exact Real.pi_ne_zero
  · rw [hpi, Real.cos_pi]
  · rw [hpi, Real.cos_pi]; norm_num

/-- **Headline Theorem 2 (Part 2 — Exact `4-Diamond` Girth-6 `60 / 30 / 12` Chair-Hexagon & `κ¹..κ⁵` Gauge Independence):** -/
theorem four_diamond_girth6_chair_hexagon_and_hopping_expansion :
    -- Exact dot-product indicator & odd-walk exclusion (general 2m+1 & lengths 1, 3, 5)
    ((∀ u x : Fin 5, (∑ j : Fin 5, bond4Z u j * bond4Z x j) = (if u = x then (25 : ℤ) else 0) - 5) ∧
     (∀ {m : ℕ} (a : Fin (m + 1) → Fin 5) (b : Fin m → Fin 5),
       ¬ (∀ j : Fin 5, (∑ i : Fin (m + 1), bond4Z (a i) j) - (∑ i : Fin m, bond4Z (b i) j) = 0)) ∧
     (∀ a : Fin 5, ¬ (∀ j : Fin 5, bond4Z a j = 0)) ∧
     (∀ a b c : Fin 5, ¬ (∀ j : Fin 5, bond4Z a j - bond4Z b j + bond4Z c j = 0)) ∧
     (∀ a b c d e : Fin 5, ¬ (∀ j : Fin 5,
       bond4Z a j - bond4Z b j + bond4Z c j - bond4Z d j + bond4Z e j = 0))) ∧
    -- Exact girth = 6 & combinatorics 60 / 30 / 12 with pairwise distinct 6-vertex sets
    (¬ ∃ a₀ b₀ a₁ b₁ : Fin 5,
      (∀ j : Fin 5, bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j = 0) ∧
      a₀ ≠ b₀ ∧ b₀ ≠ a₁ ∧ a₁ ≠ b₁ ∧ b₁ ≠ a₀) ∧
    (orientedChairHex4.card = 60 ∧
     unorientedChairHex4.card = 30 ∧
     (∀ a : Fin 5, (chairHex4ThroughBond a).card = 12) ∧
     (∀ t ∈ unorientedChairHex4, Function.Injective (chairHex4VertexZ t.1 t.2.1 t.2.2)) ∧
     (∀ t₁ ∈ unorientedChairHex4, ∀ t₂ ∈ unorientedChairHex4,
       chairHex4VertexSet t₁ = chairHex4VertexSet t₂ → t₁ = t₂)) ∧
    -- Exact κ² and κ⁴ Peierls flux vanishing for EVERY gauge field
    (∀ (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ) (a b : Fin 5),
      (∀ j : Fin 5, bond4Z a j - bond4Z b j = 0) →
      a = b ∧ walkFlux2_4d phase x a b = 0 ∧
      Complex.exp (Complex.I * (walkFlux2_4d phase x a b : ℂ)) = 1) ∧
    (∀ (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ) (a₀ b₀ a₁ b₁ : Fin 5),
      (∀ j : Fin 5, bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j = 0) →
      ((a₀ = b₀ ∧ a₁ = b₁) ∨ (a₀ = b₁ ∧ a₁ = b₀)) ∧
      walkFlux4_4d phase x a₀ b₀ a₁ b₁ = 0 ∧
      Complex.exp (Complex.I * (walkFlux4_4d phase x a₀ b₀ a₁ b₁ : ℂ)) = 1) ∧
    -- Exact κ⁶ backtracking vanishing, chair-hexagon classification, reversal, gauge invariance, 60→30 pairing & witness
    (∀ (phase : (Fin 5 → ℤ) → Fin 5 → ℝ) (x : Fin 5 → ℤ),
      (∀ {a₀ b₀ a₁ b₁ a₂ b₂ : Fin 5},
        (∀ j : Fin 5, bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j + bond4Z a₂ j - bond4Z b₂ j = 0) →
        (a₀ = b₀ ∨ b₀ = a₁ ∨ a₁ = b₁ ∨ b₁ = a₂ ∨ a₂ = b₂ ∨ b₂ = a₀) →
        walkFlux6_4d phase x a₀ b₀ a₁ b₁ a₂ b₂ = 0) ∧
      (∀ {a₀ b₀ a₁ b₁ a₂ b₂ : Fin 5},
        (∀ j : Fin 5, bond4Z a₀ j - bond4Z b₀ j + bond4Z a₁ j - bond4Z b₁ j + bond4Z a₂ j - bond4Z b₂ j = 0) →
        a₀ ≠ b₀ → b₀ ≠ a₁ → a₁ ≠ b₁ → b₂ ≠ a₀ →
        a₀ ≠ b₀ ∧ b₀ ≠ a₁ ∧ a₁ ≠ a₀ ∧ b₁ = a₀ ∧ a₂ = b₀ ∧ b₂ = a₁ ∧
        walkFlux6_4d phase x a₀ b₀ a₁ b₁ a₂ b₂ = chairHex4Flux phase x a₀ b₀ a₁) ∧
      (∀ a b c : Fin 5, chairHex4Flux phase x c b a = -chairHex4Flux phase x a b c) ∧
      (∀ (χ_A χ_B : (Fin 5 → ℤ) → ℝ) (a b c : Fin 5),
        chairHex4Flux (fun y d => phase y d + χ_B (fun j => y j + bond4Z d j) - χ_A y) x a b c =
          chairHex4Flux phase x a b c) ∧
      ((∑ t ∈ orientedChairHex4,
          Complex.exp (Complex.I * (chairHex4Flux phase x t.1 t.2.1 t.2.2 : ℂ))) =
        ∑ t ∈ unorientedChairHex4,
          ((2 * Real.cos (chairHex4Flux phase x t.1 t.2.1 t.2.2) : ℝ) : ℂ))) ∧
    (((0, 2, 1) ∈ unorientedChairHex4) ∧
     (∀ (B : ℝ) (x : Fin 5 → ℤ), chairHex4Flux (landauPhase4 B) x 0 2 1 = 25 * B) ∧
     chairHex4Flux (landauPhase4 (Real.pi / 25)) (fun _ => 0) 0 2 1 ≠ 0 ∧
     Real.cos (chairHex4Flux (landauPhase4 (Real.pi / 25)) (fun _ => 0) 0 2 1) < 1) := by
  refine ⟨⟨bond4Z_dot_indicator, fun a b => bond4Z_no_closed_walk_odd_general a b,
      bond4Z_no_closed_walk_1_3_5.1, bond4Z_no_closed_walk_1_3_5.2.1,
      bond4Z_no_closed_walk_1_3_5.2.2⟩,
    bond4Z_no_nonbacktracking_walk_4,
    ⟨four_diamond_chair_hexagon_combinatorics.1,
     four_diamond_chair_hexagon_combinatorics.2.1,
     four_diamond_chair_hexagon_combinatorics.2.2.1,
     fun t ht => by
       have h := (Finset.mem_filter.mp ht).2
       exact chairHex4VertexZ_injective h.2.1.symm h.2.2 (ne_of_gt h.1),
     four_diamond_chair_hexagon_combinatorics.2.2.2⟩,
    fun phase x _ _ h => closed_walk2_4d_flux_zero phase x h,
    fun phase x _ _ _ _ h => closed_walk4_4d_flux_zero phase x h,
    fun phase x => ⟨fun h hbt => backtracking_closed_walk6_4d_flux_zero phase x h hbt,
      ?_, chairHex4Flux_reverse phase x,
      fun χ_A χ_B a b c => chairHex4Flux_gauge_invariant phase χ_A χ_B x a b c,
      oriented_chairHex4_sum_eq_two_cos phase x⟩,
    ⟨landau4_chairHex4Flux_witness.1, landau4_chairHex4Flux_witness.2.1,
     landau4_chairHex4Flux_witness.2.2.2.1, landau4_chairHex4Flux_witness.2.2.2.2.2⟩⟩
  intro a₀ b₀ a₁ b₁ a₂ b₂ hcl h0 h1 h2 h5
  rcases bond4Z_closed_walk_6_classification hcl h0 h1 h2 h5 with ⟨hab, hbc, hca, rfl, rfl, rfl⟩
  exact ⟨hab, hbc, hca, rfl, rfl, rfl, rfl⟩

end FourDiamondGirth6HoppingExpansion

/-! ## Part 3 — Exact `A₄ = SU(5)` Root Decomposition, Hypercharge Centralizer `= su(3)_c ⊕ su(2)_L ⊕ u(1)_Y` & `sin²θ_W = 3 / 8` -/

section Su5RootsCentralizerAndWeinbergAngle

/-- Compact real Lie algebra `su(5) ⊂ M₅(ℂ)` (`Xᴴ = -X ∧ trace X = 0`). -/
def IsInSU5 (X : Matrix (Fin 5) (Fin 5) ℂ) : Prop :=
  Xᴴ = -X ∧ Matrix.trace X = 0

/-- Diagonal hypercharge entries `y5Diag = ![-1/3, -1/3, -1/3, 1/2, 1/2]`. -/
noncomputable def y5Diag : Fin 5 → ℂ := ![-(1 / 3 : ℂ), -(1 / 3), -(1 / 3), 1 / 2, 1 / 2]

/-- Canonical `5 × 5` traceless `SU(5)` hypercharge generator `Y = diag(-1/3, -1/3, -1/3, 1/2, 1/2)`. -/
noncomputable def genY5 : Matrix (Fin 5) (Fin 5) ℂ := Matrix.diagonal y5Diag

/-- Canonical `5 × 5` weak isospin generator `T₃ = diag(0, 0, 0, 1/2, -1/2) ∈ sl(5, ℂ)`. -/
noncomputable def genT3 : Matrix (Fin 5) (Fin 5) ℂ :=
  Matrix.diagonal ![0, 0, 0, (1 / 2 : ℂ), -(1 / 2)]

/-- Elementary `A₄ = SU(5)` root matrix `E_{ij}` (`i ≠ j`) with `1` at `(i, j)` and `0` elsewhere. -/
def rootMatrix5 (i j : Fin 5) : Matrix (Fin 5) (Fin 5) ℂ :=
  Matrix.of fun r c => if r = i ∧ c = j then 1 else 0

/-- Canonical `5 × 5` weak isospin generators `T₁, T₂` in the lower-right `2 × 2` block of `SU(5)`. -/
noncomputable def weakT1 : Matrix (Fin 5) (Fin 5) ℂ :=
  (1 / 2 : ℂ) • (rootMatrix5 3 4 + rootMatrix5 4 3)

noncomputable def weakT2 : Matrix (Fin 5) (Fin 5) ℂ :=
  (-(Complex.I / 2)) • rootMatrix5 3 4 + (Complex.I / 2) • rootMatrix5 4 3

/-- Electric charge generator `Q = T₃ + Y = diag(-1/3, -1/3, -1/3, 1, 0)` on the `5` of `SU(5)`. -/
noncomputable def genQ5 : Matrix (Fin 5) (Fin 5) ℂ := genT3 + genY5

/-- All `20` ordered root pairs `(i, j)` (`i ≠ j`) of `A₄ = SU(5)`. -/
def a4Roots : Finset (Fin 5 × Fin 5) :=
  Finset.univ.filter fun p => p.1 ≠ p.2

/-- The `6` color roots of `su(3)_c` (`i, j ∈ {0, 1, 2}`, `i ≠ j`). -/
def colorRoots5 : Finset (Fin 5 × Fin 5) :=
  a4Roots.filter fun p => p.1.1 < 3 ∧ p.2.1 < 3

/-- The `2` weak roots of `su(2)_L` (`i, j ∈ {3, 4}`, `i ≠ j`). -/
def weakRoots5 : Finset (Fin 5 × Fin 5) :=
  a4Roots.filter fun p => 3 ≤ p.1.1 ∧ 3 ≤ p.2.1

/-- The `12` leptoquark `X, Y` roots bridging color `{0, 1, 2}` and weak `{3, 4}`. -/
def leptoquarkRoots5 : Finset (Fin 5 × Fin 5) :=
  a4Roots.filter fun p => (p.1.1 < 3 ∧ 3 ≤ p.2.1) ∨ (3 ≤ p.1.1 ∧ p.2.1 < 3)

/-- Exact commutator eigenvalue formula `[genY5, E_{ij}] = (y5Diag i - y5Diag j) • E_{ij}`. -/
theorem ad_genY5_rootMatrix5 (i j : Fin 5) :
    genY5 * rootMatrix5 i j - rootMatrix5 i j * genY5 =
      (y5Diag i - y5Diag j) • rootMatrix5 i j := by
  ext r c
  simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, genY5, Matrix.diagonal_mul,
    Matrix.mul_diagonal, rootMatrix5, Matrix.of_apply]
  by_cases h : r = i ∧ c = j
  · rcases h with ⟨rfl, rfl⟩; simp
  · simp [h]

/-- **Exact `A₄ = SU(5)` Root Decomposition under `ad_{genY5}` (`20 = 6 + 2 + 12`):**
- `6` color roots (`su(3)_c`): exact hypercharge eigenvalue `0`;
- `2` weak roots (`su(2)_L`): exact hypercharge eigenvalue `0`;
- `12` leptoquark `X, Y` roots with exact hypercharge eigenvalues `-5/6` (`p.1 < 3 ≤ p.2`) and `+5/6` (`3 ≤ p.1` and `p.2 < 3`);
- Pairwise disjoint partition `a4Roots = colorRoots5 ∪ weakRoots5 ∪ leptoquarkRoots5`, and every
  root matrix `E_{ij}` (`i ≠ j`) is traceless (`∈ sl(5, ℂ)`). -/
theorem a4_root_hypercharge_decomposition :
    (a4Roots.card = 20 ∧ colorRoots5.card = 6 ∧ weakRoots5.card = 2 ∧ leptoquarkRoots5.card = 12) ∧
    (Disjoint colorRoots5 weakRoots5 ∧ Disjoint colorRoots5 leptoquarkRoots5 ∧
      Disjoint weakRoots5 leptoquarkRoots5 ∧
      a4Roots = colorRoots5 ∪ weakRoots5 ∪ leptoquarkRoots5) ∧
    (∀ p ∈ a4Roots, Matrix.trace (rootMatrix5 p.1 p.2) = 0) ∧
    (∀ p ∈ colorRoots5, genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 = 0) ∧
    (∀ p ∈ weakRoots5, genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 = 0) ∧
    (∀ p ∈ leptoquarkRoots5,
      (p.1.1 < 3 ∧ 3 ≤ p.2.1 →
        genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 =
          (-(5 / 6 : ℂ)) • rootMatrix5 p.1 p.2) ∧
      (3 ≤ p.1.1 ∧ p.2.1 < 3 →
        genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 =
          (5 / 6 : ℂ) • rootMatrix5 p.1 p.2)) := by
  have htr : ∀ p ∈ a4Roots, Matrix.trace (rootMatrix5 p.1 p.2) = 0 := by
    intro p hp
    have hne : p.1 ≠ p.2 := (Finset.mem_filter.mp hp).2
    simp only [Matrix.trace, Matrix.diag_apply, rootMatrix5, Matrix.of_apply]
    refine Finset.sum_eq_zero fun r _ => ?_
    have hfalse : ¬ (r = p.1 ∧ r = p.2) := fun ⟨h1, h2⟩ => hne (h1.symm.trans h2)
    simp [hfalse]
  have hcol : ∀ p ∈ colorRoots5, genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 = 0 := by
    rintro ⟨i, j⟩ hp
    rw [ad_genY5_rootMatrix5]
    have hmem := (Finset.mem_filter.mp hp).2
    have h0 : y5Diag i - y5Diag j = 0 := by
      fin_cases i <;> fin_cases j <;> simp_all [y5Diag]
    rw [h0, zero_smul]
  have hwk : ∀ p ∈ weakRoots5, genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 = 0 := by
    rintro ⟨i, j⟩ hp
    rw [ad_genY5_rootMatrix5]
    have hmem := (Finset.mem_filter.mp hp).2
    have h0 : y5Diag i - y5Diag j = 0 := by
      fin_cases i <;> fin_cases j <;> simp_all [y5Diag]
    rw [h0, zero_smul]
  have hxy : ∀ p ∈ leptoquarkRoots5,
      (p.1.1 < 3 ∧ 3 ≤ p.2.1 →
        genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 =
          (-(5 / 6 : ℂ)) • rootMatrix5 p.1 p.2) ∧
      (3 ≤ p.1.1 ∧ p.2.1 < 3 →
        genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 =
          (5 / 6 : ℂ) • rootMatrix5 p.1 p.2) := by
    rintro ⟨i, j⟩ _
    rw [ad_genY5_rootMatrix5]
    constructor
    · rintro ⟨hi, hj⟩
      congr 1
      fin_cases i <;> fin_cases j <;> simp_all [y5Diag] <;> norm_num
    · rintro ⟨hi, hj⟩
      congr 1
      fin_cases i <;> fin_cases j <;> simp_all [y5Diag] <;> norm_num
  exact ⟨⟨by decide, by decide, by decide, by decide⟩,
    ⟨by decide, by decide, by decide, by decide⟩, htr, hcol, hwk, hxy⟩

/-- Block-diagonal `(3 × 3) ⊕ (2 × 2)` predicate (all 12 leptoquark off-diagonal blocks vanish). -/
def IsBlockDiag32 (M : Matrix (Fin 5) (Fin 5) ℂ) : Prop :=
  ∀ i j : Fin 5, ((i.1 < 3 ∧ 3 ≤ j.1) ∨ (3 ≤ i.1 ∧ j.1 < 3)) → M i j = 0

/-- Traceless upper-left `3 × 3` color block `sl(3)_c ⊂ sl(5, ℂ)`. -/
def IsColorBlock5 (M : Matrix (Fin 5) (Fin 5) ℂ) : Prop :=
  (∀ i j : Fin 5, (3 ≤ i.1 ∨ 3 ≤ j.1) → M i j = 0) ∧ Matrix.trace M = 0

/-- Traceless lower-right `2 × 2` weak block `sl(2)_L ⊂ sl(5, ℂ)`. -/
def IsWeakBlock5 (M : Matrix (Fin 5) (Fin 5) ℂ) : Prop :=
  (∀ i j : Fin 5, (i.1 < 3 ∨ j.1 < 3) → M i j = 0) ∧ Matrix.trace M = 0

/-- `genY5` is traceless, Hermitian, and `i • genY5 ∈ su(5)`. -/
theorem genY5_properties :
    Matrix.trace genY5 = 0 ∧ genY5ᴴ = genY5 ∧ IsInSU5 (Complex.I • genY5) := by
  have htr : Matrix.trace genY5 = 0 := by
    simp [genY5, y5Diag, Matrix.trace, Fin.sum_univ_five]; norm_num
  have hherm : genY5ᴴ = genY5 := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [genY5, y5Diag, Matrix.conjTranspose_apply]
  have hsu5 : IsInSU5 (Complex.I • genY5) := by
    refine ⟨?_, ?_⟩
    · rw [Matrix.conjTranspose_smul, hherm]
      ext i j; simp
    · rw [Matrix.trace_smul, htr, smul_zero]
  exact ⟨htr, hherm, hsu5⟩

/-- **Exact Centralizer of `genY5` in `sl(5, ℂ)` (`= sl(3)_c ⊕ sl(2)_L ⊕ ℂ · Y`):**
for ANY traceless `M : Matrix (Fin 5) (Fin 5) ℂ`:
1. `M * genY5 = genY5 * M ↔ IsBlockDiag32 M` (exact vanishing of the 12 `X, Y` entries);
2. `M * genY5 = genY5 * M ↔ ∃ M3 M2 c, IsColorBlock5 M3 ∧ IsWeakBlock5 M2 ∧ M = M3 + M2 + c • genY5`;
3. The direct-sum decomposition `M = M3 + M2 + c • genY5` is **strictly unique**! -/
theorem genY5_centralizer_in_sl5_eq_sm_algebra :
    (∀ M : Matrix (Fin 5) (Fin 5) ℂ, M * genY5 = genY5 * M ↔ IsBlockDiag32 M) ∧
    (∀ M : Matrix (Fin 5) (Fin 5) ℂ, Matrix.trace M = 0 →
      (M * genY5 = genY5 * M ↔
        ∃ M3 M2 : Matrix (Fin 5) (Fin 5) ℂ, ∃ c : ℂ,
          IsColorBlock5 M3 ∧ IsWeakBlock5 M2 ∧ M = M3 + M2 + c • genY5)) ∧
    (∀ M3 M3' M2 M2' : Matrix (Fin 5) (Fin 5) ℂ, ∀ c c' : ℂ,
      IsColorBlock5 M3 → IsColorBlock5 M3' → IsWeakBlock5 M2 → IsWeakBlock5 M2' →
      M3 + M2 + c • genY5 = M3' + M2' + c' • genY5 →
      M3 = M3' ∧ M2 = M2' ∧ c = c') := by
  have hblk : ∀ M : Matrix (Fin 5) (Fin 5) ℂ, M * genY5 = genY5 * M ↔ IsBlockDiag32 M := by
    intro M
    constructor
    · intro hcomm i j hij
      have h := congrFun (congrFun hcomm i) j
      simp only [genY5, Matrix.mul_diagonal, Matrix.diagonal_mul] at h
      have hdiff : y5Diag j - y5Diag i ≠ 0 := by
        rcases hij with ⟨hi, hj⟩ | ⟨hi, hj⟩ <;>
          (fin_cases i <;> fin_cases j <;> simp_all [y5Diag] <;> norm_num)
      have hmul : M i j * (y5Diag j - y5Diag i) = 0 := by linear_combination h
      exact (mul_eq_zero.mp hmul).resolve_right hdiff
    · intro hdiag
      ext i j
      simp only [genY5, Matrix.mul_diagonal, Matrix.diagonal_mul]
      by_cases hi : i.1 < 3 <;> by_cases hj : j.1 < 3
      · have heq : y5Diag j = y5Diag i := by fin_cases i <;> fin_cases j <;> simp_all [y5Diag]
        rw [heq, mul_comm]
      · have h0 := hdiag i j (Or.inl ⟨hi, by omega⟩)
        simp [h0]
      · have h0 := hdiag i j (Or.inr ⟨by omega, hj⟩)
        simp [h0]
      · have heq : y5Diag j = y5Diag i := by fin_cases i <;> fin_cases j <;> simp_all [y5Diag]
        rw [heq, mul_comm]
  have hdecomp : ∀ M : Matrix (Fin 5) (Fin 5) ℂ, Matrix.trace M = 0 →
      (M * genY5 = genY5 * M ↔
        ∃ M3 M2 : Matrix (Fin 5) (Fin 5) ℂ, ∃ c : ℂ,
          IsColorBlock5 M3 ∧ IsWeakBlock5 M2 ∧ M = M3 + M2 + c • genY5) := by
    intro M htr
    rw [hblk M]
    constructor
    · intro hdiag
      let c : ℂ := M 3 3 + M 4 4
      let M3 : Matrix (Fin 5) (Fin 5) ℂ := Matrix.of fun i j =>
        if i.1 < 3 ∧ j.1 < 3 then M i j + (if i = j then c / 3 else 0) else 0
      let M2 : Matrix (Fin 5) (Fin 5) ℂ := Matrix.of fun i j =>
        if 3 ≤ i.1 ∧ 3 ≤ j.1 then M i j - (if i = j then c / 2 else 0) else 0
      have htrM : M 0 0 + M 1 1 + M 2 2 + M 3 3 + M 4 4 = 0 := by
        simpa [Matrix.trace, Fin.sum_univ_five] using htr
      have hM3 : IsColorBlock5 M3 := by
        refine ⟨fun i j hij => ?_, ?_⟩
        · simp only [M3, Matrix.of_apply]
          rw [if_neg (by omega)]
        · simp only [M3, Matrix.trace, Matrix.diag_apply, Matrix.of_apply, Fin.sum_univ_five]
          dsimp [c]; norm_num; linear_combination htrM
      have hM2 : IsWeakBlock5 M2 := by
        refine ⟨fun i j hij => ?_, ?_⟩
        · simp only [M2, Matrix.of_apply]
          rw [if_neg (by omega)]
        · simp only [M2, Matrix.trace, Matrix.diag_apply, Matrix.of_apply, Fin.sum_univ_five]
          dsimp [c]; norm_num; ring
      refine ⟨M3, M2, c, hM3, hM2, ?_⟩
      ext i j
      simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, M3, M2, Matrix.of_apply, genY5]
      by_cases hi : i.1 < 3 <;> by_cases hj : j.1 < 3
      · have hnot : ¬ (3 ≤ i.1 ∧ 3 ≤ j.1) := by omega
        rw [if_pos ⟨hi, hj⟩, if_neg hnot]
        by_cases hij : i = j
        · subst hij
          have hy : y5Diag i = -(1 / 3 : ℂ) := by fin_cases i <;> simp_all [y5Diag]
          simp [hy]; ring
        · simp [hij]
      · have h0 := hdiag i j (Or.inl ⟨hi, by omega⟩)
        have hne : i ≠ j := fun h => by omega
        rw [if_neg (by omega), if_neg (by omega), Matrix.diagonal_apply_ne _ hne, h0]
        ring
      · have h0 := hdiag i j (Or.inr ⟨by omega, hj⟩)
        have hne : i ≠ j := fun h => by omega
        rw [if_neg (by omega), if_neg (by omega), Matrix.diagonal_apply_ne _ hne, h0]
        ring
      · have hge : 3 ≤ i.1 ∧ 3 ≤ j.1 := ⟨by omega, by omega⟩
        rw [if_neg (by omega), if_pos hge]
        by_cases hij : i = j
        · subst hij
          have hy : y5Diag i = (1 / 2 : ℂ) := by fin_cases i <;> simp_all [y5Diag]
          simp [hy]; ring
        · simp [hij]
    · rintro ⟨M3, M2, c, h3, h2, rfl⟩ i j hij
      simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, genY5]
      rcases hij with ⟨hi, hj⟩ | ⟨hi, hj⟩
      · have hne : i ≠ j := fun h => by omega
        rw [h3.1 i j (Or.inr hj), h2.1 i j (Or.inl hi), Matrix.diagonal_apply_ne _ hne]
        ring
      · have hne : i ≠ j := fun h => by omega
        rw [h3.1 i j (Or.inl hi), h2.1 i j (Or.inr hj), Matrix.diagonal_apply_ne _ hne]
        ring
  have huniq : ∀ M3 M3' M2 M2' : Matrix (Fin 5) (Fin 5) ℂ, ∀ c c' : ℂ,
      IsColorBlock5 M3 → IsColorBlock5 M3' → IsWeakBlock5 M2 → IsWeakBlock5 M2' →
      M3 + M2 + c • genY5 = M3' + M2' + c' • genY5 →
      M3 = M3' ∧ M2 = M2' ∧ c = c' := by
    intro M3 M3' M2 M2' c c' h3 h3' h2 h2' hEq
    have htr3 : M3 0 0 + M3 1 1 + M3 2 2 = 0 := by
      have h := h3.2
      simp only [Matrix.trace, Matrix.diag_apply, Fin.sum_univ_five] at h
      rw [h3.1 3 3 (Or.inl (by decide)), h3.1 4 4 (Or.inl (by decide))] at h
      linear_combination h
    have htr3' : M3' 0 0 + M3' 1 1 + M3' 2 2 = 0 := by
      have h := h3'.2
      simp only [Matrix.trace, Matrix.diag_apply, Fin.sum_univ_five] at h
      rw [h3'.1 3 3 (Or.inl (by decide)), h3'.1 4 4 (Or.inl (by decide))] at h
      linear_combination h
    have he0 := congrFun (congrFun hEq 0) 0
    have he1 := congrFun (congrFun hEq 1) 1
    have he2 := congrFun (congrFun hEq 2) 2
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, genY5, y5Diag,
      Matrix.diagonal_apply_eq, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons, h2.1 0 0 (Or.inl (by decide)),
      h2.1 1 1 (Or.inl (by decide)), h2.1 2 2 (Or.inl (by decide)),
      h2'.1 0 0 (Or.inl (by decide)), h2'.1 1 1 (Or.inl (by decide)),
      h2'.1 2 2 (Or.inl (by decide)), add_zero] at he0 he1 he2
    have hcc : c = c' := by
      have hsum : (M3 0 0 + M3 1 1 + M3 2 2) - c = (M3' 0 0 + M3' 1 1 + M3' 2 2) - c' := by
        linear_combination he0 + he1 + he2
      rw [htr3, htr3'] at hsum
      linear_combination -hsum
    subst hcc
    have hM32 : M3 + M2 = M3' + M2' := add_right_cancel hEq
    have hM3 : M3 = M3' := by
      ext i j
      by_cases hij : 3 ≤ i.1 ∨ 3 ≤ j.1
      · rw [h3.1 i j hij, h3'.1 i j hij]
      · have hlt : i.1 < 3 ∨ j.1 < 3 := Or.inl (by omega)
        have h := congrFun (congrFun hM32 i) j
        simp only [Matrix.add_apply, h2.1 i j hlt, h2'.1 i j hlt, add_zero] at h
        exact h
    have hM2 : M2 = M2' := by
      ext i j
      by_cases hij : i.1 < 3 ∨ j.1 < 3
      · rw [h2.1 i j hij, h2'.1 i j hij]
      · have hge : 3 ≤ i.1 ∨ 3 ≤ j.1 := Or.inl (by omega)
        have h := congrFun (congrFun hM32 i) j
        simp only [Matrix.add_apply, h3.1 i j hge, h3'.1 i j hge, zero_add] at h
        exact h
    exact ⟨hM3, hM2, rfl⟩
  exact ⟨hblk, hdecomp, huniq⟩

/-- Explicit 12-element skew-Hermitian `ℝ`-basis of `su(3)_c ⊕ su(2)_L ⊕ u(1)_Y ⊂ su(5)`
(`0..7`: `su(3)_c`, `8..10`: `su(2)_L`, `11`: `u(1)_Y = i · genY5`). -/
noncomputable def smBasis5 : Fin 12 → Matrix (Fin 5) (Fin 5) ℂ
  | 0 => Matrix.diagonal ![Complex.I, -Complex.I, 0, 0, 0]
  | 1 => Matrix.diagonal ![0, Complex.I, -Complex.I, 0, 0]
  | 2 => rootMatrix5 0 1 - rootMatrix5 1 0
  | 3 => Complex.I • (rootMatrix5 0 1 + rootMatrix5 1 0)
  | 4 => rootMatrix5 0 2 - rootMatrix5 2 0
  | 5 => Complex.I • (rootMatrix5 0 2 + rootMatrix5 2 0)
  | 6 => rootMatrix5 1 2 - rootMatrix5 2 1
  | 7 => Complex.I • (rootMatrix5 1 2 + rootMatrix5 2 1)
  | 8 => Matrix.diagonal ![0, 0, 0, Complex.I, -Complex.I]
  | 9 => rootMatrix5 3 4 - rootMatrix5 4 3
  | 10 => Complex.I • (rootMatrix5 3 4 + rootMatrix5 4 3)
  | 11 => Complex.I • genY5

/-- Real Lie subalgebra `su(3)_c ⊕ su(2)_L ⊕ u(1)_Y` defined as the centralizer of `genY5` inside `su(5)`. -/
def su5CentralizerYSubmodule : Submodule ℝ (Matrix (Fin 5) (Fin 5) ℂ) where
  carrier := { M : Matrix (Fin 5) (Fin 5) ℂ | IsInSU5 M ∧ M * genY5 = genY5 * M }
  add_mem' := by
    rintro A B ⟨⟨hAh, hAt⟩, hAc⟩ ⟨⟨hBh, hBt⟩, hBc⟩
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · rw [Matrix.conjTranspose_add, hAh, hBh]; abel
    · rw [Matrix.trace_add, hAt, hBt, add_zero]
    · rw [add_mul, mul_add, hAc, hBc]
  zero_mem' := ⟨⟨by simp, by simp⟩, by simp⟩
  smul_mem' := by
    rintro r A ⟨⟨hAh, hAt⟩, hAc⟩
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · rw [Matrix.conjTranspose_smul, hAh, star_trivial, smul_neg]
    · rw [Matrix.trace_smul, hAt, smul_zero]
    · rw [Matrix.smul_mul, Matrix.mul_smul, hAc]

private lemma rootMatrix5_conjTranspose (i j : Fin 5) :
    (rootMatrix5 i j)ᴴ = rootMatrix5 j i := by
  ext r c
  simp only [Matrix.conjTranspose_apply, rootMatrix5, Matrix.of_apply]
  by_cases h : r = j ∧ c = i
  · rcases h with ⟨rfl, rfl⟩; simp
  · have h' : ¬ (c = i ∧ r = j) := fun ⟨hc, hr⟩ => h ⟨hr, hc⟩
    simp [h, h']

private lemma rootMatrix5_trace_of_ne {i j : Fin 5} (hne : i ≠ j) :
    Matrix.trace (rootMatrix5 i j) = 0 := by
  simp only [Matrix.trace, Matrix.diag_apply, rootMatrix5, Matrix.of_apply]
  refine Finset.sum_eq_zero fun r _ => ?_
  have h : ¬ (r = i ∧ r = j) := fun ⟨h1, h2⟩ => hne (h1.symm.trans h2)
  simp [h]

private lemma rootPair_skew_mem {i j : Fin 5} (hne : i ≠ j)
    (hsame : (i.1 < 3 ∧ j.1 < 3) ∨ (3 ≤ i.1 ∧ 3 ≤ j.1)) :
    (rootMatrix5 i j - rootMatrix5 j i) ∈ su5CentralizerYSubmodule ∧
    (Complex.I • (rootMatrix5 i j + rootMatrix5 j i)) ∈ su5CentralizerYSubmodule := by
  have hblk_ij : IsBlockDiag32 (rootMatrix5 i j) := by
    intro r c hrc
    simp only [rootMatrix5, Matrix.of_apply]
    have hnot : ¬ (r = i ∧ c = j) := by
      rintro ⟨rfl, rfl⟩; omega
    simp [hnot]
  have hblk_ji : IsBlockDiag32 (rootMatrix5 j i) := by
    intro r c hrc
    simp only [rootMatrix5, Matrix.of_apply]
    have hnot : ¬ (r = j ∧ c = i) := by
      rintro ⟨rfl, rfl⟩; omega
    simp [hnot]
  constructor
  · refine ⟨⟨?_, ?_⟩, ?_⟩
    · rw [Matrix.conjTranspose_sub, rootMatrix5_conjTranspose, rootMatrix5_conjTranspose]; abel
    · rw [Matrix.trace_sub, rootMatrix5_trace_of_ne hne, rootMatrix5_trace_of_ne hne.symm, sub_self]
    · rw [genY5_centralizer_in_sl5_eq_sm_algebra.1]
      intro r c hrc
      simp [hblk_ij r c hrc, hblk_ji r c hrc]
  · refine ⟨⟨?_, ?_⟩, ?_⟩
    · rw [Matrix.conjTranspose_smul, Matrix.conjTranspose_add, rootMatrix5_conjTranspose,
        rootMatrix5_conjTranspose]
      ext r c; simp [add_comm]; ring
    · rw [Matrix.trace_smul, Matrix.trace_add, rootMatrix5_trace_of_ne hne,
        rootMatrix5_trace_of_ne hne.symm, add_zero, smul_zero]
    · rw [genY5_centralizer_in_sl5_eq_sm_algebra.1]
      intro r c hrc
      simp [hblk_ij r c hrc, hblk_ji r c hrc]

private lemma sum_fin12 {α : Type*} [AddCommMonoid α] (f : Fin 12 → α) :
    (∑ k : Fin 12, f k) =
      f 0 + f 1 + f 2 + f 3 + f 4 + f 5 + f 6 + f 7 + f 8 + f 9 + f 10 + f 11 := by
  simp [Fin.sum_univ_succ, add_assoc]

private lemma rootMatrix5_mul (a b c d : Fin 5) :
    rootMatrix5 a b * rootMatrix5 c d = if b = c then rootMatrix5 a d else 0 := by
  ext r s
  simp only [Matrix.mul_apply, rootMatrix5, Matrix.of_apply]
  by_cases hbc : b = c
  · subst hbc
    rw [if_pos rfl]
    simp only [Matrix.of_apply]
    have hrewrite : ∀ k : Fin 5, (if r = a ∧ k = b then (1 : ℂ) else 0) *
        (if k = b ∧ s = d then (1 : ℂ) else 0) =
        if k = b then (if r = a ∧ s = d then (1 : ℂ) else 0) else 0 := by
      intro k
      by_cases hk : k = b
      · subst hk; by_cases hr : r = a <;> by_cases hs : s = d <;> simp [hr, hs]
      · simp [hk]
    simp_rw [hrewrite]; simp
  · rw [if_neg hbc]
    simp only [Matrix.zero_apply]
    refine Finset.sum_eq_zero fun k _ => ?_
    by_cases hk : k = b
    · subst hk; simp [hbc]
    · simp [hk]

private noncomputable def smEntry5 (c : Fin 12 → ℝ) : Fin 5 → Fin 5 → ℂ
  | 0, 0 => ((c 0 - c 11 / 3 : ℝ) : ℂ) * Complex.I
  | 0, 1 => (c 2 : ℂ) + (c 3 : ℂ) * Complex.I
  | 0, 2 => (c 4 : ℂ) + (c 5 : ℂ) * Complex.I
  | 1, 0 => -(c 2 : ℂ) + (c 3 : ℂ) * Complex.I
  | 1, 1 => ((-c 0 + c 1 - c 11 / 3 : ℝ) : ℂ) * Complex.I
  | 1, 2 => (c 6 : ℂ) + (c 7 : ℂ) * Complex.I
  | 2, 0 => -(c 4 : ℂ) + (c 5 : ℂ) * Complex.I
  | 2, 1 => -(c 6 : ℂ) + (c 7 : ℂ) * Complex.I
  | 2, 2 => ((-c 1 - c 11 / 3 : ℝ) : ℂ) * Complex.I
  | 3, 3 => ((c 8 + c 11 / 2 : ℝ) : ℂ) * Complex.I
  | 3, 4 => (c 9 : ℂ) + (c 10 : ℂ) * Complex.I
  | 4, 3 => -(c 9 : ℂ) + (c 10 : ℂ) * Complex.I
  | 4, 4 => ((-c 8 + c 11 / 2 : ℝ) : ℂ) * Complex.I
  | _, _ => 0

private lemma smBasis5_sum_apply (c : Fin 12 → ℝ) (i j : Fin 5) :
    (∑ k : Fin 12, c k • smBasis5 k) i j = smEntry5 c i j := by
  have hsum : (∑ k : Fin 12, c k • smBasis5 k) i j =
      ∑ k : Fin 12, ((c k : ℂ) * (smBasis5 k) i j) := by
    rw [Matrix.sum_apply]
    refine Finset.sum_congr rfl fun k _ => ?_
    simp [Complex.real_smul]
  rw [hsum, sum_fin12]
  fin_cases i <;> fin_cases j <;>
    simp [smBasis5, smEntry5, rootMatrix5, genY5, y5Diag] <;> ring

private noncomputable def smCoords5 (M : Matrix (Fin 5) (Fin 5) ℂ) : Fin 12 → ℝ
  | 0 => (M 0 0).im + ((M 3 3).im + (M 4 4).im) / 3
  | 1 => -(M 2 2).im - ((M 3 3).im + (M 4 4).im) / 3
  | 2 => (M 0 1).re
  | 3 => (M 0 1).im
  | 4 => (M 0 2).re
  | 5 => (M 0 2).im
  | 6 => (M 1 2).re
  | 7 => (M 1 2).im
  | 8 => (M 3 3).im - ((M 3 3).im + (M 4 4).im) / 2
  | 9 => (M 3 4).re
  | 10 => (M 3 4).im
  | 11 => (M 3 3).im + (M 4 4).im

private lemma smBasis5_mem_centralizer (k : Fin 12) : smBasis5 k ∈ su5CentralizerYSubmodule := by
  fin_cases k
  · refine ⟨⟨?_, ?_⟩, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [smBasis5, Matrix.conjTranspose_apply]
    · simp [smBasis5, Matrix.trace, Fin.sum_univ_five]
    · rw [genY5_centralizer_in_sl5_eq_sm_algebra.1]
      intro i j hij; have hne : i ≠ j := by rcases hij with ⟨_, _⟩ | ⟨_, _⟩ <;> omega
      simp [smBasis5, Matrix.diagonal_apply_ne _ hne]
  · refine ⟨⟨?_, ?_⟩, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [smBasis5, Matrix.conjTranspose_apply]
    · simp [smBasis5, Matrix.trace, Fin.sum_univ_five]
    · rw [genY5_centralizer_in_sl5_eq_sm_algebra.1]
      intro i j hij; have hne : i ≠ j := by rcases hij with ⟨_, _⟩ | ⟨_, _⟩ <;> omega
      simp [smBasis5, Matrix.diagonal_apply_ne _ hne]
  · exact (rootPair_skew_mem (i := 0) (j := 1) (by decide) (Or.inl ⟨by decide, by decide⟩)).1
  · exact (rootPair_skew_mem (i := 0) (j := 1) (by decide) (Or.inl ⟨by decide, by decide⟩)).2
  · exact (rootPair_skew_mem (i := 0) (j := 2) (by decide) (Or.inl ⟨by decide, by decide⟩)).1
  · exact (rootPair_skew_mem (i := 0) (j := 2) (by decide) (Or.inl ⟨by decide, by decide⟩)).2
  · exact (rootPair_skew_mem (i := 1) (j := 2) (by decide) (Or.inl ⟨by decide, by decide⟩)).1
  · exact (rootPair_skew_mem (i := 1) (j := 2) (by decide) (Or.inl ⟨by decide, by decide⟩)).2
  · refine ⟨⟨?_, ?_⟩, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [smBasis5, Matrix.conjTranspose_apply]
    · simp [smBasis5, Matrix.trace, Fin.sum_univ_five]
    · rw [genY5_centralizer_in_sl5_eq_sm_algebra.1]
      intro i j hij; have hne : i ≠ j := by rcases hij with ⟨_, _⟩ | ⟨_, _⟩ <;> omega
      simp [smBasis5, Matrix.diagonal_apply_ne _ hne]
  · exact (rootPair_skew_mem (i := 3) (j := 4) (by decide) (Or.inr ⟨by decide, by decide⟩)).1
  · exact (rootPair_skew_mem (i := 3) (j := 4) (by decide) (Or.inr ⟨by decide, by decide⟩)).2
  · refine ⟨genY5_properties.2.2, ?_⟩
    change (Complex.I • genY5) * genY5 = genY5 * (Complex.I • genY5)
    rw [Matrix.smul_mul, Matrix.mul_smul]

private lemma smBasis5_linearIndependent : LinearIndependent ℝ smBasis5 := by
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have hent : ∀ i j : Fin 5, (∑ k : Fin 12, g k • smBasis5 k) i j = 0 := fun i j =>
    congrFun (congrFun hg i) j
  have h01 := hent 0 1; rw [smBasis5_sum_apply] at h01
  have h02 := hent 0 2; rw [smBasis5_sum_apply] at h02
  have h12 := hent 1 2; rw [smBasis5_sum_apply] at h12
  have h34 := hent 3 4; rw [smBasis5_sum_apply] at h34
  have h00 := hent 0 0; rw [smBasis5_sum_apply] at h00
  have h11 := hent 1 1; rw [smBasis5_sum_apply] at h11
  have h22 := hent 2 2; rw [smBasis5_sum_apply] at h22
  have h33 := hent 3 3; rw [smBasis5_sum_apply] at h33
  have h44 := hent 4 4; rw [smBasis5_sum_apply] at h44
  have h01r := congrArg Complex.re h01; have h01i := congrArg Complex.im h01
  have h02r := congrArg Complex.re h02; have h02i := congrArg Complex.im h02
  have h12r := congrArg Complex.re h12; have h12i := congrArg Complex.im h12
  have h34r := congrArg Complex.re h34; have h34i := congrArg Complex.im h34
  have h00i := congrArg Complex.im h00; have h11i := congrArg Complex.im h11
  have h22i := congrArg Complex.im h22; have h33i := congrArg Complex.im h33
  have h44i := congrArg Complex.im h44
  simp [smEntry5] at h01r h01i h02r h02i h12r h12i h34r h34i h00i h11i h22i h33i h44i
  intro k
  fin_cases k <;> dsimp <;> linarith

private lemma smBasis5_span_centralizer :
    su5CentralizerYSubmodule = Submodule.span ℝ (Set.range smBasis5) := by
  apply le_antisymm
  · intro M hM
    rw [Submodule.mem_span_range_iff_exists_fun]
    have hskew : Mᴴ = -M := hM.1.1
    have htr : Matrix.trace M = 0 := hM.1.2
    have hdiag : IsBlockDiag32 M := (genY5_centralizer_in_sl5_eq_sm_algebra.1 M).mp hM.2
    have hre_diag : ∀ i : Fin 5, (M i i).re = 0 := by
      intro i
      have h := congrArg Complex.re (congrFun (congrFun hskew i) i)
      simp only [Matrix.conjTranspose_apply, Matrix.neg_apply, Complex.star_def,
        Complex.conj_re, Complex.neg_re] at h
      linarith
    have hskew_re : ∀ i j : Fin 5, (M j i).re = -(M i j).re := by
      intro i j
      have h := congrArg Complex.re (congrFun (congrFun hskew j) i)
      simp only [Matrix.conjTranspose_apply, Matrix.neg_apply, Complex.star_def,
        Complex.conj_re, Complex.neg_re] at h
      linarith
    have hskew_im : ∀ i j : Fin 5, (M j i).im = (M i j).im := by
      intro i j
      have h := congrArg Complex.im (congrFun (congrFun hskew j) i)
      simp only [Matrix.conjTranspose_apply, Matrix.neg_apply, Complex.star_def,
        Complex.conj_im, Complex.neg_im] at h
      linarith
    have htr_im : (M 0 0).im + (M 1 1).im + (M 2 2).im + (M 3 3).im + (M 4 4).im = 0 := by
      have h := congrArg Complex.im htr
      simpa [Matrix.trace, Fin.sum_univ_five] using h
    have h10r := hskew_re 0 1; have h10i := hskew_im 0 1
    have h20r := hskew_re 0 2; have h20i := hskew_im 0 2
    have h21r := hskew_re 1 2; have h21i := hskew_im 1 2
    have h43r := hskew_re 3 4; have h43i := hskew_im 3 4
    refine ⟨smCoords5 M, ?_⟩
    ext i j
    rw [smBasis5_sum_apply]
    fin_cases i <;> fin_cases j
    · apply Complex.ext <;> simp [smEntry5, smCoords5, hre_diag 0]
    · apply Complex.ext <;> simp [smEntry5, smCoords5]
    · apply Complex.ext <;> simp [smEntry5, smCoords5]
    · exact (hdiag 0 3 (Or.inl ⟨by decide, by decide⟩)).symm
    · exact (hdiag 0 4 (Or.inl ⟨by decide, by decide⟩)).symm
    · apply Complex.ext <;> simp [smEntry5, smCoords5, h10r, h10i]
    · apply Complex.ext
      · simp [smEntry5, smCoords5, hre_diag 1]
      · simp [smEntry5, smCoords5]; linarith
    · apply Complex.ext <;> simp [smEntry5, smCoords5]
    · exact (hdiag 1 3 (Or.inl ⟨by decide, by decide⟩)).symm
    · exact (hdiag 1 4 (Or.inl ⟨by decide, by decide⟩)).symm
    · apply Complex.ext <;> simp [smEntry5, smCoords5, h20r, h20i]
    · apply Complex.ext <;> simp [smEntry5, smCoords5, h21r, h21i]
    · apply Complex.ext <;> simp [smEntry5, smCoords5, hre_diag 2]
    · exact (hdiag 2 3 (Or.inl ⟨by decide, by decide⟩)).symm
    · exact (hdiag 2 4 (Or.inl ⟨by decide, by decide⟩)).symm
    · exact (hdiag 3 0 (Or.inr ⟨by decide, by decide⟩)).symm
    · exact (hdiag 3 1 (Or.inr ⟨by decide, by decide⟩)).symm
    · exact (hdiag 3 2 (Or.inr ⟨by decide, by decide⟩)).symm
    · apply Complex.ext <;> simp [smEntry5, smCoords5, hre_diag 3]
    · apply Complex.ext <;> simp [smEntry5, smCoords5]
    · exact (hdiag 4 0 (Or.inr ⟨by decide, by decide⟩)).symm
    · exact (hdiag 4 1 (Or.inr ⟨by decide, by decide⟩)).symm
    · exact (hdiag 4 2 (Or.inr ⟨by decide, by decide⟩)).symm
    · apply Complex.ext <;> simp [smEntry5, smCoords5, h43r, h43i]
    · apply Complex.ext
      · simp [smEntry5, smCoords5, hre_diag 4]
      · simp [smEntry5, smCoords5]; linarith
  · rw [Submodule.span_le]
    rintro _ ⟨k, rfl⟩
    exact smBasis5_mem_centralizer k

/-- **Exact Compact Real Form `su(5)` Centralizer (`finrank = 12 = 8 + 3 + 1`) & Explicit Non-Abelian
`su(2)_L` Witness (Curing Module 43's Rank-3 `SU(4)` Obstruction!):**
1. Every one of the 12 basis matrices `smBasis5 k` lies in `su5CentralizerYSubmodule`, they satisfy
   `LinearIndependent ℝ smBasis5`, and **`Module.finrank ℝ su5CentralizerYSubmodule = 12`**
   (`8 + 3 + 1 = 12`, proved via `smBasis5_span_centralizer`);
2. The weak isospin generators `(i • weakT1, i • weakT2, i • genT3)` all lie in
   `su5CentralizerYSubmodule`, commute with EVERY color-block matrix `IsColorBlock5 X`, and obey the
   exact non-Abelian `su(2)_L` Lie algebra `[T₁, T₂] = i T₃ ≠ 0`, `[T₂, T₃] = i T₁`,
   `[T₃, T₁] = i T₂` (explicitly curing Module 43's `SU(4)` rank-3 centralizer obstruction!). -/
theorem su5_centralizer_finrank_12_and_nonabelian_su2_witness :
    (∀ k : Fin 12, smBasis5 k ∈ su5CentralizerYSubmodule) ∧
    LinearIndependent ℝ smBasis5 ∧
    Module.finrank ℝ su5CentralizerYSubmodule = 12 ∧
    (IsWeakBlock5 weakT1 ∧ IsWeakBlock5 weakT2 ∧ IsWeakBlock5 genT3 ∧
     Complex.I • weakT1 ∈ su5CentralizerYSubmodule ∧
     Complex.I • weakT2 ∈ su5CentralizerYSubmodule ∧
     Complex.I • genT3 ∈ su5CentralizerYSubmodule ∧
     (∀ X : Matrix (Fin 5) (Fin 5) ℂ, IsColorBlock5 X →
       weakT1 * X = X * weakT1 ∧ weakT2 * X = X * weakT2 ∧ genT3 * X = X * genT3) ∧
     weakT1 * weakT2 - weakT2 * weakT1 = Complex.I • genT3 ∧
     weakT2 * genT3 - genT3 * weakT2 = Complex.I • weakT1 ∧
     genT3 * weakT1 - weakT1 * genT3 = Complex.I • weakT2 ∧
     genT3 ≠ 0) := by
  have hmem := smBasis5_mem_centralizer
  have hli := smBasis5_linearIndependent
  have hspan := smBasis5_span_centralizer
  have hdim : Module.finrank ℝ su5CentralizerYSubmodule = 12 := by
    rw [hspan, finrank_span_eq_card hli, Fintype.card_fin]
  have hgenT3_eq : genT3 = (1 / 2 : ℂ) • (rootMatrix5 3 3 - rootMatrix5 4 4) := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [genT3, rootMatrix5]
  have hweak_root : ∀ a b : Fin 5, 3 ≤ a.1 → 3 ≤ b.1 →
      ∀ i j : Fin 5, (i.1 < 3 ∨ j.1 < 3) → rootMatrix5 a b i j = 0 := by
    intro a b ha hb i j hij
    simp only [rootMatrix5, Matrix.of_apply]
    have hnot : ¬ (i = a ∧ j = b) := by rintro ⟨rfl, rfl⟩; omega
    simp [hnot]
  have hw1_blk : IsWeakBlock5 weakT1 := by
    refine ⟨fun i j hij => ?_, ?_⟩
    · simp [weakT1, hweak_root 3 4 (by decide) (by decide) i j hij,
        hweak_root 4 3 (by decide) (by decide) i j hij]
    · rw [weakT1, Matrix.trace_smul, Matrix.trace_add,
        rootMatrix5_trace_of_ne (by decide), rootMatrix5_trace_of_ne (by decide), add_zero, smul_zero]
  have hw2_blk : IsWeakBlock5 weakT2 := by
    refine ⟨fun i j hij => ?_, ?_⟩
    · simp [weakT2, hweak_root 3 4 (by decide) (by decide) i j hij,
        hweak_root 4 3 (by decide) (by decide) i j hij]
    · rw [weakT2, Matrix.trace_add, Matrix.trace_smul, Matrix.trace_smul,
        rootMatrix5_trace_of_ne (by decide), rootMatrix5_trace_of_ne (by decide),
        smul_zero, smul_zero, add_zero]
  have hw3_blk : IsWeakBlock5 genT3 := by
    refine ⟨fun i j hij => ?_, ?_⟩
    · rw [hgenT3_eq]
      simp [hweak_root 3 3 (by decide) (by decide) i j hij,
        hweak_root 4 4 (by decide) (by decide) i j hij]
    · simp [genT3, Matrix.trace, Fin.sum_univ_five]
  have hw1_mem : Complex.I • weakT1 ∈ su5CentralizerYSubmodule := by
    have hEq : Complex.I • weakT1 = (1 / 2 : ℝ) • smBasis5 10 := by
      ext i j; simp [weakT1, smBasis5, Complex.real_smul]; ring
    rw [hEq]; exact su5CentralizerYSubmodule.smul_mem (1 / 2 : ℝ) (hmem 10)
  have hw2_mem : Complex.I • weakT2 ∈ su5CentralizerYSubmodule := by
    have hEq : Complex.I • weakT2 = (1 / 2 : ℝ) • smBasis5 9 := by
      ext i j
      simp only [weakT2, smBasis5, Matrix.smul_apply, Matrix.add_apply, Matrix.sub_apply,
        Complex.real_smul, smul_eq_mul]
      push_cast
      ring_nf
      simp only [Complex.I_sq]
      ring
    rw [hEq]; exact su5CentralizerYSubmodule.smul_mem (1 / 2 : ℝ) (hmem 9)
  have hw3_mem : Complex.I • genT3 ∈ su5CentralizerYSubmodule := by
    have hEq : Complex.I • genT3 = (1 / 2 : ℝ) • smBasis5 8 := by
      ext i j; fin_cases i <;> fin_cases j <;>
        simp [genT3, smBasis5, Complex.real_smul] <;> ring
    rw [hEq]; exact su5CentralizerYSubmodule.smul_mem (1 / 2 : ℝ) (hmem 8)
  have hcomm_col : ∀ X : Matrix (Fin 5) (Fin 5) ℂ, IsColorBlock5 X →
      weakT1 * X = X * weakT1 ∧ weakT2 * X = X * weakT2 ∧ genT3 * X = X * genT3 := by
    have hdisj_mul : ∀ W X : Matrix (Fin 5) (Fin 5) ℂ, IsWeakBlock5 W → IsColorBlock5 X →
        W * X = X * W := by
      intro W X hW hX
      have hWX : W * X = 0 := by
        ext i j; simp only [Matrix.mul_apply, Matrix.zero_apply]
        refine Finset.sum_eq_zero fun k _ => ?_
        by_cases hk : k.1 < 3
        · rw [hW.1 i k (Or.inr hk), zero_mul]
        · rw [hX.1 k j (Or.inl (by omega)), mul_zero]
      have hXW : X * W = 0 := by
        ext i j; simp only [Matrix.mul_apply, Matrix.zero_apply]
        refine Finset.sum_eq_zero fun k _ => ?_
        by_cases hk : k.1 < 3
        · rw [hW.1 k j (Or.inl hk), mul_zero]
        · rw [hX.1 i k (Or.inr (by omega)), zero_mul]
      rw [hWX, hXW]
    intro X hX
    exact ⟨hdisj_mul weakT1 X hw1_blk hX, hdisj_mul weakT2 X hw2_blk hX,
      hdisj_mul genT3 X hw3_blk hX⟩
  have hbr12 : weakT1 * weakT2 - weakT2 * weakT1 = Complex.I • genT3 := by
    rw [weakT1, weakT2, hgenT3_eq]
    simp only [Matrix.smul_mul, Matrix.mul_smul, add_mul, mul_add, rootMatrix5_mul,
      Fin.reduceEq, ↓reduceIte, smul_zero, add_zero, zero_add]
    ext i j; simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]; ring
  have hbr23 : weakT2 * genT3 - genT3 * weakT2 = Complex.I • weakT1 := by
    rw [weakT1, weakT2, hgenT3_eq]
    simp only [Matrix.smul_mul, Matrix.mul_smul, add_mul, mul_add, sub_mul, mul_sub,
      rootMatrix5_mul, Fin.reduceEq, ↓reduceIte, smul_zero, sub_zero, zero_sub]
    ext i j
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.neg_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  have hbr31 : genT3 * weakT1 - weakT1 * genT3 = Complex.I • weakT2 := by
    rw [weakT1, weakT2, hgenT3_eq]
    simp only [Matrix.smul_mul, Matrix.mul_smul, add_mul, mul_add, sub_mul, mul_sub,
      rootMatrix5_mul, Fin.reduceEq, ↓reduceIte, sub_zero, zero_sub, add_zero, zero_add]
    ext i j
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.neg_apply, Matrix.smul_apply, smul_eq_mul]
    ring_nf
    simp only [Complex.I_sq]
    ring
  have hT3ne : genT3 ≠ 0 := by
    intro h
    have h33 := congrFun (congrFun h 3) 3
    simp [genT3] at h33
  exact ⟨hmem, hli, hdim, hw1_blk, hw2_blk, hw3_blk, hw1_mem, hw2_mem, hw3_mem, hcomm_col,
    hbr12, hbr23, hbr31, hT3ne⟩

/-- **Exact `SU(5)` GUT Weinberg Angle & Killing-Form Trace Normalization (`su5_gut_weinberg_angle`):**
- `Tr(T₃²) = 1 / 2`, `Tr(Y²) = 5 / 6`, `Tr(T₃ Y) = 0`, `Tr(Q²) = 4 / 3` (`Q = T₃ + Y`);
- `k_Y = Tr(Y²) / Tr(T₃²) = 5 / 3`;
- **`sin²θ_W^GUT = 1 / (1 + k_Y) = Tr(T₃²) / Tr(Q²) = 3 / 8`**! -/
theorem su5_gut_weinberg_angle :
    Matrix.trace (genT3 * genT3) = (1 / 2 : ℂ) ∧
    Matrix.trace (genY5 * genY5) = (5 / 6 : ℂ) ∧
    Matrix.trace (genT3 * genY5) = 0 ∧
    Matrix.trace (genQ5 * genQ5) = (4 / 3 : ℂ) ∧
    Matrix.trace (genY5 * genY5) / Matrix.trace (genT3 * genT3) = (5 / 3 : ℂ) ∧
    (1 : ℂ) / (1 + Matrix.trace (genY5 * genY5) / Matrix.trace (genT3 * genT3)) = (3 / 8 : ℂ) ∧
    Matrix.trace (genT3 * genT3) / Matrix.trace (genQ5 * genQ5) = (3 / 8 : ℂ) := by
  have hT3 : Matrix.trace (genT3 * genT3) = (1 / 2 : ℂ) := by
    simp [genT3, Matrix.trace, Matrix.diagonal_mul_diagonal, Fin.sum_univ_five]; norm_num
  have hY : Matrix.trace (genY5 * genY5) = (5 / 6 : ℂ) := by
    simp [genY5, y5Diag, Matrix.trace, Matrix.diagonal_mul_diagonal, Fin.sum_univ_five]; norm_num
  have hTY : Matrix.trace (genT3 * genY5) = 0 := by
    simp [genT3, genY5, y5Diag, Matrix.trace, Matrix.diagonal_mul_diagonal, Fin.sum_univ_five]
  have hQ : Matrix.trace (genQ5 * genQ5) = (4 / 3 : ℂ) := by
    have hYT : Matrix.trace (genY5 * genT3) = 0 := by
      simp [genT3, genY5, y5Diag, Matrix.trace, Matrix.diagonal_mul_diagonal, Fin.sum_univ_five]
    unfold genQ5
    rw [add_mul, mul_add, mul_add, Matrix.trace_add, Matrix.trace_add, Matrix.trace_add,
      hT3, hY, hTY, hYT]
    norm_num
  refine ⟨hT3, hY, hTY, hQ, ?_, ?_, ?_⟩
  · rw [hY, hT3]; norm_num
  · rw [hY, hT3]; norm_num
  · rw [hT3, hQ]; norm_num

/-- **Headline Theorem 3 (Part 3 — Exact `A₄ = SU(5)` Root Decomposition, Hypercharge Centralizer `= su(3)_c ⊕ su(2)_L ⊕ u(1)_Y` & `sin²θ_W = 3 / 8`):** -/
theorem su5_a4_roots_hypercharge_centralizer_and_weinberg_angle :
    (Matrix.trace genY5 = 0 ∧ genY5ᴴ = genY5 ∧ IsInSU5 (Complex.I • genY5)) ∧
    ((a4Roots.card = 20 ∧ colorRoots5.card = 6 ∧ weakRoots5.card = 2 ∧ leptoquarkRoots5.card = 12) ∧
     (Disjoint colorRoots5 weakRoots5 ∧ Disjoint colorRoots5 leptoquarkRoots5 ∧
       Disjoint weakRoots5 leptoquarkRoots5 ∧
       a4Roots = colorRoots5 ∪ weakRoots5 ∪ leptoquarkRoots5) ∧
     (∀ p ∈ a4Roots, Matrix.trace (rootMatrix5 p.1 p.2) = 0) ∧
     (∀ p ∈ colorRoots5, genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 = 0) ∧
     (∀ p ∈ weakRoots5, genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 = 0) ∧
     (∀ p ∈ leptoquarkRoots5,
       (p.1.1 < 3 ∧ 3 ≤ p.2.1 →
         genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 =
           (-(5 / 6 : ℂ)) • rootMatrix5 p.1 p.2) ∧
       (3 ≤ p.1.1 ∧ p.2.1 < 3 →
         genY5 * rootMatrix5 p.1 p.2 - rootMatrix5 p.1 p.2 * genY5 =
           (5 / 6 : ℂ) • rootMatrix5 p.1 p.2))) ∧
    ((∀ M : Matrix (Fin 5) (Fin 5) ℂ, M * genY5 = genY5 * M ↔ IsBlockDiag32 M) ∧
     (∀ M : Matrix (Fin 5) (Fin 5) ℂ, Matrix.trace M = 0 →
       (M * genY5 = genY5 * M ↔
         ∃ M3 M2 : Matrix (Fin 5) (Fin 5) ℂ, ∃ c : ℂ,
           IsColorBlock5 M3 ∧ IsWeakBlock5 M2 ∧ M = M3 + M2 + c • genY5)) ∧
     (∀ M3 M3' M2 M2' : Matrix (Fin 5) (Fin 5) ℂ, ∀ c c' : ℂ,
       IsColorBlock5 M3 → IsColorBlock5 M3' → IsWeakBlock5 M2 → IsWeakBlock5 M2' →
       M3 + M2 + c • genY5 = M3' + M2' + c' • genY5 →
       M3 = M3' ∧ M2 = M2' ∧ c = c')) ∧
    ((∀ k : Fin 12, smBasis5 k ∈ su5CentralizerYSubmodule) ∧
     LinearIndependent ℝ smBasis5 ∧
     Module.finrank ℝ su5CentralizerYSubmodule = 12 ∧
     (IsWeakBlock5 weakT1 ∧ IsWeakBlock5 weakT2 ∧ IsWeakBlock5 genT3 ∧
      Complex.I • weakT1 ∈ su5CentralizerYSubmodule ∧
      Complex.I • weakT2 ∈ su5CentralizerYSubmodule ∧
      Complex.I • genT3 ∈ su5CentralizerYSubmodule ∧
      (∀ X : Matrix (Fin 5) (Fin 5) ℂ, IsColorBlock5 X →
        weakT1 * X = X * weakT1 ∧ weakT2 * X = X * weakT2 ∧ genT3 * X = X * genT3) ∧
      weakT1 * weakT2 - weakT2 * weakT1 = Complex.I • genT3 ∧
      weakT2 * genT3 - genT3 * weakT2 = Complex.I • weakT1 ∧
      genT3 * weakT1 - weakT1 * genT3 = Complex.I • weakT2 ∧
      genT3 ≠ 0)) ∧
    (Matrix.trace (genT3 * genT3) = (1 / 2 : ℂ) ∧
     Matrix.trace (genY5 * genY5) = (5 / 6 : ℂ) ∧
     Matrix.trace (genT3 * genY5) = 0 ∧
     Matrix.trace (genQ5 * genQ5) = (4 / 3 : ℂ) ∧
     Matrix.trace (genY5 * genY5) / Matrix.trace (genT3 * genT3) = (5 / 3 : ℂ) ∧
     (1 : ℂ) / (1 + Matrix.trace (genY5 * genY5) / Matrix.trace (genT3 * genT3)) = (3 / 8 : ℂ) ∧
     Matrix.trace (genT3 * genT3) / Matrix.trace (genQ5 * genQ5) = (3 / 8 : ℂ)) :=
  ⟨genY5_properties,
   a4_root_hypercharge_decomposition,
   genY5_centralizer_in_sl5_eq_sm_algebra,
   su5_centralizer_finrank_12_and_nonabelian_su2_witness,
   su5_gut_weinberg_angle⟩

end Su5RootsCentralizerAndWeinbergAngle

/-! ## Part 4 — Exact 4D SM & 5D KK Gauge Beta-Function, Casimir Anti-Screening & Universal-Fermion Splitting-Invariance -/

section GaugeBetaFunctionsAndSplittingInvariance

/-- Quadratic Casimirs `C₂(G_i)` for `(U(1)_Y, SU(2)_L, SU(3)_c)`: `![0, 2, 3]`. -/
def casimirSM : Fin 3 → ℚ := ![0, 2, 3]

/-- 1-generation GUT-normalized Weyl Dynkin index sums for `(U(1)_Y, SU(2)_L, SU(3)_c)`, directly
reusing Module 43's `sumY2_1gen`, `sumT2_1gen`, `sumT3_1gen`. -/
def dynkinWeyl1GenSM : Fin 3 → ℚ :=
  ![(3 / 5 : ℚ) * sumY2_1gen, sumT2_1gen, sumT3_1gen]

/-- Complex Higgs doublet Dynkin indices for `(U(1)_Y, SU(2)_L, SU(3)_c)` in GUT normalization:
`![(3/5) · 2 · (1/2)², 1/2, 0] = ![3/10, 1/2, 0]`. -/
def dynkinHiggsSM : Fin 3 → ℚ :=
  ![(3 / 5 : ℚ) * (2 * (1 / 2 : ℚ) ^ 2), 1 / 2, 0]

/-- Standard 1-loop 4D gauge beta coefficient
`b_i = -(11/3) C₂ + (2/3) N_g · (∑_Weyl T_i) + (1/3) N_H · T_H(i)`. -/
def beta1Loop4D (C2 dynWeyl dynHiggs Ng NH : ℚ) : ℚ :=
  -(11 / 3 : ℚ) * C2 + (2 / 3 : ℚ) * Ng * dynWeyl + (1 / 3 : ℚ) * NH * dynHiggs

/-- Exact 1-loop 4D Standard Model gauge beta coefficients (`N_g = 3, N_H = 1`). -/
def b1_SM : ℚ := beta1Loop4D (casimirSM 0) (dynkinWeyl1GenSM 0) (dynkinHiggsSM 0) 3 1
def b2_SM : ℚ := beta1Loop4D (casimirSM 1) (dynkinWeyl1GenSM 1) (dynkinHiggsSM 1) 3 1
def b3_SM : ℚ := beta1Loop4D (casimirSM 2) (dynkinWeyl1GenSM 2) (dynkinHiggsSM 2) 3 1

/-- Exact 5D KK-tower gauge-boson beta coefficient per KK level (`n ≥ 1`):
4D gauge vector `-(11/3) C₂` plus eaten real adjoint scalar `A₅` `+(1/6) C₂`. -/
def bKK_gauge (C2 : ℚ) : ℚ :=
  -(11 / 3 : ℚ) * C2 + (1 / 6 : ℚ) * C2

/-- **Exact 4D SM & 5D KK Gauge Beta-Function & Casimir Anti-Screening Identities:**
1. Riding Module 43's `sm_one_gen_dynkin_universality`, `∀ i : Fin 3, dynkinWeyl1GenSM i = 2`;
2. `b1_SM = 41/10`, `b2_SM = -19/6`, `b3_SM = -7`, with exact 4D SM `B`-ratio
   `B_4D = (b2_SM - b3_SM) / (b1_SM - b2_SM) = 115 / 218` (`EXP-LP-040` convention) and reciprocal
   `(b1_SM - b2_SM) / (b2_SM - b3_SM) = 218 / 115`;
3. For every `C2 : ℚ`, `bKK_gauge C2 = -(7/2) * C2`, evaluating on `(U(1), SU(2), SU(3))` to
   `(0, -7, -21/2)` — strictly anti-screening (`-21/2 < -7 < 0`) in exact Casimir ratio `0 : 2 : 3`
   (`bKK_gauge 3 / bKK_gauge 2 = 3/2`), with pure-gauge KK `B`-ratio
   `B_KK = (bKK₂ - bKK₃) / (bKK₁ - bKK₂) = 1 / 2` (reciprocal `(bKK₁ - bKK₂) / (bKK₂ - bKK₃) = 2`)
   satisfying the strict inequality `B_KK < B_4D` (`1 / 2 < 115 / 218`);
4. Adding `η_F` bulk SM fermion generations (with any per-generation weight `w : ℚ`, e.g. `w = 4/3`
   for vector-like 4D Dirac KK levels giving `Δb_F = (8/3) η_F`, or `w = 2/3` for chiral 4D
   generations giving `Δb_F = (4/3) η_F`) produces an **identically equal** beta shift across all
   three gauge factors `i = 0, 1, 2`! -/
theorem sm_and_5d_kk_gauge_beta_identities :
    (∀ i : Fin 3, dynkinWeyl1GenSM i = 2) ∧
    (b1_SM = 41 / 10 ∧ b2_SM = -(19 / 6) ∧ b3_SM = -7 ∧
     (b2_SM - b3_SM) / (b1_SM - b2_SM) = 115 / 218 ∧
     (b1_SM - b2_SM) / (b2_SM - b3_SM) = 218 / 115) ∧
    (∀ C2 : ℚ, bKK_gauge C2 = -(7 / 2 : ℚ) * C2) ∧
    (bKK_gauge (casimirSM 0) = 0 ∧
     bKK_gauge (casimirSM 1) = -7 ∧
     bKK_gauge (casimirSM 2) = -(21 / 2) ∧
     bKK_gauge (casimirSM 2) < bKK_gauge (casimirSM 1) ∧
     bKK_gauge (casimirSM 1) < bKK_gauge (casimirSM 0) ∧
     bKK_gauge (casimirSM 2) / bKK_gauge (casimirSM 1) = 3 / 2 ∧
     (bKK_gauge (casimirSM 1) - bKK_gauge (casimirSM 2)) /
       (bKK_gauge (casimirSM 0) - bKK_gauge (casimirSM 1)) = 1 / 2 ∧
     (bKK_gauge (casimirSM 0) - bKK_gauge (casimirSM 1)) /
       (bKK_gauge (casimirSM 1) - bKK_gauge (casimirSM 2)) = 2 ∧
     (bKK_gauge (casimirSM 1) - bKK_gauge (casimirSM 2)) /
       (bKK_gauge (casimirSM 0) - bKK_gauge (casimirSM 1)) <
       (b2_SM - b3_SM) / (b1_SM - b2_SM)) ∧
    (∀ w η_F : ℚ, ∀ i : Fin 3, w * η_F * dynkinWeyl1GenSM i = 2 * w * η_F) := by
  have hdyn : ∀ i : Fin 3, dynkinWeyl1GenSM i = 2 := by
    have h43 := sm_one_gen_dynkin_universality
    intro i
    fin_cases i
    · simpa [dynkinWeyl1GenSM] using h43.2.2.2.1
    · simpa [dynkinWeyl1GenSM] using h43.2.1
    · simpa [dynkinWeyl1GenSM] using h43.1
  have hb1 : b1_SM = 41 / 10 := by
    unfold b1_SM beta1Loop4D casimirSM dynkinHiggsSM
    rw [hdyn 0]; norm_num
  have hb2 : b2_SM = -(19 / 6) := by
    unfold b2_SM beta1Loop4D casimirSM dynkinHiggsSM
    rw [hdyn 1]; norm_num
  have hb3 : b3_SM = -7 := by
    unfold b3_SM beta1Loop4D
    rw [hdyn 2]
    simp [casimirSM, dynkinHiggsSM]
    norm_num
  have hB4D : (b2_SM - b3_SM) / (b1_SM - b2_SM) = 115 / 218 := by
    rw [hb1, hb2, hb3]; norm_num
  have hbratio : (b1_SM - b2_SM) / (b2_SM - b3_SM) = 218 / 115 := by
    rw [hb1, hb2, hb3]; norm_num
  have hkk : ∀ C2 : ℚ, bKK_gauge C2 = -(7 / 2 : ℚ) * C2 := by
    intro C2; unfold bKK_gauge; ring
  have hkk0 : bKK_gauge (casimirSM 0) = 0 := by rw [hkk]; simp [casimirSM]
  have hkk1 : bKK_gauge (casimirSM 1) = -7 := by rw [hkk]; simp [casimirSM]
  have hkk2 : bKK_gauge (casimirSM 2) = -(21 / 2) := by rw [hkk]; simp [casimirSM]; norm_num
  have hBKK : (bKK_gauge (casimirSM 1) - bKK_gauge (casimirSM 2)) /
      (bKK_gauge (casimirSM 0) - bKK_gauge (casimirSM 1)) = 1 / 2 := by
    rw [hkk0, hkk1, hkk2]; norm_num
  refine ⟨hdyn, ⟨hb1, hb2, hb3, hB4D, hbratio⟩, hkk,
    ⟨hkk0, hkk1, hkk2, by rw [hkk2, hkk1]; norm_num, by rw [hkk1, hkk0]; norm_num,
     by rw [hkk2, hkk1]; norm_num, hBKK, by rw [hkk0, hkk1, hkk2]; norm_num,
     by rw [hBKK, hB4D]; norm_num⟩,
    fun w η_F i => by rw [hdyn i]; ring⟩

/-- General 1-loop 4D + 5D KK running inverse gauge coupling
`α_i⁻¹(Λ) = α_i⁻¹(μ₀) - b4_i · t - bKK_i · logKK`. -/
def invAlphaRun (α0Inv b4 bKK : Fin 3 → ℝ) (t logKK : ℝ) (i : Fin 3) : ℝ :=
  α0Inv i - b4 i * t - bKK i * logKK

/-- **Exact Universal-Fermion Splitting-Invariance & Orthogonal Decoupling Theorem
(`bulk_fermions_preserve_coupling_differences`):**
for ANY initial inverse couplings `α0Inv`, ANY 4D/5D beta vectors `b4, bKK`, ANY running variables
`t, logKK`, and ANY universal shifts `Δb4, ΔbKK : ℝ` (in particular any number `η_F` of complete
bulk SM generations whose Dynkin index equals `2` across all three gauge groups):
1. EVERY pairwise coupling difference `α_i⁻¹(Λ) - α_j⁻¹(Λ)` is **strictly invariant**;
2. EVERY inverse coupling shifts by the exact common UV offset `-(Δb4 * t + ΔbKK * logKK)`;
3. Exact 3-coupling unification (`α_0⁻¹(Λ) = α_1⁻¹(Λ) ∧ α_1⁻¹(Λ) = α_2⁻¹(Λ)`) holds with
   `(b4 + Δb4, bKK + ΔbKK)` **iff** it holds with `(b4, bKK)` — proving mathematically that
   Route D′ universal bulk-fermion induction (which shifts only the common UV coupling `1/α_U(Λ)`)
   and relative-coupling running decouple into two strictly orthogonal mechanisms (as established in
   `EXP-LP-040`, pure non-SUSY 5D gauge KK anti-screening has `B_KK = 1/2 < B_4D = 115/218 < B_obs ≈ 0.717`,
   so pure gauge KK loops alone do not achieve exact 3-coupling unification without additional
   bulk matter/representation splitting)! -/
theorem bulk_fermions_preserve_coupling_differences
    (α0Inv b4 bKK : Fin 3 → ℝ) (t logKK Δb4 ΔbKK : ℝ) :
    (∀ i j : Fin 3,
      invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK i -
        invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK j =
      invAlphaRun α0Inv b4 bKK t logKK i -
        invAlphaRun α0Inv b4 bKK t logKK j) ∧
    (∀ i : Fin 3,
      invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK i =
        invAlphaRun α0Inv b4 bKK t logKK i - (Δb4 * t + ΔbKK * logKK)) ∧
    ((invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 0 =
        invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 1 ∧
      invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 1 =
        invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 2) ↔
     (invAlphaRun α0Inv b4 bKK t logKK 0 = invAlphaRun α0Inv b4 bKK t logKK 1 ∧
      invAlphaRun α0Inv b4 bKK t logKK 1 = invAlphaRun α0Inv b4 bKK t logKK 2)) ∧
    (∀ w4 wKK η4 ηKK : ℚ, ∀ i j : Fin 3,
      invAlphaRun α0Inv
          (fun k => b4 k + ((w4 * η4 * dynkinWeyl1GenSM k : ℚ) : ℝ))
          (fun k => bKK k + ((wKK * ηKK * dynkinWeyl1GenSM k : ℚ) : ℝ)) t logKK i -
        invAlphaRun α0Inv
          (fun k => b4 k + ((w4 * η4 * dynkinWeyl1GenSM k : ℚ) : ℝ))
          (fun k => bKK k + ((wKK * ηKK * dynkinWeyl1GenSM k : ℚ) : ℝ)) t logKK j =
      invAlphaRun α0Inv b4 bKK t logKK i -
        invAlphaRun α0Inv b4 bKK t logKK j) := by
  have hdiff : ∀ i j : Fin 3,
      invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK i -
        invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK j =
      invAlphaRun α0Inv b4 bKK t logKK i -
        invAlphaRun α0Inv b4 bKK t logKK j := by
    intro i j; unfold invAlphaRun; ring
  have hshift : ∀ i : Fin 3,
      invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK i =
        invAlphaRun α0Inv b4 bKK t logKK i - (Δb4 * t + ΔbKK * logKK) := by
    intro i; unfold invAlphaRun; ring
  have hunif :
      (invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 0 =
        invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 1 ∧
       invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 1 =
        invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 2) ↔
      (invAlphaRun α0Inv b4 bKK t logKK 0 = invAlphaRun α0Inv b4 bKK t logKK 1 ∧
       invAlphaRun α0Inv b4 bKK t logKK 1 = invAlphaRun α0Inv b4 bKK t logKK 2) := by
    rw [hshift 0, hshift 1, hshift 2]
    constructor <;> rintro ⟨h01, h12⟩ <;> exact ⟨by linarith, by linarith⟩
  have hgen : ∀ w4 wKK η4 ηKK : ℚ, ∀ i j : Fin 3,
      invAlphaRun α0Inv
          (fun k => b4 k + ((w4 * η4 * dynkinWeyl1GenSM k : ℚ) : ℝ))
          (fun k => bKK k + ((wKK * ηKK * dynkinWeyl1GenSM k : ℚ) : ℝ)) t logKK i -
        invAlphaRun α0Inv
          (fun k => b4 k + ((w4 * η4 * dynkinWeyl1GenSM k : ℚ) : ℝ))
          (fun k => bKK k + ((wKK * ηKK * dynkinWeyl1GenSM k : ℚ) : ℝ)) t logKK j =
      invAlphaRun α0Inv b4 bKK t logKK i -
        invAlphaRun α0Inv b4 bKK t logKK j := by
    intro w4 wKK η4 ηKK i j
    have h4 : ∀ k : Fin 3, w4 * η4 * dynkinWeyl1GenSM k = 2 * w4 * η4 :=
      sm_and_5d_kk_gauge_beta_identities.2.2.2.2 w4 η4
    have hK : ∀ k : Fin 3, wKK * ηKK * dynkinWeyl1GenSM k = 2 * wKK * ηKK :=
      sm_and_5d_kk_gauge_beta_identities.2.2.2.2 wKK ηKK
    unfold invAlphaRun
    dsimp only
    rw [h4 i, h4 j, hK i, hK j]
    ring
  exact ⟨hdiff, hshift, hunif, hgen⟩

/-- **Headline Theorem 4 (Part 4 — 4D SM & 5D KK Gauge Beta-Function, Casimir Anti-Screening & Universal-Fermion Splitting-Invariance):** -/
theorem sm_5d_kk_gauge_beta_and_universal_fermion_splitting_invariance :
    (∀ i : Fin 3, dynkinWeyl1GenSM i = 2) ∧
    (b1_SM = 41 / 10 ∧ b2_SM = -(19 / 6) ∧ b3_SM = -7 ∧
     (b2_SM - b3_SM) / (b1_SM - b2_SM) = 115 / 218 ∧
     (b1_SM - b2_SM) / (b2_SM - b3_SM) = 218 / 115) ∧
    (∀ C2 : ℚ, bKK_gauge C2 = -(7 / 2 : ℚ) * C2) ∧
    (bKK_gauge (casimirSM 0) = 0 ∧
     bKK_gauge (casimirSM 1) = -7 ∧
     bKK_gauge (casimirSM 2) = -(21 / 2) ∧
     bKK_gauge (casimirSM 2) < bKK_gauge (casimirSM 1) ∧
     bKK_gauge (casimirSM 1) < bKK_gauge (casimirSM 0) ∧
     bKK_gauge (casimirSM 2) / bKK_gauge (casimirSM 1) = 3 / 2 ∧
     (bKK_gauge (casimirSM 1) - bKK_gauge (casimirSM 2)) /
       (bKK_gauge (casimirSM 0) - bKK_gauge (casimirSM 1)) = 1 / 2 ∧
     (bKK_gauge (casimirSM 0) - bKK_gauge (casimirSM 1)) /
       (bKK_gauge (casimirSM 1) - bKK_gauge (casimirSM 2)) = 2 ∧
     (bKK_gauge (casimirSM 1) - bKK_gauge (casimirSM 2)) /
       (bKK_gauge (casimirSM 0) - bKK_gauge (casimirSM 1)) <
       (b2_SM - b3_SM) / (b1_SM - b2_SM)) ∧
    (∀ w η_F : ℚ, ∀ i : Fin 3, w * η_F * dynkinWeyl1GenSM i = 2 * w * η_F) ∧
    (∀ (α0Inv b4 bKK : Fin 3 → ℝ) (t logKK Δb4 ΔbKK : ℝ),
      (∀ i j : Fin 3,
        invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK i -
          invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK j =
        invAlphaRun α0Inv b4 bKK t logKK i -
          invAlphaRun α0Inv b4 bKK t logKK j) ∧
      (∀ i : Fin 3,
        invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK i =
          invAlphaRun α0Inv b4 bKK t logKK i - (Δb4 * t + ΔbKK * logKK)) ∧
      ((invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 0 =
          invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 1 ∧
        invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 1 =
          invAlphaRun α0Inv (fun k => b4 k + Δb4) (fun k => bKK k + ΔbKK) t logKK 2) ↔
       (invAlphaRun α0Inv b4 bKK t logKK 0 = invAlphaRun α0Inv b4 bKK t logKK 1 ∧
        invAlphaRun α0Inv b4 bKK t logKK 1 = invAlphaRun α0Inv b4 bKK t logKK 2)) ∧
      (∀ w4 wKK η4 ηKK : ℚ, ∀ i j : Fin 3,
        invAlphaRun α0Inv
            (fun k => b4 k + ((w4 * η4 * dynkinWeyl1GenSM k : ℚ) : ℝ))
            (fun k => bKK k + ((wKK * ηKK * dynkinWeyl1GenSM k : ℚ) : ℝ)) t logKK i -
          invAlphaRun α0Inv
            (fun k => b4 k + ((w4 * η4 * dynkinWeyl1GenSM k : ℚ) : ℝ))
            (fun k => bKK k + ((wKK * ηKK * dynkinWeyl1GenSM k : ℚ) : ℝ)) t logKK j =
        invAlphaRun α0Inv b4 bKK t logKK i -
          invAlphaRun α0Inv b4 bKK t logKK j)) :=
  ⟨sm_and_5d_kk_gauge_beta_identities.1,
   sm_and_5d_kk_gauge_beta_identities.2.1,
   sm_and_5d_kk_gauge_beta_identities.2.2.1,
   sm_and_5d_kk_gauge_beta_identities.2.2.2.1,
   sm_and_5d_kk_gauge_beta_identities.2.2.2.2,
   bulk_fermions_preserve_coupling_differences⟩

end GaugeBetaFunctionsAndSplittingInvariance

/-! ## Registered Rung-2 NodeMeta Entries (1-for-1 with the 4 Headline Theorems) -/

section RegisteredNodes

def node_four_diamond_s5_dim4_lorentz_protection : NodeMeta :=
  { decl := ``four_diamond_s5_dim4_lorentz_protection,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 4D zero-sum hyperplane H4Submodule ⊂ ℝ⁵ (with explicit orthogonal basis h4BasisVec and equivalence h4EquivFin4 : H₄ ≃ₗ[ℝ] (Fin 4 → ℝ)); integer-scaled 4-simplex bonds bond4R a j = if j = a then 4 else -1 and rank-2 tensor bond4Rank2Tensor; S₅ permutation matrices permMat5 and intrinsic H₄ representation permH4; contrast groups O_h × ℤ₂ (ohTimeGen on ℝ⁴) and coordinate-4-fixing S₄ ⊂ S₅ on H₄",
      "SCOPE: proves Module.finrank ℝ H4Submodule = 4, bond4R zero-sum & exact dot products (20 on diag, -5 off-diag, cosine ratio -1/4), bond4Rank2Tensor = 25 • id on H₄; proves any S₅-invariant (equivalently transposition-invariant) 5×5 matrix has entry form (if i=j then a else b) and restricts to (T 0 0 - T 0 1) • id on H₄; proves EVERY intrinsic S₅-equivariant endomorphism f : H₄ →ₗ[ℝ] H₄ is c • id with Module.finrank ℝ s5InvariantEndH4 = 1 (exact dim-4 Lorentz protection, zero velocity anisotropy); contrasts against O_h × ℤ₂ on ℝ⁴ (diag(c_s, c_s, c_s, c_t), Module.finrank = 2, anisotropic witness diag(1, 1, 1, 2)) and S₄ ⊂ S₅ on H₄ (explicit non-scalar witness); does NOT prove dynamical Wick rotation or evaluate lattice loop integrals"
    ],
    title := "4D 4-DIAMOND (z = 5) REGULAR 4-SIMPLEX GEOMETRY & EXACT S₅ DIM-4 LORENTZ PROTECTION (finrank = 1, κ_LIV ≡ 0 VS. O_h × ℤ₂ / S₄ ANISOTROPY)",
    paper := "Foundation/Rung2_Matter_3D/FourDiamondA4Su5AndRouteDPrimeGaugeSplit.lean (Module 44, Part 1)" }

def node_four_diamond_girth6_chair_hexagon_and_hopping_expansion : NodeMeta :=
  { decl := ``four_diamond_girth6_chair_hexagon_and_hopping_expansion,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: integer 4-diamond bond vectors bond4Z a j = if j = a then 4 else -1 in the zero-sum 4D lattice ℤ⁵; arbitrary U(1) Peierls bond phases phase : (Fin 5 → ℤ) → Fin 5 → ℝ; site-tracked walk fluxes walkFlux2_4d, walkFlux4_4d, walkFlux6_4d, chairHex4Flux; uniform-field Landau-gauge witness landauPhase4",
      "SCOPE: proves exact dot-product indicator 25·1_{u=x} - 5, mod-5 exclusion of ALL odd closed walks (general 2m + 1 and lengths 1, 3, 5), nonexistence of non-backtracking closed 4-walks (girth = 6), complete classification of non-backtracking closed 6-walks as chair hexagons (a, b, c, a, b, c), exact combinatorics (60 oriented, 30 canonical unoriented simple 6-cycles with injective vertices and pairwise distinct 6-vertex sets in ℤ⁵, 12 per bond); proves identically zero Peierls flux (exp(i Φ) = 1) for ALL closed 2-walks, ALL closed 4-walks, and ALL backtracking closed 6-walks for EVERY gauge field; proves exact reversal negation, strict local U(1) gauge invariance, exact 60 → 30 pairing ∑_{60} exp(i Φ) = ∑_{30} 2 cos Φ, and explicit Landau-gauge witness (0, 2, 1) ∈ unorientedChairHex4 with chairHex4Flux (landauPhase4 B) x 0 2 1 = 25 B (≠ 0 and cos < 1 at B = π/25); does NOT construct the infinite-volume functional determinant -ln det(1 - κ H[U])"
    ],
    title := "EXACT 4D 4-DIAMOND (z = 5) GIRTH-6 60 / 30 / 12 CHAIR-HEXAGON CLASSIFICATION, κ¹..κ⁵ HOPPING GAUGE INDEPENDENCE & 60 → 30 2 cos Φ FLUX AT κ⁶",
    paper := "Foundation/Rung2_Matter_3D/FourDiamondA4Su5AndRouteDPrimeGaugeSplit.lean (Module 44, Part 2)" }

def node_su5_a4_roots_hypercharge_centralizer_and_weinberg_angle : NodeMeta :=
  { decl := ``su5_a4_roots_hypercharge_centralizer_and_weinberg_angle,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 5×5 complex matrices M₅(ℂ) with compact real Lie algebra su(5) = IsInSU5; traceless hypercharge generator genY5 = diag(-1/3, -1/3, -1/3, 1/2, 1/2), weak isospin generators weakT1, weakT2, genT3 = diag(0, 0, 0, 1/2, -1/2), and electric charge genQ5 = genT3 + genY5; A₄ elementary root matrices rootMatrix5 i j (20 ordered roots a4Roots) and 12-element real basis smBasis5 of su5CentralizerYSubmodule",
      "SCOPE: proves genY5 is traceless Hermitian with i·genY5 ∈ su(5); proves exact A₄ root decomposition 20 = 6 + 2 + 12 under ad_{genY5} (6 color roots with charge 0, 2 weak roots with charge 0, 12 leptoquark X, Y roots with charges ±5/6); proves exact centralizer of genY5 in sl(5, ℂ) is block-diagonal (3×3) ⊕ (2×2) and uniquely decomposes as sl(3)_c ⊕ sl(2)_L ⊕ ℂ·genY5; proves compact su(5) centralizer su5CentralizerYSubmodule has exact real dimension Module.finrank = 12 (8 + 3 + 1) with explicit ℝ-basis smBasis5 and explicit non-Abelian su(2)_L triple (weakT1, weakT2, genT3) commuting with both genY5 and all color-block matrices (curing Module 43's SU(4) rank-3 obstruction); proves Tr(T₃²) = 1/2, Tr(Y²) = 5/6, Tr(T₃ Y) = 0, Tr(Q²) = 4/3, k_Y = 5/3, and sin²θ_W^GUT = 1/(1 + k_Y) = Tr(T₃²)/Tr(Q²) = 3/8; does NOT derive dynamical SU(5) symmetry breaking or proton-decay phenomenology"
    ],
    title := "EXACT A₄ = SU(5) ROOT DECOMPOSITION (6 + 2 + 12 = 20), HYPERCHARGE CENTRALIZER = su(3)_c ⊕ su(2)_L ⊕ u(1)_Y (finrank = 12, CURING SU(4) OBSTRUCTION) & sin²θ_W^GUT = 3 / 8",
    paper := "Foundation/Rung2_Matter_3D/FourDiamondA4Su5AndRouteDPrimeGaugeSplit.lean (Module 44, Part 3)" }

def node_sm_5d_kk_gauge_beta_and_universal_fermion_splitting_invariance : NodeMeta :=
  { decl := ``sm_5d_kk_gauge_beta_and_universal_fermion_splitting_invariance,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 1-loop 4D SM beta formula beta1Loop4D over ℚ built from Casimirs casimirSM = ![0, 2, 3], Higgs Dynkin indices dynkinHiggsSM, and Module 43's 1-generation Weyl Dynkin sums sumY2_1gen, sumT2_1gen, sumT3_1gen (dynkinWeyl1GenSM); 5D KK gauge + eaten A₅ scalar beta function bKK_gauge C₂ = -(11/3) C₂ + (1/6) C₂; general 1-loop 4D + 5D KK running map invAlphaRun over ℝ",
      "SCOPE: proves dynkinWeyl1GenSM i = 2 (riding Module 43's sm_one_gen_dynkin_universality), b1_SM = 41/10, b2_SM = -19/6, b3_SM = -7, B_4D = (b₂ - b₃)/(b₁ - b₂) = 115/218 and reciprocal (b₁ - b₂)/(b₂ - b₃) = 218/115; proves bKK_gauge C₂ = -(7/2) C₂ evaluating to (0, -7, -21/2) (strict Casimir anti-screening in ratio 0 : 2 : 3), B_KK = (bKK₂ - bKK₃)/(bKK₁ - bKK₂) = 1/2 (reciprocal 2), and B_KK < B_4D (1/2 < 115/218); proves universal bulk SM fermion generations produce identical beta shifts across all three gauge factors; proves ANY universal shift (Δb₄, Δb_KK) leaves EVERY pairwise coupling difference 1/α_i(Λ) - 1/α_j(Λ) and the exact 3-coupling unification locus strictly invariant while shifting all three couplings by the common UV offset -(Δb₄·t + Δb_KK·logKK); does NOT perform numerical 2-loop RG integration or fix M_c"
    ],
    title := "EXACT 4D SM & 5D KK GAUGE BETA-FUNCTION IDENTITIES (bKK_gauge = -(7/2) C₂ = (0, -7, -21/2), B_KK = 1/2 < B_4D = 115/218) & UNIVERSAL-FERMION SPLITTING-INVARIANCE",
    paper := "Foundation/Rung2_Matter_3D/FourDiamondA4Su5AndRouteDPrimeGaugeSplit.lean (Module 44, Part 4)" }

end RegisteredNodes

end Foundation.Rung2.FourDiamondA4Su5AndRouteDPrimeGaugeSplit
