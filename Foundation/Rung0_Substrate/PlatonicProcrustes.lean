/-
Rung 0 (substrate) — Gram-Matrix Rigidity (Exact Platonic Rotation on the Span),
Orthogonal Procrustes Global Optimality, Partial-Isometry Frobenius Scale Optimality,
and Multi-Model Centroid 1/M Orthogonal-Noise Contraction.

This module proves the core geometric theorems underlying *The Platonic Rotation*,
*Plato's Key*, and *The Platonic Centroid*:

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta only, zero `sorry`):
1. `gram_invariant_of_linearIsometryEquiv` & `dist_invariant_of_linearIsometryEquiv`:
   Every orthogonal linear isometry preserves all pairwise inner products (the Gram matrix)
   and all pairwise Euclidean distances.
2. `platonic_rotation_exists_on_span` & `platonic_rotation_unique_on_span` (Gram Rigidity):
   Conversely, if two point clouds `a : ι → E` and `b : ι → F` in real inner-product spaces
   have identical Gram matrices (`∀ i j, ⟪a i, a j⟫ = ⟪b i, b j⟫`), there exists a UNIQUE
   linear isometry equivalence `R : span(range a) ≃ₗᵢ[ℝ] span(range b)` mapping `a i ↦ b i`
   for every `i`.
3. `frobSq_sub_eq_add_sub_two_trace`, `orthogonal_diag_le_one`,
   `trace_mul_svd_le_sum_sv`, and `orthogonal_procrustes_optimal`:
   Exact Orthogonal Procrustes Global Optimality over `O(d)`. Whenever `Bᵀ * A = U * diag(σ) * Vᵀ`
   with `U, V ∈ O(d)` and `σ ≥ 0`, EVERY orthogonal matrix `Q ∈ O(d)` satisfies
   `‖A (U Vᵀ)ᵀ - B‖_F² ≤ ‖A Qᵀ - B‖_F²`.
4. `sqError_scale_identity`, `optimal_scale_minimizes_sqError`, &
   `frobenius_scale_matches_energy`:
   Exact closed-form optimal scalar `s* = (∑ ⟪x_i, y_i⟫) / (∑ ‖x_i‖²)` and Frobenius energy
   matching scalar `s_F = √(∑ ‖y_i‖² / ∑ ‖x_i‖²)` where `x_i = R(a_i)` uses the projected norm
   (strictly required for rank-truncated partial isometries).
5. `centroid_orthogonal_noise_contraction` & `centroid_strictly_beats_single_donor`:
   When `M ≥ 1` aligned donors observe a clean Platonic key `c` plus pairwise-orthogonal
   idiosyncratic noise `e_m` of squared norm `σ²`, the unweighted centroid achieves exact
   squared error `σ² / M`, strictly beating every single donor for every `M ≥ 2` and `σ² > 0`.

HARD BOUNDARY (do not round up):
- Proves exact geometric, algebraic, and optimization laws. Does NOT prove that empirically
  SGD-trained neural networks converge to identical Gram matrices or have strictly orthogonal
  idiosyncratic errors across architectures.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PlatonicProcrustes

open Foundation.Meta Finset Matrix
open scoped BigOperators RealInnerProductSpace

/-! ## 1. Gram-Matrix Invariance & Rigidity (Exact Platonic Rotation on the Span) -/

section GramRigidity

variable {ι E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- Every linear isometry equivalence preserves the entire pairwise Gram matrix. -/
theorem gram_invariant_of_linearIsometryEquiv (R : E ≃ₗᵢ[ℝ] F) (a : ι → E) (i j : ι) :
    inner ℝ (R (a i)) (R (a j)) = inner ℝ (a i) (a j) :=
  R.inner_map_map (a i) (a j)

/-- Every linear isometry equivalence preserves all pairwise Euclidean distances. -/
theorem dist_invariant_of_linearIsometryEquiv (R : E ≃ₗᵢ[ℝ] F) (a : ι → E) (i j : ι) :
    dist (R (a i)) (R (a j)) = dist (a i) (a j) :=
  R.isometry.dist_eq (a i) (a j)

/-- Equal Gram matrices force identical inner products on all finite linear combinations. -/
theorem inner_finsupp_eq_of_gram_eq
    {a : ι → E} {b : ι → F}
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b i) (b j))
    (c d : ι →₀ ℝ) :
    inner ℝ (Finsupp.linearCombination ℝ a c) (Finsupp.linearCombination ℝ a d) =
      inner ℝ (Finsupp.linearCombination ℝ b c) (Finsupp.linearCombination ℝ b d) := by
  simp only [Finsupp.linearCombination_apply, Finsupp.sum]
  rw [sum_inner, sum_inner]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [inner_sum, inner_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [inner_smul_left, inner_smul_right, conj_trivial, hgram i j]

/-- Equal Gram matrices force identical squared norms on all finite linear combinations. -/
theorem norm_sq_finsupp_eq_of_gram_eq
    {a : ι → E} {b : ι → F}
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b i) (b j))
    (c : ι →₀ ℝ) :
    ‖Finsupp.linearCombination ℝ a c‖ ^ 2 = ‖Finsupp.linearCombination ℝ b c‖ ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, ← real_inner_self_eq_norm_sq]
  exact inner_finsupp_eq_of_gram_eq hgram c c

