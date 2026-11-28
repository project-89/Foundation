/-
Rung 0 (substrate) — SEMANTIC MANIFOLD (`Z_math`) ORTHOGONAL TRANSPORT BRIDGE:
EXACT MULTI-HOP ISOMETRY, LINEAR ERROR ACCUMULATION, EXACT RETRIEVAL HORIZON, AND SHARPNESS
(quantitative mathematical bridge between Living Mind transport operators and Zero-NN / `Z_math`).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib):
1. EXACT MULTI-HOP SEMANTIC ISOMETRY:
   * Given a concept space `C` embedded via `z : C → (Fin n → ℝ)`, ground-truth 1-hop relation map
     `step : Rel → C → C`, and orthogonal relational transport operators
     `R : Rel → Matrix (Fin n) (Fin n) ℝ` (`(R r)ᵀ * R r = 1`), define operator-order chain
     composition `relChain R w` and `applyChain step w c` (plus chronological left-to-right
     companions `relChainL R w` and `applyChainL step w c`).
   * `semantic_multihop_exact_of_onehop` (& `semantic_multihop_exact_of_onehop_left`): if every
     1-hop relation is exact (`R r *ᵥ z c = z (step r c)`), then arbitrary-depth chains
     `w : List Rel` are evaluated with exact zero error:
     `relChain R w *ᵥ z c = z (applyChain step w c)`.
   * `semantic_multihop_preserves_dot`: every chain operator `relChain R w` is orthogonal and
     preserves all pairwise semantic inner products (first conjunct) and Euclidean (`ℓ²`)
     distances (second conjunct) identically at arbitrary hop depth `L = w.length`.
2. ORTHOGONAL LINEAR-ERROR ACCUMULATION LAW:
   * `PathLocalErr` & `semantic_multihop_linear_error_bound_local`: assuming ONLY that each
     1-hop transition visited along `w` starting from `c` has Euclidean error `≤ ε`, orthogonal
     transport accumulates error at most linearly in hop depth `L = w.length`:
     `euclidNorm (relChain R w *ᵥ z c - z (applyChain step w c)) ≤ (w.length : ℝ) * ε`.
   * `semantic_multihop_linear_error_bound` (& `semantic_multihop_linear_error_bound_left`):
     global corollary when `∀ r c, euclidNorm (R r *ᵥ z c - z (step r c)) ≤ ε`.
3. EXACT SEMANTIC RETRIEVAL HORIZON THEOREM:
   * `semantic_multihop_exact_retrieval_horizon_local` & `semantic_multihop_exact_retrieval_horizon`
     (& `_left`): if distinct concept embeddings have minimum pairwise Euclidean separation `δ`
     (`∀ c₁ ≠ c₂, δ ≤ euclidNorm (z c₁ - z c₂)`), then for every relation chain `w : List Rel`
     satisfying `(w.length : ℝ) * ε < δ / 2` (with visited 1-hop errors `≤ ε`), the transported
     vector `relChain R w *ᵥ z c` is strictly closer to the true target `z (applyChain step w c)`
     than to every other concept `z c'` (`c' ≠ applyChain step w c`), with nearest-neighbor margin
     at least `δ - 2 * (w.length : ℝ) * ε > 0`.
4. LINEAR-ERROR TIGHTNESS WITNESS (NORM-UNRESTRICTED EMBEDDINGS):
   * `linear_error_bound_sharp_for_any_orth`: for any dimension `n`, orthogonal matrix
     `A : Matrix (Fin n) (Fin n) ℝ` (`Aᵀ * A = 1`), unit vector `u` (`dotProduct u u = 1`, which
     requires `n ≥ 1`), and `ε ≥ 0`, constructs an explicit norm-unrestricted concept chain
     `(C := ℕ, Rel := Unit)` (`‖z k‖ = k * ε`) whose 1-hop error is identically `ε` at every `k`
     and whose `L`-hop error attains `(L : ℝ) * ε` with exact equality for every `L : ℕ`.
   * `linear_error_bound_sharp`: existential sharpness witness for every `n ≥ 1` and `ε ≥ 0`.