/-- Equal Gram matrices force identical norms on all finite linear combinations. -/
theorem norm_finsupp_eq_of_gram_eq
    {a : ι → E} {b : ι → F}
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b i) (b j))
    (c : ι →₀ ℝ) :
    ‖Finsupp.linearCombination ℝ a c‖ = ‖Finsupp.linearCombination ℝ b c‖ := by
  have hsq := norm_sq_finsupp_eq_of_gram_eq hgram c
  nlinarith [norm_nonneg (Finsupp.linearCombination ℝ a c),
             norm_nonneg (Finsupp.linearCombination ℝ b c)]

/-- Equal Gram matrices preserve linear dependence relations identically. -/
theorem linearComb_eq_zero_iff_of_gram_eq
    {a : ι → E} {b : ι → F}
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b i) (b j))
    (c : ι →₀ ℝ) :
    Finsupp.linearCombination ℝ a c = 0 ↔ Finsupp.linearCombination ℝ b c = 0 := by
  constructor
  · intro h
    rw [← norm_eq_zero] at h ⊢
    rwa [← norm_finsupp_eq_of_gram_eq hgram c]
  · intro h
    rw [← norm_eq_zero] at h ⊢
    rwa [norm_finsupp_eq_of_gram_eq hgram c]

private lemma exists_finsupp_of_mem_span_range {a : ι → E}
    (x : Submodule.span ℝ (Set.range a)) :
    ∃ c : ι →₀ ℝ, Finsupp.linearCombination ℝ a c = x.1 := by
  have hx : x.1 ∈ LinearMap.range (Finsupp.linearCombination ℝ a) := by
    rw [Finsupp.range_linearCombination]
    exact x.2
  exact hx

/-- **Gram-Matrix Rigidity (Existence of Exact Platonic Rotation on the Span).**
If two representations `a : ι → E` and `b : ι → F` have identical Gram matrices
(`∀ i j, ⟪a i, a j⟫ = ⟪b i, b j⟫`), then there exists a linear isometry equivalence
`R : span(range a) ≃ₗᵢ[ℝ] span(range b)` sending every `a i` to `b i`. -/
theorem platonic_rotation_exists_on_span
    (a : ι → E) (b : ι → F)
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b i) (b j)) :
    ∃ R : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b),
      ∀ i, (R ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩).1 = b i := by
  classical
  let toFun : Submodule.span ℝ (Set.range a) → Submodule.span ℝ (Set.range b) := fun x =>
    let c := (exists_finsupp_of_mem_span_range x).choose
    ⟨Finsupp.linearCombination ℝ b c, by
      rw [← Finsupp.range_linearCombination]
      exact ⟨c, rfl⟩⟩
  have htoFun_spec : ∀ (c : ι →₀ ℝ) (x : Submodule.span ℝ (Set.range a)),
      Finsupp.linearCombination ℝ a c = x.1 →
      (toFun x).1 = Finsupp.linearCombination ℝ b c := by
    intro c x hc
    dsimp only [toFun]
    set c₀ := (exists_finsupp_of_mem_span_range x).choose
    have hc₀ : Finsupp.linearCombination ℝ a c₀ = x.1 :=
      (exists_finsupp_of_mem_span_range x).choose_spec
    have hdiff : Finsupp.linearCombination ℝ a (c₀ - c) = 0 := by
      rw [map_sub, hc₀, hc, sub_self]
    have hdiffb : Finsupp.linearCombination ℝ b (c₀ - c) = 0 :=
      (linearComb_eq_zero_iff_of_gram_eq hgram (c₀ - c)).mp hdiff
    rw [map_sub] at hdiffb
    exact sub_eq_zero.mp hdiffb

  have hgram_symm : ∀ i j, inner ℝ (b i) (b j) = inner ℝ (a i) (a j) :=
    fun i j => (hgram i j).symm
  let invFun : Submodule.span ℝ (Set.range b) → Submodule.span ℝ (Set.range a) := fun y =>
    let c := (exists_finsupp_of_mem_span_range y).choose
    ⟨Finsupp.linearCombination ℝ a c, by
      rw [← Finsupp.range_linearCombination]
      exact ⟨c, rfl⟩⟩
  have hinvFun_spec : ∀ (c : ι →₀ ℝ) (y : Submodule.span ℝ (Set.range b)),
      Finsupp.linearCombination ℝ b c = y.1 →
      (invFun y).1 = Finsupp.linearCombination ℝ a c := by
    intro c y hc
    dsimp only [invFun]
    set c₀ := (exists_finsupp_of_mem_span_range y).choose
    have hc₀ : Finsupp.linearCombination ℝ b c₀ = y.1 :=
      (exists_finsupp_of_mem_span_range y).choose_spec
    have hdiff : Finsupp.linearCombination ℝ b (c₀ - c) = 0 := by
      rw [map_sub, hc₀, hc, sub_self]
    have hdiffa : Finsupp.linearCombination ℝ a (c₀ - c) = 0 :=
      (linearComb_eq_zero_iff_of_gram_eq hgram_symm (c₀ - c)).mp hdiff
    rw [map_sub] at hdiffa
    exact sub_eq_zero.mp hdiffa

  let R : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b) :=
    { toFun := toFun
      invFun := invFun
      map_add' := fun x y => by
        obtain ⟨cx, hcx⟩ := exists_finsupp_of_mem_span_range x
        obtain ⟨cy, hcy⟩ := exists_finsupp_of_mem_span_range y
        apply Subtype.ext
        have hxy : Finsupp.linearCombination ℝ a (cx + cy) = (x + y).1 := by
          rw [map_add, hcx, hcy]; rfl
        rw [htoFun_spec (cx + cy) (x + y) hxy, map_add,
            ← htoFun_spec cx x hcx, ← htoFun_spec cy y hcy]
        rfl
      map_smul' := fun r x => by
        obtain ⟨cx, hcx⟩ := exists_finsupp_of_mem_span_range x
        apply Subtype.ext
        have hrx : Finsupp.linearCombination ℝ a (r • cx) = (r • x).1 := by
          rw [map_smul, hcx]; rfl
        rw [htoFun_spec (r • cx) (r • x) hrx, map_smul, ← htoFun_spec cx x hcx]
        rfl
      left_inv := fun x => by
        obtain ⟨cx, hcx⟩ := exists_finsupp_of_mem_span_range x
        apply Subtype.ext
        have htx : Finsupp.linearCombination ℝ b cx = (toFun x).1 :=
          (htoFun_spec cx x hcx).symm
        rw [hinvFun_spec cx (toFun x) htx, hcx]
      right_inv := fun y => by
        obtain ⟨cy, hcy⟩ := exists_finsupp_of_mem_span_range y
        apply Subtype.ext
        have hty : Finsupp.linearCombination ℝ a cy = (invFun y).1 :=
          (hinvFun_spec cy y hcy).symm
        rw [htoFun_spec cy (invFun y) hty, hcy]
      norm_map' := fun x => by
        obtain ⟨cx, hcx⟩ := exists_finsupp_of_mem_span_range x
        change ‖(toFun x).1‖ = ‖x.1‖
        rw [htoFun_spec cx x hcx, ← hcx]
        exact (norm_finsupp_eq_of_gram_eq hgram cx).symm }

  refine ⟨R, fun i => ?_⟩
  have hsingle : Finsupp.linearCombination ℝ a (Finsupp.single i (1 : ℝ)) = a i := by
    simp
  have hres := htoFun_spec (Finsupp.single i 1) ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩ hsingle
  change (toFun ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩).1 = b i
  simpa using hres