SCOPE (honest; do not round up):
- Pure finite-dimensional Euclidean (`ℓ²`) geometry and orthogonal matrix algebra over `ℝ`.
- Note on norms: all distances use the exact Euclidean (`ℓ²`) norm `euclidNorm v = √(dotProduct v v)`,
  which is preserved by orthogonal matrices `Aᵀ * A = 1` (unlike Mathlib's default `ℓ∞` `Pi` norm).
- Note on 1-hop error scope: `semantic_multihop_linear_error_bound` assumes a uniform 1-hop bound
  over all `(r, c)` on total `step`; `semantic_multihop_linear_error_bound_local` and
  `semantic_multihop_exact_retrieval_horizon_local` weaken this to only the `(r, s)` pairs visited
  along `w` from `c`.
- Note on sharpness: the tightness witnesses use norm-unrestricted embeddings (`‖z k‖ = k * ε`).
  On unit-sphere embeddings (`‖z c‖ = 1`), the error is trivially bounded by `2`, so `L * ε` cannot
  be attained once `L * ε > 2`.
- Certifies deterministic worst-case transport bounds; does not estimate empirical `Z_math`
  separation `δ` or empirical 1-hop error `ε` on any dataset.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.SemanticManifoldBridge

open Foundation.Meta
open scoped Matrix BigOperators

/-! ## Euclidean (`ℓ²`) Norm & Orthogonal Isometry Primitives -/

/-- Exact Euclidean (`ℓ²`) norm `√(dotProduct v v)` on `Fin n → ℝ`. -/
noncomputable def euclidNorm {n : ℕ} (v : Fin n → ℝ) : ℝ :=
  Real.sqrt (dotProduct v v)

lemma dotProduct_self_nonneg {n : ℕ} (v : Fin n → ℝ) : 0 ≤ dotProduct v v := by
  unfold dotProduct
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)

lemma euclidNorm_nonneg {n : ℕ} (v : Fin n → ℝ) : 0 ≤ euclidNorm v :=
  Real.sqrt_nonneg _

lemma euclidNorm_sq {n : ℕ} (v : Fin n → ℝ) : euclidNorm v ^ 2 = dotProduct v v :=
  Real.sq_sqrt (dotProduct_self_nonneg v)

lemma euclidNorm_zero {n : ℕ} : euclidNorm (0 : Fin n → ℝ) = 0 := by
  simp [euclidNorm]

lemma euclidNorm_neg {n : ℕ} (v : Fin n → ℝ) : euclidNorm (-v) = euclidNorm v := by
  simp [euclidNorm]

lemma euclidNorm_sub_comm {n : ℕ} (u v : Fin n → ℝ) :
    euclidNorm (u - v) = euclidNorm (v - u) := by
  rw [← euclidNorm_neg, neg_sub]

lemma euclidNorm_smul {n : ℕ} (c : ℝ) (v : Fin n → ℝ) :
    euclidNorm (c • v) = |c| * euclidNorm v := by
  unfold euclidNorm
  have h : dotProduct (c • v) (c • v) = c ^ 2 * dotProduct v v := by
    simp [dotProduct, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => by ring
  rw [h, Real.sqrt_mul (sq_nonneg c), Real.sqrt_sq_eq_abs]

/-- Exact Euclidean (`ℓ²`) triangle inequality `euclidNorm (u + v) ≤ euclidNorm u + euclidNorm v`. -/
theorem euclidNorm_add_le {n : ℕ} (u v : Fin n → ℝ) :
    euclidNorm (u + v) ≤ euclidNorm u + euclidNorm v := by
  have hcs : (dotProduct u v) ^ 2 ≤ dotProduct u u * dotProduct v v := by
    have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin n)) u v
    simpa [dotProduct, sq] using h
  have hprod_nn : 0 ≤ euclidNorm u * euclidNorm v :=
    mul_nonneg (euclidNorm_nonneg u) (euclidNorm_nonneg v)
  have hdot_le : dotProduct u v ≤ euclidNorm u * euclidNorm v := by
    have hsq : (dotProduct u v) ^ 2 ≤ (euclidNorm u * euclidNorm v) ^ 2 := by
      rw [mul_pow, euclidNorm_sq, euclidNorm_sq]
      exact hcs
    exact le_of_sq_le_sq hsq hprod_nn
  have hexpand : dotProduct (u + v) (u + v) =
      dotProduct u u + 2 * dotProduct u v + dotProduct v v := by
    simp only [dotProduct, Pi.add_apply]
    have h1 : ∑ i : Fin n, (u i + v i) * (u i + v i) =
        ∑ i : Fin n, (u i * u i + 2 * (u i * v i) + v i * v i) := by
      refine Finset.sum_congr rfl fun i _ => by ring
    rw [h1, Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
  have hsq_le : euclidNorm (u + v) ^ 2 ≤ (euclidNorm u + euclidNorm v) ^ 2 := by
    rw [euclidNorm_sq, add_sq, euclidNorm_sq, euclidNorm_sq]
    linarith
  exact le_of_sq_le_sq hsq_le (add_nonneg (euclidNorm_nonneg u) (euclidNorm_nonneg v))

/-- Euclidean (`ℓ²`) triangle inequality in difference form. -/
theorem euclidNorm_sub_le {n : ℕ} (u v w : Fin n → ℝ) :
    euclidNorm (u - w) ≤ euclidNorm (u - v) + euclidNorm (v - w) := by
  have h : u - w = (u - v) + (v - w) := by abel
  rw [h]
  exact euclidNorm_add_le (u - v) (v - w)

/-- Every orthogonal matrix (`Aᵀ * A = 1`) preserves all inner products. -/
theorem orth_preserves_dotProduct {n : ℕ} {A : Matrix (Fin n) (Fin n) ℝ}
    (hA : Aᵀ * A = 1) (u v : Fin n → ℝ) :
    dotProduct (A *ᵥ u) (A *ᵥ v) = dotProduct u v := by
  calc dotProduct (A *ᵥ u) (A *ᵥ v)
      = (A *ᵥ u) ᵥ* A ⬝ᵥ v := Matrix.dotProduct_mulVec (A *ᵥ u) A v
    _ = (Aᵀ *ᵥ (A *ᵥ u)) ⬝ᵥ v := by rw [Matrix.mulVec_transpose]
    _ = ((Aᵀ * A) *ᵥ u) ⬝ᵥ v := by rw [Matrix.mulVec_mulVec]
    _ = dotProduct u v := by rw [hA, Matrix.one_mulVec]

/-- Every orthogonal matrix (`Aᵀ * A = 1`) is an exact Euclidean (`ℓ²`) isometry. -/
theorem orth_preserves_euclidNorm {n : ℕ} {A : Matrix (Fin n) (Fin n) ℝ}
    (hA : Aᵀ * A = 1) (v : Fin n → ℝ) :
    euclidNorm (A *ᵥ v) = euclidNorm v := by
  unfold euclidNorm
  rw [orth_preserves_dotProduct hA v v]

/-- Products of orthogonal matrices remain orthogonal. -/
lemma orth_mul {n : ℕ} {A B : Matrix (Fin n) (Fin n) ℝ}
    (hA : Aᵀ * A = 1) (hB : Bᵀ * B = 1) :
    (A * B)ᵀ * (A * B) = 1 := by
  calc (A * B)ᵀ * (A * B)
      = Bᵀ * (Aᵀ * A) * B := by simp only [Matrix.transpose_mul, Matrix.mul_assoc]
    _ = 1 := by rw [hA, Matrix.mul_one, hB]

/-- Natural powers of an orthogonal matrix remain orthogonal. -/
lemma orth_pow {n : ℕ} {A : Matrix (Fin n) (Fin n) ℝ} (hA : Aᵀ * A = 1) (k : ℕ) :
    (A ^ k)ᵀ * (A ^ k) = 1 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ]
    exact orth_mul ih hA