/-- **Uniqueness of the Platonic Rotation on the Span.**
Any two linear isometries between `span(range a)` and `span(range b)` that agree on all
generators `a i` are identically equal everywhere on the span. -/
theorem platonic_rotation_unique_on_span
    (a : ι → E) (b : ι → F)
    (R₁ R₂ : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b))
    (h1 : ∀ i, (R₁ ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩).1 = b i)
    (h2 : ∀ i, (R₂ ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩).1 = b i) :
    R₁ = R₂ := by
  ext x
  obtain ⟨c, hc⟩ := exists_finsupp_of_mem_span_range x
  have hx : x = Finsupp.linearCombination ℝ (fun i => (⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩ : Submodule.span ℝ (Set.range a))) c := by
    apply Subtype.ext
    simpa [Finsupp.linearCombination_apply, Finsupp.sum] using hc.symm
  rw [hx]
  simp only [Finsupp.linearCombination_apply, Finsupp.sum, map_sum, map_smul]
  have heq : ∀ i, R₁ ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩ = R₂ ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩ := by
    intro i
    apply Subtype.ext
    rw [h1 i, h2 i]
  simp only [heq]

end GramRigidity

/-! ## 2. Exact Orthogonal Procrustes Global Optimality over `O(d)` -/

section OrthogonalProcrustes

variable {n d : ℕ}

/-- Real orthogonal matrix predicate: `Qᵀ * Q = 1 ∧ Q * Qᵀ = 1`. -/
def IsOrthogonal (Q : Matrix (Fin d) (Fin d) ℝ) : Prop :=
  Qᵀ * Q = 1 ∧ Q * Qᵀ = 1

/-- The product `U * Vᵀ` of two orthogonal matrices is orthogonal. -/
theorem isOrthogonal_mul_transpose
    {U V : Matrix (Fin d) (Fin d) ℝ} (hU : IsOrthogonal U) (hV : IsOrthogonal V) :
    IsOrthogonal (U * Vᵀ) := by
  constructor
  · calc (U * Vᵀ)ᵀ * (U * Vᵀ)
        = V * (Uᵀ * U) * Vᵀ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = V * 1 * Vᵀ := by rw [hU.1]
      _ = V * Vᵀ := by simp
      _ = 1 := hV.2
  · calc (U * Vᵀ) * (U * Vᵀ)ᵀ
        = U * (Vᵀ * V) * Uᵀ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = U * 1 * Uᵀ := by rw [hV.1]
      _ = U * Uᵀ := by simp
      _ = 1 := hU.2

/-- Squared Frobenius norm of an `n × d` real matrix: `‖X‖_F² = ∑ i, ∑ j, (X i j)²`. -/
def frobSq (X : Matrix (Fin n) (Fin d) ℝ) : ℝ :=
  ∑ i : Fin n, ∑ j : Fin d, (X i j) ^ 2