/-! ## Multi-Hop Semantic Chain Definitions -/

/-- Operator-composition order multi-hop relational transport matrix:
`relChain R [] = 1`, `relChain R (r :: rest) = R r * relChain R rest`. -/
def relChain {Rel : Type*} {n : ℕ}
    (R : Rel → Matrix (Fin n) (Fin n) ℝ) : List Rel → Matrix (Fin n) (Fin n) ℝ
  | [] => 1
  | r :: rest => R r * relChain R rest

/-- Operator-composition order multi-hop ground-truth semantic map:
`applyChain step [] c = c`, `applyChain step (r :: rest) c = step r (applyChain step rest c)`. -/
def applyChain {Rel C : Type*} (step : Rel → C → C) : List Rel → C → C
  | [], c => c
  | r :: rest, c => step r (applyChain step rest c)

/-- Chronological left-to-right multi-hop relational transport matrix (applies `r₁`, then `r₂`, …,
then `r_L` sequentially on the left): `relChainL R w = relChain R w.reverse`. -/
def relChainL {Rel : Type*} {n : ℕ}
    (R : Rel → Matrix (Fin n) (Fin n) ℝ) (w : List Rel) : Matrix (Fin n) (Fin n) ℝ :=
  w.foldl (fun acc r => R r * acc) 1

/-- Chronological left-to-right multi-hop ground-truth semantic map (applies `r₁`, then `r₂`, …,
then `r_L`). -/
def applyChainL {Rel C : Type*} (step : Rel → C → C) (w : List Rel) (c : C) : C :=
  w.foldl (fun acc r => step r acc) c

/-- Path-local 1-hop error predicate: every `(r, s)` transition actually visited while evaluating
`applyChain step w c` has 1-hop Euclidean transport error at most `ε`. -/
def PathLocalErr {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ)
    (step : Rel → C → C) (ε : ℝ) : List Rel → C → Prop
  | [], _ => True
  | r :: rest, c =>
      euclidNorm (R r *ᵥ z (applyChain step rest c) - z (step r (applyChain step rest c))) ≤ ε ∧
      PathLocalErr z R step ε rest c

lemma pathLocalErr_of_global {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (ε : ℝ) (h1 : ∀ (r : Rel) (c : C), euclidNorm (R r *ᵥ z c - z (step r c)) ≤ ε)
    (w : List Rel) (c : C) :
    PathLocalErr z R step ε w c := by
  induction w with
  | nil => trivial
  | cons r rest ih => exact ⟨h1 r (applyChain step rest c), ih⟩

lemma relChain_append {Rel : Type*} {n : ℕ}
    (R : Rel → Matrix (Fin n) (Fin n) ℝ) (w₁ w₂ : List Rel) :
    relChain R (w₁ ++ w₂) = relChain R w₁ * relChain R w₂ := by
  induction w₁ with
  | nil => simp [relChain]
  | cons r rest ih =>
    simp only [List.cons_append, relChain, ih, Matrix.mul_assoc]

lemma applyChain_append {Rel C : Type*}
    (step : Rel → C → C) (w₁ w₂ : List Rel) (c : C) :
    applyChain step (w₁ ++ w₂) c = applyChain step w₁ (applyChain step w₂ c) := by
  induction w₁ with
  | nil => rfl
  | cons r rest ih =>
    simp only [List.cons_append, applyChain, ih]

lemma relChainL_eq_relChain_reverse {Rel : Type*} {n : ℕ}
    (R : Rel → Matrix (Fin n) (Fin n) ℝ) (w : List Rel) :
    relChainL R w = relChain R w.reverse := by
  have haux : ∀ (u : List Rel) (acc : Matrix (Fin n) (Fin n) ℝ),
      u.foldl (fun a r => R r * a) acc = relChain R u.reverse * acc := by
    intro u
    induction u with
    | nil => intro acc; simp [relChain]
    | cons r rest ih =>
      intro acc
      simp only [List.foldl_cons, List.reverse_cons, relChain_append, relChain,
        Matrix.mul_one, ih, Matrix.mul_assoc]
  simpa [relChainL] using haux w 1

lemma applyChainL_eq_applyChain_reverse {Rel C : Type*}
    (step : Rel → C → C) (w : List Rel) (c : C) :
    applyChainL step w c = applyChain step w.reverse c := by
  unfold applyChainL
  induction w generalizing c with
  | nil => rfl
  | cons r rest ih =>
    simp only [List.foldl_cons, List.reverse_cons, applyChain_append, applyChain, ih]

/-- Every multi-hop chain of orthogonal relational operators is itself orthogonal. -/
theorem relChain_orth {Rel : Type*} {n : ℕ}
    (R : Rel → Matrix (Fin n) (Fin n) ℝ) (hR : ∀ r : Rel, (R r)ᵀ * R r = 1) (w : List Rel) :
    (relChain R w)ᵀ * relChain R w = 1 := by
  induction w with
  | nil => simp [relChain]
  | cons r rest ih =>
    simpa [relChain] using orth_mul (hR r) ih

/-! ## Part 1: Exact Multi-Hop Semantic Isometry -/

/-- Exact multi-hop semantic transport from 1-hop exactness: if every 1-hop relation is exact
(`R r *ᵥ z c = z (step r c)`), then every arbitrary-depth chain `w : List Rel` is evaluated with
exact zero error: `relChain R w *ᵥ z c = z (applyChain step w c)`. -/
theorem semantic_multihop_exact_of_onehop {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (h1 : ∀ (r : Rel) (c : C), R r *ᵥ z c = z (step r c))
    (w : List Rel) (c : C) :
    relChain R w *ᵥ z c = z (applyChain step w c) := by
  induction w with
  | nil => simp [relChain, applyChain]
  | cons r rest ih =>
    simp only [relChain, applyChain, ← Matrix.mulVec_mulVec, ih, h1]

/-- Chronological left-to-right companion of `semantic_multihop_exact_of_onehop`. -/
theorem semantic_multihop_exact_of_onehop_left {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (h1 : ∀ (r : Rel) (c : C), R r *ᵥ z c = z (step r c))
    (w : List Rel) (c : C) :
    relChainL R w *ᵥ z c = z (applyChainL step w c) := by
  rw [relChainL_eq_relChain_reverse, applyChainL_eq_applyChain_reverse]
  exact semantic_multihop_exact_of_onehop z R step h1 w.reverse c

/-- Multi-hop semantic isometry: every chain of orthogonal relational operators preserves all
pairwise semantic inner products and Euclidean (`ℓ²`) distances identically at arbitrary depth
`L = w.length`. -/
theorem semantic_multihop_preserves_dot {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ)
    (hR : ∀ r : Rel, (R r)ᵀ * R r = 1) (w : List Rel) (c₁ c₂ : C) :
    dotProduct (relChain R w *ᵥ z c₁) (relChain R w *ᵥ z c₂) = dotProduct (z c₁) (z c₂) ∧
    euclidNorm (relChain R w *ᵥ z c₁ - relChain R w *ᵥ z c₂) = euclidNorm (z c₁ - z c₂) := by
  have hw := relChain_orth R hR w
  refine ⟨orth_preserves_dotProduct hw (z c₁) (z c₂), ?_⟩
  rw [← Matrix.mulVec_sub, orth_preserves_euclidNorm hw]

/-! ## Part 2: Orthogonal Linear-Error Accumulation Law -/

/-- Path-local orthogonal linear-error accumulation law (`Z_math` bridge): if every relational
operator `R r` is orthogonal (`(R r)ᵀ * R r = 1`) and every 1-hop transition visited along `w`
starting from `c` has Euclidean error `≤ ε` (`PathLocalErr z R step ε w c`), then the accumulated
multi-hop transport error is bounded linearly by `(w.length : ℝ) * ε`. -/
theorem semantic_multihop_linear_error_bound_local {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (ε : ℝ)
    (hR : ∀ r : Rel, (R r)ᵀ * R r = 1)
    (w : List Rel) (c : C)
    (hloc : PathLocalErr z R step ε w c) :
    euclidNorm (relChain R w *ᵥ z c - z (applyChain step w c)) ≤ (w.length : ℝ) * ε := by
  induction w with
  | nil =>
    simp [relChain, applyChain, euclidNorm_zero]
  | cons r rest ih =>
    rcases hloc with ⟨hstep, hrest⟩
    simp only [relChain, applyChain, List.length_cons, Nat.cast_add, Nat.cast_one]
    rw [← Matrix.mulVec_mulVec]
    have htri := euclidNorm_sub_le
      (R r *ᵥ (relChain R rest *ᵥ z c))
      (R r *ᵥ z (applyChain step rest c))
      (z (step r (applyChain step rest c)))
    have hiso : euclidNorm (R r *ᵥ (relChain R rest *ᵥ z c) - R r *ᵥ z (applyChain step rest c)) =
        euclidNorm (relChain R rest *ᵥ z c - z (applyChain step rest c)) := by
      rw [← Matrix.mulVec_sub, orth_preserves_euclidNorm (hR r)]
    have hih := ih hrest
    rw [hiso] at htri
    linarith

/-- Global orthogonal linear-error accumulation law (`Z_math` bridge): if every relational operator
`R r` is orthogonal (`(R r)ᵀ * R r = 1`) and 1-hop transport has uniform Euclidean error `≤ ε`
(`∀ r c, euclidNorm (R r *ᵥ z c - z (step r c)) ≤ ε`), then for every chain `w : List Rel` and
concept `c : C`,
`euclidNorm (relChain R w *ᵥ z c - z (applyChain step w c)) ≤ (w.length : ℝ) * ε`. -/
theorem semantic_multihop_linear_error_bound {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (ε : ℝ)
    (hR : ∀ r : Rel, (R r)ᵀ * R r = 1)
    (h1 : ∀ (r : Rel) (c : C), euclidNorm (R r *ᵥ z c - z (step r c)) ≤ ε)
    (w : List Rel) (c : C) :
    euclidNorm (relChain R w *ᵥ z c - z (applyChain step w c)) ≤ (w.length : ℝ) * ε :=
  semantic_multihop_linear_error_bound_local z R step ε hR w c
    (pathLocalErr_of_global z R step ε h1 w c)

/-- Chronological left-to-right companion of `semantic_multihop_linear_error_bound`. -/
theorem semantic_multihop_linear_error_bound_left {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (ε : ℝ)
    (hR : ∀ r : Rel, (R r)ᵀ * R r = 1)
    (h1 : ∀ (r : Rel) (c : C), euclidNorm (R r *ᵥ z c - z (step r c)) ≤ ε)
    (w : List Rel) (c : C) :
    euclidNorm (relChainL R w *ᵥ z c - z (applyChainL step w c)) ≤ (w.length : ℝ) * ε := by
  rw [relChainL_eq_relChain_reverse, applyChainL_eq_applyChain_reverse]
  simpa using semantic_multihop_linear_error_bound z R step ε hR h1 w.reverse c

/-! ## Part 3: Exact Semantic Retrieval Horizon Theorem -/

/-- Path-local semantic retrieval horizon theorem (`Z_math` bridge): if orthogonal transport
satisfies `PathLocalErr z R step ε w c`, distinct concept embeddings have minimum pairwise
Euclidean separation `δ` (`∀ c₁ ≠ c₂, δ ≤ euclidNorm (z c₁ - z c₂)`), and
`(w.length : ℝ) * ε < δ / 2`, then for every distractor concept `c' ≠ applyChain step w c`:
1. The transported state `relChain R w *ᵥ z c` is strictly closer to `z (applyChain step w c)`
   than to `z c'`;
2. The nearest-neighbor retrieval margin is at least `δ - 2 * (w.length : ℝ) * ε > 0`. -/
theorem semantic_multihop_exact_retrieval_horizon_local {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (ε δ : ℝ)
    (hR : ∀ r : Rel, (R r)ᵀ * R r = 1)
    (hsep : ∀ c₁ c₂ : C, c₁ ≠ c₂ → δ ≤ euclidNorm (z c₁ - z c₂))
    (w : List Rel) (c : C)
    (hloc : PathLocalErr z R step ε w c)
    (hhor : (w.length : ℝ) * ε < δ / 2)
    (c' : C) (hne : c' ≠ applyChain step w c) :
    euclidNorm (relChain R w *ᵥ z c - z (applyChain step w c)) <
      euclidNorm (relChain R w *ᵥ z c - z c') ∧
    δ - 2 * (w.length : ℝ) * ε ≤
      euclidNorm (relChain R w *ᵥ z c - z c') -
        euclidNorm (relChain R w *ᵥ z c - z (applyChain step w c)) := by
  set target := applyChain step w c
  set v := relChain R w *ᵥ z c
  have herr : euclidNorm (v - z target) ≤ (w.length : ℝ) * ε :=
    semantic_multihop_linear_error_bound_local z R step ε hR w c hloc
  have hdist : δ ≤ euclidNorm (z target - z c') := hsep target c' hne.symm
  have htri : euclidNorm (z target - z c') ≤ euclidNorm (z target - v) + euclidNorm (v - z c') :=
    euclidNorm_sub_le (z target) v (z c')
  rw [euclidNorm_sub_comm (z target) v] at htri
  constructor <;> linarith

/-- Global semantic retrieval horizon theorem (`Z_math` bridge): if orthogonal 1-hop transport has
uniform Euclidean error `≤ ε` (`∀ r c`) and distinct concept embeddings have minimum pairwise
Euclidean separation `δ` (`∀ c₁ ≠ c₂, δ ≤ euclidNorm (z c₁ - z c₂)`), then for every relation chain
`w : List Rel` with `(w.length : ℝ) * ε < δ / 2`, every start concept `c : C`, and every distractor
`c' ≠ applyChain step w c`, `relChain R w *ᵥ z c` is strictly closer to `z (applyChain step w c)`
than to `z c'`, with margin at least `δ - 2 * (w.length : ℝ) * ε > 0`. -/
theorem semantic_multihop_exact_retrieval_horizon {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (ε δ : ℝ)
    (hR : ∀ r : Rel, (R r)ᵀ * R r = 1)
    (h1 : ∀ (r : Rel) (c : C), euclidNorm (R r *ᵥ z c - z (step r c)) ≤ ε)
    (hsep : ∀ c₁ c₂ : C, c₁ ≠ c₂ → δ ≤ euclidNorm (z c₁ - z c₂))
    (w : List Rel) (hhor : (w.length : ℝ) * ε < δ / 2)
    (c c' : C) (hne : c' ≠ applyChain step w c) :
    euclidNorm (relChain R w *ᵥ z c - z (applyChain step w c)) <
      euclidNorm (relChain R w *ᵥ z c - z c') ∧
    δ - 2 * (w.length : ℝ) * ε ≤
      euclidNorm (relChain R w *ᵥ z c - z c') -
        euclidNorm (relChain R w *ᵥ z c - z (applyChain step w c)) :=
  semantic_multihop_exact_retrieval_horizon_local z R step ε δ hR hsep w c
    (pathLocalErr_of_global z R step ε h1 w c) hhor c' hne

/-- Chronological left-to-right companion of `semantic_multihop_exact_retrieval_horizon`. -/
theorem semantic_multihop_exact_retrieval_horizon_left {Rel C : Type*} {n : ℕ}
    (z : C → (Fin n → ℝ)) (R : Rel → Matrix (Fin n) (Fin n) ℝ) (step : Rel → C → C)
    (ε δ : ℝ)
    (hR : ∀ r : Rel, (R r)ᵀ * R r = 1)
    (h1 : ∀ (r : Rel) (c : C), euclidNorm (R r *ᵥ z c - z (step r c)) ≤ ε)
    (hsep : ∀ c₁ c₂ : C, c₁ ≠ c₂ → δ ≤ euclidNorm (z c₁ - z c₂))
    (w : List Rel) (hhor : (w.length : ℝ) * ε < δ / 2)
    (c c' : C) (hne : c' ≠ applyChainL step w c) :
    euclidNorm (relChainL R w *ᵥ z c - z (applyChainL step w c)) <
      euclidNorm (relChainL R w *ᵥ z c - z c') ∧
    δ - 2 * (w.length : ℝ) * ε ≤
      euclidNorm (relChainL R w *ᵥ z c - z c') -
        euclidNorm (relChainL R w *ᵥ z c - z (applyChainL step w c)) := by
  rw [applyChainL_eq_applyChain_reverse] at hne
  rw [relChainL_eq_relChain_reverse, applyChainL_eq_applyChain_reverse]
  simpa using semantic_multihop_exact_retrieval_horizon z R step ε δ hR h1 hsep w.reverse
    (by simpa using hhor) c c' hne

/-! ## Part 4: Exact Linear-Error Tightness Witness (Norm-Unrestricted Embeddings) -/

/-- Universal linear-error tightness witness for any orthogonal matrix `A ∈ O(n)` and unit vector
`u` (`dotProduct u u = 1`, which exists whenever `n ≥ 1`): for any `ε ≥ 0`, the norm-unrestricted
embedding `z k := ((k : ℝ) * ε) • (A ^ k *ᵥ u)` with `R () := A` and `step () k := k + 1` has
exact 1-hop error `ε` at every `k : ℕ` and exact `L`-hop error `(L : ℝ) * ε` for
`w := List.replicate L ()` at every depth `L : ℕ`. -/
theorem linear_error_bound_sharp_for_any_orth {n : ℕ}
    (A : Matrix (Fin n) (Fin n) ℝ) (hA : Aᵀ * A = 1)
    (u : Fin n → ℝ) (hu : dotProduct u u = 1) {ε : ℝ} (hε : 0 ≤ ε) :
    let z : ℕ → (Fin n → ℝ) := fun k => ((k : ℝ) * ε) • (A ^ k *ᵥ u)
    let R : Unit → Matrix (Fin n) (Fin n) ℝ := fun _ => A
    let step : Unit → ℕ → ℕ := fun _ k => k + 1
    (∀ r : Unit, (R r)ᵀ * R r = 1) ∧
    (∀ (r : Unit) (k : ℕ), euclidNorm (R r *ᵥ z k - z (step r k)) = ε) ∧
    (∀ L : ℕ,
      let w : List Unit := List.replicate L ()
      w.length = L ∧
      euclidNorm (relChain R w *ᵥ z 0 - z (applyChain step w 0)) = (w.length : ℝ) * ε) := by
  dsimp only
  have hu_norm : euclidNorm u = 1 := by simp [euclidNorm, hu]
  have hrel_rep : ∀ L : ℕ, relChain (fun _ : Unit => A) (List.replicate L ()) = A ^ L := by
    intro L
    induction L with
    | zero => simp [relChain]
    | succ L ih =>
      simp only [List.replicate_succ, relChain, ih, pow_succ']
  have happ_rep : ∀ L : ℕ, applyChain (fun _ : Unit => (· + 1)) (List.replicate L ()) 0 = L := by
    intro L
    induction L with
    | zero => rfl
    | succ L ih =>
      simp only [List.replicate_succ, applyChain, ih]
  refine ⟨fun _ => hA, ?_, ?_⟩
  · intro _ k
    have hmul : A *ᵥ (((k : ℝ) * ε) • (A ^ k *ᵥ u)) =
        ((k : ℝ) * ε) • (A ^ (k + 1) *ᵥ u) := by
      rw [Matrix.mulVec_smul, Matrix.mulVec_mulVec, ← pow_succ']
    have hsub : ((k : ℝ) * ε) • (A ^ (k + 1) *ᵥ u) -
        ((((k + 1 : ℕ) : ℝ) * ε) • (A ^ (k + 1) *ᵥ u)) =
        (-ε) • (A ^ (k + 1) *ᵥ u) := by
      rw [← sub_smul]
      congr 1
      push_cast
      ring
    rw [hmul, hsub, euclidNorm_smul, orth_preserves_euclidNorm (orth_pow hA (k + 1)), hu_norm,
      abs_neg, abs_of_nonneg hε, mul_one]
  · intro L
    refine ⟨List.length_replicate, ?_⟩
    rw [hrel_rep L, happ_rep L, List.length_replicate]
    have hz0 : (((0 : ℕ) : ℝ) * ε) • (A ^ 0 *ᵥ u) = 0 := by simp
    rw [hz0, Matrix.mulVec_zero, zero_sub, euclidNorm_neg, euclidNorm_smul,
      orth_preserves_euclidNorm (orth_pow hA L), hu_norm, mul_one,
      abs_of_nonneg (mul_nonneg (Nat.cast_nonneg L) hε)]

/-- Sharpness of the linear error bound (existential form, norm-unrestricted embeddings): for every
dimension `n ≥ 1` and every `ε ≥ 0`, there exist an embedding `z : ℕ → (Fin n → ℝ)`, orthogonal
transport operators `R`, and a step map `step` with exact 1-hop error `ε` whose `L`-hop transport
error attains `(w.length : ℝ) * ε` with equality for every depth `L : ℕ`. -/
theorem linear_error_bound_sharp {n : ℕ} (hn : 0 < n) {ε : ℝ} (hε : 0 ≤ ε) :
    ∃ (z : ℕ → (Fin n → ℝ)) (R : Unit → Matrix (Fin n) (Fin n) ℝ) (step : Unit → ℕ → ℕ),
      (∀ r : Unit, (R r)ᵀ * R r = 1) ∧
      (∀ (r : Unit) (k : ℕ), euclidNorm (R r *ᵥ z k - z (step r k)) = ε) ∧
      (∀ L : ℕ,
        let w : List Unit := List.replicate L ()
        w.length = L ∧
        euclidNorm (relChain R w *ᵥ z 0 - z (applyChain step w 0)) = (w.length : ℝ) * ε) := by
  let i0 : Fin n := ⟨0, hn⟩
  let u : Fin n → ℝ := Pi.single i0 1
  have hu : dotProduct u u = 1 := by
    unfold dotProduct u
    rw [Finset.sum_eq_single i0]
    · simp
    · intro j _ hne
      simp [Pi.single_eq_of_ne hne]
    · intro hmem
      exact absurd (Finset.mem_univ i0) hmem
  exact ⟨fun k => ((k : ℝ) * ε) • ((1 : Matrix (Fin n) (Fin n) ℝ) ^ k *ᵥ u),
    fun _ => 1, fun _ k => k + 1,
    linear_error_bound_sharp_for_any_orth 1 (by simp) u hu hε⟩

/-! ## Registered Rung-0 nodes -/

def node_semantic_multihop_exact_of_onehop : NodeMeta :=
  { decl := ``semantic_multihop_exact_of_onehop, rung := 0, kind := .proven, root := .mathematics,
    title := "EXACT MULTI-HOP SEMANTIC TRANSPORT (Z_math): exact 1-hop transport R r *ᵥ z c = z (step r c) implies exact zero-error evaluation of arbitrary-depth chains w",
    paper := "SemanticManifoldBridge.lean; Living Mind / Z_math bridge" }

def node_semantic_multihop_preserves_dot : NodeMeta :=
  { decl := ``semantic_multihop_preserves_dot, rung := 0, kind := .proven, root := .mathematics,
    title := "MULTI-HOP SEMANTIC ISOMETRY (Z_math): every chain of orthogonal relational operators preserves all pairwise semantic inner products and Euclidean distances identically",
    paper := "SemanticManifoldBridge.lean; Living Mind / Z_math bridge" }

def node_semantic_multihop_linear_error_bound_local : NodeMeta :=
  { decl := ``semantic_multihop_linear_error_bound_local, rung := 0, kind := .proven, root := .mathematics,
    title := "PATH-LOCAL ORTHOGONAL LINEAR-ERROR BOUND (Z_math): under orthogonal transport with visited 1-hop Euclidean errors ≤ ε along w from c, multi-hop error is bounded by (w.length : ℝ) * ε",
    paper := "SemanticManifoldBridge.lean; Living Mind / Z_math bridge" }

def node_semantic_multihop_linear_error_bound : NodeMeta :=
  { decl := ``semantic_multihop_linear_error_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "ORTHOGONAL LINEAR-ERROR ACCUMULATION LAW (Z_math): under orthogonal transport with uniform 1-hop Euclidean error ≤ ε, multi-hop error is bounded linearly by (w.length : ℝ) * ε",
    paper := "SemanticManifoldBridge.lean; Living Mind / Z_math bridge" }

def node_semantic_multihop_exact_retrieval_horizon_local : NodeMeta :=
  { decl := ``semantic_multihop_exact_retrieval_horizon_local, rung := 0, kind := .proven, root := .mathematics,
    title := "PATH-LOCAL SEMANTIC RETRIEVAL HORIZON (Z_math): with minimum concept separation δ and orthogonal visited 1-hop errors ≤ ε, any chain with (w.length : ℝ) * ε < δ / 2 achieves exact nearest-neighbor retrieval with margin ≥ δ - 2 L ε > 0",
    paper := "SemanticManifoldBridge.lean; Living Mind / Z_math bridge" }

def node_semantic_multihop_exact_retrieval_horizon : NodeMeta :=
  { decl := ``semantic_multihop_exact_retrieval_horizon, rung := 0, kind := .proven, root := .mathematics,
    title := "EXACT SEMANTIC RETRIEVAL HORIZON (Z_math): with minimum concept separation δ and uniform orthogonal 1-hop error ≤ ε, every chain with (w.length : ℝ) * ε < δ / 2 achieves exact nearest-neighbor retrieval with margin ≥ δ - 2 L ε > 0",
    paper := "SemanticManifoldBridge.lean; Living Mind / Z_math bridge" }

def node_linear_error_bound_sharp_for_any_orth : NodeMeta :=
  { decl := ``linear_error_bound_sharp_for_any_orth, rung := 0, kind := .proven, root := .mathematics,
    title := "UNIVERSAL LINEAR-ERROR TIGHTNESS WITNESS (Z_math): for any orthogonal matrix A ∈ O(n), unit vector u, and ε ≥ 0, a norm-unrestricted concept chain with 1-hop error ε attains L-hop error L * ε with equality for all L",
    paper := "SemanticManifoldBridge.lean; Living Mind / Z_math bridge" }

def node_linear_error_bound_sharp : NodeMeta :=
  { decl := ``linear_error_bound_sharp, rung := 0, kind := .proven, root := .mathematics,
    title := "SHARPNESS OF ORTHOGONAL LINEAR-ERROR BOUND (Z_math): for every dimension n ≥ 1 and ε ≥ 0, a norm-unrestricted embedding with 1-hop error ε attains multi-hop error L * ε with equality at every depth L",
    paper := "SemanticManifoldBridge.lean; Living Mind / Z_math bridge" }

end Foundation.Rung0.SemanticManifoldBridge