/-- Squared Frobenius norm equals the trace of `Xᵀ * X`. -/
theorem frobSq_eq_trace_transpose_mul (X : Matrix (Fin n) (Fin d) ℝ) :
    frobSq X = Matrix.trace (Xᵀ * X) := by
  simp only [frobSq, Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
  ring

/-- Right-multiplying by an orthogonal matrix `Qᵀ` preserves squared Frobenius norm. -/
theorem frobSq_mul_transpose_orthogonal
    (A : Matrix (Fin n) (Fin d) ℝ) {Q : Matrix (Fin d) (Fin d) ℝ}
    (hQ : IsOrthogonal Q) :
    frobSq (A * Qᵀ) = frobSq A := by
  rw [frobSq_eq_trace_transpose_mul, frobSq_eq_trace_transpose_mul]
  have h1 : (A * Qᵀ)ᵀ * (A * Qᵀ) = Q * (Aᵀ * A) * Qᵀ := by
    simp [Matrix.transpose_mul, Matrix.mul_assoc]
  rw [h1, Matrix.trace_mul_cycle, hQ.1, Matrix.one_mul]

/-- **Exact Frobenius–Trace Expansion for Orthogonal Procrustes.**
For any orthogonal matrix `Q`,
  `‖A Qᵀ - B‖_F² = ‖A‖_F² + ‖B‖_F² - 2 * tr(Qᵀ * (Bᵀ * A))`. -/
theorem frobSq_sub_eq_add_sub_two_trace
    (A B : Matrix (Fin n) (Fin d) ℝ) {Q : Matrix (Fin d) (Fin d) ℝ}
    (hQ : IsOrthogonal Q) :
    frobSq (A * Qᵀ - B) = frobSq A + frobSq B - 2 * Matrix.trace (Qᵀ * (Bᵀ * A)) := by
  have hexp : frobSq (A * Qᵀ - B) =
      frobSq (A * Qᵀ) + frobSq B - 2 * ∑ i : Fin n, ∑ j : Fin d, (A * Qᵀ) i j * B i j := by
    simp only [frobSq, Matrix.sub_apply]
    have hpt : ∀ i j, ((A * Qᵀ) i j - B i j) ^ 2 =
        (A * Qᵀ) i j ^ 2 + B i j ^ 2 - 2 * ((A * Qᵀ) i j * B i j) := fun i j => by ring
    simp_rw [hpt, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
  rw [hexp, frobSq_mul_transpose_orthogonal A hQ]
  congr 1
  congr 1
  have hcross : ∑ i : Fin n, ∑ j : Fin d, (A * Qᵀ) i j * B i j =
      Matrix.trace (Bᵀ * (A * Qᵀ)) := by
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
    ring
  rw [hcross, ← Matrix.mul_assoc, Matrix.trace_mul_comm]

/-- Every diagonal entry of an orthogonal matrix satisfies `W k k ≤ 1`. -/
theorem orthogonal_diag_le_one
    {W : Matrix (Fin d) (Fin d) ℝ} (hW : W * Wᵀ = 1) (k : Fin d) :
    W k k ≤ 1 := by
  have hrow : ∑ j : Fin d, (W k j) ^ 2 = 1 := by
    have hkk := congrArg (fun M : Matrix (Fin d) (Fin d) ℝ => M k k) hW
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Matrix.one_apply_eq] at hkk
    convert hkk using 1
    refine Finset.sum_congr rfl fun j _ => by ring
  have hsq_le : (W k k) ^ 2 ≤ 1 := by
    rw [← hrow]
    exact Finset.single_le_sum (fun j _ => sq_nonneg (W k j)) (Finset.mem_univ k)
  nlinarith

/-- **Von Neumann SVD Trace Upper Bound.**
For orthogonal `U, V, Q` and nonnegative singular values `σ ≥ 0`,
  `tr(Qᵀ * (U * diag(σ) * Vᵀ)) ≤ ∑ k, σ k`. -/
theorem trace_mul_svd_le_sum_sv
    {U V Q : Matrix (Fin d) (Fin d) ℝ} (σ : Fin d → ℝ)
    (hU : IsOrthogonal U) (hV : IsOrthogonal V) (hQ : IsOrthogonal Q)
    (hσ : ∀ k, 0 ≤ σ k) :
    Matrix.trace (Qᵀ * (U * Matrix.diagonal σ * Vᵀ)) ≤ ∑ k : Fin d, σ k := by
  let W : Matrix (Fin d) (Fin d) ℝ := Vᵀ * Qᵀ * U
  have hW : W * Wᵀ = 1 := by
    dsimp only [W]
    calc (Vᵀ * Qᵀ * U) * (Vᵀ * Qᵀ * U)ᵀ
        = Vᵀ * (Qᵀ * (U * Uᵀ) * Q) * V := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = Vᵀ * (Qᵀ * 1 * Q) * V := by rw [hU.2]
      _ = Vᵀ * (Qᵀ * Q) * V := by simp [Matrix.mul_assoc]
      _ = Vᵀ * 1 * V := by rw [hQ.1]
      _ = Vᵀ * V := by simp
      _ = 1 := hV.1
  have htr : Matrix.trace (Qᵀ * (U * Matrix.diagonal σ * Vᵀ)) =
      Matrix.trace (W * Matrix.diagonal σ) := by
    dsimp only [W]
    calc Matrix.trace (Qᵀ * (U * Matrix.diagonal σ * Vᵀ))
        = Matrix.trace ((Qᵀ * U * Matrix.diagonal σ) * Vᵀ) := by simp [Matrix.mul_assoc]
      _ = Matrix.trace (Vᵀ * (Qᵀ * U * Matrix.diagonal σ)) := Matrix.trace_mul_comm _ _
      _ = Matrix.trace ((Vᵀ * Qᵀ * U) * Matrix.diagonal σ) := by simp [Matrix.mul_assoc]
  rw [htr]
  have hdiag : Matrix.trace (W * Matrix.diagonal σ) = ∑ k : Fin d, W k k * σ k := by
    simp [Matrix.trace, Matrix.diag_apply, Matrix.mul_diagonal]
  rw [hdiag]
  refine Finset.sum_le_sum fun k _ => ?_
  have hwk : W k k ≤ 1 := orthogonal_diag_le_one hW k
  nlinarith [hσ k]

/-- Equality is attained at `Q⋆ = U * Vᵀ`. -/
theorem trace_mul_svd_eq_at_UVt
    {U V : Matrix (Fin d) (Fin d) ℝ} (σ : Fin d → ℝ)
    (hU : IsOrthogonal U) (hV : IsOrthogonal V) :
    Matrix.trace ((U * Vᵀ)ᵀ * (U * Matrix.diagonal σ * Vᵀ)) = ∑ k : Fin d, σ k := by
  have h1 : (U * Vᵀ)ᵀ * (U * Matrix.diagonal σ * Vᵀ) =
      (V * Matrix.diagonal σ) * Vᵀ := by
    calc (U * Vᵀ)ᵀ * (U * Matrix.diagonal σ * Vᵀ)
        = V * (Uᵀ * U) * Matrix.diagonal σ * Vᵀ := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = V * 1 * Matrix.diagonal σ * Vᵀ := by rw [hU.1]
      _ = (V * Matrix.diagonal σ) * Vᵀ := by simp [Matrix.mul_assoc]
  rw [h1, Matrix.trace_mul_comm, ← Matrix.mul_assoc, hV.1, Matrix.one_mul]
  simp [Matrix.trace, Matrix.diag_apply, Matrix.diagonal]

/-- **Orthogonal Procrustes Global Optimality Theorem.**
Whenever the cross-covariance `Bᵀ * A` admits a real SVD `Bᵀ * A = U * diag(σ) * Vᵀ`
with orthogonal `U, V ∈ O(d)` and `σ ≥ 0`, the closed-form rotation `Q⋆ = U * Vᵀ` is a
**global minimizer** of the squared Frobenius alignment error `‖A Qᵀ - B‖_F²` over all
orthogonal matrices `Q ∈ O(d)`. -/
theorem orthogonal_procrustes_optimal
    (A B : Matrix (Fin n) (Fin d) ℝ)
    {U V Q : Matrix (Fin d) (Fin d) ℝ} (σ : Fin d → ℝ)
    (hU : IsOrthogonal U) (hV : IsOrthogonal V) (hQ : IsOrthogonal Q)
    (hσ : ∀ k, 0 ≤ σ k)
    (hSVD : Bᵀ * A = U * Matrix.diagonal σ * Vᵀ) :
    frobSq (A * (U * Vᵀ)ᵀ - B) ≤ frobSq (A * Qᵀ - B) := by
  have hUV : IsOrthogonal (U * Vᵀ) := isOrthogonal_mul_transpose hU hV
  rw [frobSq_sub_eq_add_sub_two_trace A B hUV, frobSq_sub_eq_add_sub_two_trace A B hQ, hSVD]
  rw [trace_mul_svd_eq_at_UVt σ hU hV]
  have hle := trace_mul_svd_le_sum_sv σ hU hV hQ hσ
  linarith

end OrthogonalProcrustes

/-! ## 3. Exact Scalar Scale Optimality (Partial-Isometry Norm) & 1/M Centroid Denoising -/

section ScaleAndCentroid

variable {ι E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Exact Completing-the-Square Identity for Global Scalar Scaling.**
Here `x i` represents the rotated or partial-isometry-mapped donor key `R(a_i)`
(whose norm `‖R(a_i)‖` can be strictly smaller than `‖a_i‖` when `R` is rank-truncated!). -/
theorem sqError_scale_identity
    (S : Finset ι) (x y : ι → E) (s : ℝ)
    (hpos : 0 < ∑ i ∈ S, ‖x i‖ ^ 2) :
    let s_star := (∑ i ∈ S, inner ℝ (x i) (y i)) / (∑ i ∈ S, ‖x i‖ ^ 2)
    ∑ i ∈ S, ‖s • x i - y i‖ ^ 2 =
      (∑ i ∈ S, ‖x i‖ ^ 2) * (s - s_star) ^ 2 + ∑ i ∈ S, ‖s_star • x i - y i‖ ^ 2 := by
  intro s_star
  have hne : (∑ i ∈ S, ‖x i‖ ^ 2) ≠ 0 := ne_of_gt hpos
  have hexp : ∀ t : ℝ, ∑ i ∈ S, ‖t • x i - y i‖ ^ 2 =
      t ^ 2 * (∑ i ∈ S, ‖x i‖ ^ 2) - 2 * t * (∑ i ∈ S, inner ℝ (x i) (y i)) + ∑ i ∈ S, ‖y i‖ ^ 2 := by
    intro t
    have hpt : ∀ i, ‖t • x i - y i‖ ^ 2 =
        t ^ 2 * ‖x i‖ ^ 2 - 2 * t * inner ℝ (x i) (y i) + ‖y i‖ ^ 2 := by
      intro i
      rw [norm_sub_sq_real, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs, inner_smul_left]
      simp
      ring
    simp_rw [hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
  rw [hexp s, hexp s_star]
  have hmul : s_star * (∑ i ∈ S, ‖x i‖ ^ 2) = ∑ i ∈ S, inner ℝ (x i) (y i) :=
    div_mul_cancel₀ _ hne
  rw [← hmul]
  ring

/-- **Closed-Form Optimal Scale Minimizes Squared Alignment Error.**
For every scalar `s : ℝ`, `s* = (∑ ⟪x_i, y_i⟫) / (∑ ‖x_i‖²)` globally minimizes
`∑ ‖s • x_i - y_i‖²` (using strictly the mapped norm `∑ ‖x_i‖² = ‖Ac Rᵀ‖_F²`). -/
theorem optimal_scale_minimizes_sqError
    (S : Finset ι) (x y : ι → E) (s : ℝ)
    (hpos : 0 < ∑ i ∈ S, ‖x i‖ ^ 2) :
    let s_star := (∑ i ∈ S, inner ℝ (x i) (y i)) / (∑ i ∈ S, ‖x i‖ ^ 2)
    ∑ i ∈ S, ‖s_star • x i - y i‖ ^ 2 ≤ ∑ i ∈ S, ‖s • x i - y i‖ ^ 2 := by
  intro s_star
  rw [sqError_scale_identity S x y s hpos]
  have hnonneg : 0 ≤ (∑ i ∈ S, ‖x i‖ ^ 2) * (s - s_star) ^ 2 :=
    mul_nonneg (le_of_lt hpos) (sq_nonneg _)
  linarith

/-- **Exact Frobenius Energy-Matching Scale.**
Setting `s_F = √((∑ ‖y_i‖²) / (∑ ‖x_i‖²))` matches total squared Frobenius energy
`∑ ‖s_F • x_i‖² = ∑ ‖y_i‖²` identically. -/
theorem frobenius_scale_matches_energy
    (S : Finset ι) (x y : ι → E)
    (hx : 0 < ∑ i ∈ S, ‖x i‖ ^ 2) :
    let s_F := Real.sqrt ((∑ i ∈ S, ‖y i‖ ^ 2) / (∑ i ∈ S, ‖x i‖ ^ 2))
    ∑ i ∈ S, ‖s_F • x i‖ ^ 2 = ∑ i ∈ S, ‖y i‖ ^ 2 := by
  intro s_F
  have hy_nonneg : 0 ≤ ∑ i ∈ S, ‖y i‖ ^ 2 :=
    Finset.sum_nonneg fun i _ => sq_nonneg _
  have hdiv_nonneg : 0 ≤ (∑ i ∈ S, ‖y i‖ ^ 2) / (∑ i ∈ S, ‖x i‖ ^ 2) :=
    div_nonneg hy_nonneg (le_of_lt hx)
  have hpt : ∀ i, ‖s_F • x i‖ ^ 2 = s_F ^ 2 * ‖x i‖ ^ 2 := by
    intro i
    rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  simp_rw [hpt, ← Finset.mul_sum]
  dsimp only [s_F]
  rw [Real.sq_sqrt hdiv_nonneg, div_mul_cancel₀ _ (ne_of_gt hx)]

/-- **Exact `1 / M` Pythagorean Multi-Model Centroid Denoising Law.**
Suppose `M ≥ 1` aligned donors observe the shared Platonic key `c` plus pairwise-orthogonal
idiosyncratic errors `e : Fin M → E` (`∀ i ≠ j, ⟪e i, e j⟫ = 0`) of equal squared norm
`‖e i‖² = σ²`. Then the unweighted centroid `c_hat = (1 / M) • ∑ i, (c + e i)` has exact
squared error `‖c_hat - c‖² = σ² / M`. -/
theorem centroid_orthogonal_noise_contraction
    {M : ℕ} (hM : 0 < M) (c : E) (e : Fin M → E) (σsq : ℝ)
    (horth : ∀ i j : Fin M, i ≠ j → inner ℝ (e i) (e j) = 0)
    (hnorm : ∀ i : Fin M, ‖e i‖ ^ 2 = σsq) :
    ‖((1 / (M : ℝ)) • ∑ i : Fin M, (c + e i)) - c‖ ^ 2 = σsq / (M : ℝ) := by
  have hM_ne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hM)
  have hdiff : ((1 / (M : ℝ)) • ∑ i : Fin M, (c + e i)) - c =
      (1 / (M : ℝ)) • ∑ i : Fin M, e i := by
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        ← Nat.cast_smul_eq_nsmul ℝ, smul_add, smul_smul, one_div_mul_cancel hM_ne, one_smul,
        add_sub_cancel_left]
  rw [hdiff, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  have hsum_sq : ‖∑ i : Fin M, e i‖ ^ 2 = (M : ℝ) * σsq := by
    rw [← real_inner_self_eq_norm_sq, sum_inner]
    have hrow : ∀ i : Fin M, inner ℝ (e i) (∑ j : Fin M, e j) = σsq := by
      intro i
      rw [inner_sum]
      rw [Finset.sum_eq_single i]
      · rw [real_inner_self_eq_norm_sq, hnorm i]
      · intro j _ hji
        exact horth i j hji.symm
      · intro hi
        exact absurd (Finset.mem_univ i) hi
    simp_rw [hrow, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [hsum_sq]
  field_simp [hM_ne]

/-- For `M ≥ 2` and positive noise `σ² > 0`, the multi-model centroid strictly beats
every single donor's squared error `σ²`. -/
theorem centroid_strictly_beats_single_donor
    {M : ℕ} (hM : 2 ≤ M) (c : E) (e : Fin M → E) (σsq : ℝ)
    (hσ : 0 < σsq)
    (horth : ∀ i j : Fin M, i ≠ j → inner ℝ (e i) (e j) = 0)
    (hnorm : ∀ i : Fin M, ‖e i‖ ^ 2 = σsq) :
    ‖((1 / (M : ℝ)) • ∑ i : Fin M, (c + e i)) - c‖ ^ 2 < σsq := by
  have hMpos : 0 < M := by omega
  rw [centroid_orthogonal_noise_contraction hMpos c e σsq horth hnorm]
  have hMgt : (1 : ℝ) < (M : ℝ) := by
    have : (2 : ℝ) ≤ (M : ℝ) := by exact_mod_cast hM
    linarith
  rw [div_lt_iff₀ (by positivity)]
  nlinarith

end ScaleAndCentroid

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_platonic_rotation_exists_on_span : Foundation.Meta.NodeMeta :=
  { decl := ``platonic_rotation_exists_on_span,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GRAM-MATRIX RIGIDITY (EXACT PLATONIC ROTATION): equal pairwise Gram matrices imply existence of a linear isometry equivalence between the representation spans mapping a_i ↦ b_i",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_platonic_rotation_unique_on_span : Foundation.Meta.NodeMeta :=
  { decl := ``platonic_rotation_unique_on_span,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIQUENESS OF PLATONIC ROTATION ON SPAN: the Gram-rigid linear isometry between spans is unique",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_orthogonal_procrustes_optimal : Foundation.Meta.NodeMeta :=
  { decl := ``orthogonal_procrustes_optimal,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ORTHOGONAL PROCRUSTES GLOBAL OPTIMALITY: for BᵀA = U diag(σ) Vᵀ with σ ≥ 0, Q⋆ = UVᵀ globally minimizes ‖AQᵀ - B‖_F² over all Q ∈ O(d)",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_optimal_scale_minimizes_sqError : Foundation.Meta.NodeMeta :=
  { decl := ``optimal_scale_minimizes_sqError,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT PARTIAL-ISOMETRY SCALE OPTIMALITY: closed-form scalar s* = ∑⟪R a_i, b_i⟫ / ∑‖R a_i‖² minimizes squared alignment error using projected norm",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_centroid_orthogonal_noise_contraction : Foundation.Meta.NodeMeta :=
  { decl := ``centroid_orthogonal_noise_contraction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "MULTI-MODEL CENTROID 1/M DENOISING LAW: averaging M aligned donors with pairwise-orthogonal noise σ² contracts squared error to σ² / M",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

end RegisteredNodes

end Foundation.Rung0.PlatonicProcrustes

#print axioms Foundation.Rung0.PlatonicProcrustes.platonic_rotation_exists_on_span
#print axioms Foundation.Rung0.PlatonicProcrustes.platonic_rotation_unique_on_span
#print axioms Foundation.Rung0.PlatonicProcrustes.orthogonal_procrustes_optimal
#print axioms Foundation.Rung0.PlatonicProcrustes.optimal_scale_minimizes_sqError
#print axioms Foundation.Rung0.PlatonicProcrustes.centroid_orthogonal_noise_contraction
#print axioms Foundation.Rung0.PlatonicProcrustes.centroid_strictly_beats_single_donor
