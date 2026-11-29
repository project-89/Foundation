/-
Rung 0 (substrate) — EXCHANGEABLE-SLOT SPECTRAL COLLAPSE LAWS (Module 19 v2 — Fable 5.2 Remediated):
TWIN-ROW / TWIN-COLUMN LINEAR, EIGENVECTOR & DIRECTED SINGULAR-VECTOR COLLAPSE,
ZERO-DIAGONAL EXCHANGEABLE-BLOCK NEGATIVE CONTRAST EIGENVALUE & QUADRATIC FORM,
ZERO-SUM-BANK EQUICORRELATED BLOCK GRAM PARTICIPATION-RATIO FORMULA (USING MODULE 18 `matPR`/`equiMat`),
AND CAUCHY-SCHWARZ LOGIT-GAP BOUND VS. ORTHONORMAL SLOT BASIS SEPARATION.

Pure finite-dimensional real linear algebra (`root := .mathematics`, `rung := 0`, zero
substrate-spine objects; imports `OutOfSampleSpectralTransferLaws` solely for the shared
definitions `matPR`, `matTrace`, `matFrobSq`, and `equiMat`). Zero `sorry`, zero warnings,
standard axioms only (`[propext, Classical.choice, Quot.sound]`).

WHAT IS PROVEN (6 registered headline theorems, kernel-checked):
1. **Part 1 — Exact Twin-Token Collapse of Linear Maps, Nonzero-Eigenvalue Eigenvectors & Directed Singular Vectors:**
   - `twin_row_linear_embedding_and_eigenvec_collapse`: for ANY real matrix `M : Matrix (Fin V) (Fin V) ℝ`:
     (a) if rows `a, b` are twins (`∀ j, M a j = M b j`), then for ANY `P : Matrix (Fin V) (Fin D) ℝ`,
         `(M * P) a = (M * P) b`, and for ANY `λ ≠ 0` and `u` with `M *ᵥ u = λ • u`, `u a = u b`;
     (b) on ANY subset `S : Finset (Fin V)` of pairwise row-twins (`∀ a ∈ S, ∀ b ∈ S, ∀ j, M a j = M b j`),
         every eigenvector `u` with nonzero eigenvalue (`λ ≠ 0`, `M *ᵥ u = λ • u`) is constant on `S`;
     (c) on ANY subset `S : Finset (Fin V)` of pairwise column-twins (`∀ a ∈ S, ∀ b ∈ S, ∀ i, M i a = M i b`),
         every zero-sum contrast vector `w` supported on `S` (`∑ j ∈ S, w j = 0`, `∀ j ∉ S, w j = 0`)
         satisfies `M *ᵥ w = 0`.
   - `directed_bipartite_twin_singular_collapse`: for ANY real matrix `M : Matrix (Fin V) (Fin V) ℝ`
     and any singular triple `(σ, u, v)` (`σ ≠ 0`, `M *ᵥ v = σ • u`, `Mᵀ *ᵥ u = σ • v`):
     (a) row-twins (`∀ j, M a j = M b j`) force `u a = u b`;
     (b) column-twins (`∀ i, M i a = M i b`) force `v a = v b`;
     (c) doubly-twin tokens (`(∀ j, M a j = M b j) ∧ (∀ i, M i a = M i b)`) satisfy `u a = u b ∧ v a = v b`.
2. **Part 2 — Uniform Block-Coupled Exchangeable Class & Zero-Diagonal Negative Contrast Eigenvalue:**
   - `exchangeable_block_contrast_eigenvalue_and_negative_quadratic`: for ANY matrix `M` whose
     restriction to a block `S : Finset (Fin V)` has uniform diagonal `d`, uniform off-diagonal `c`,
     and identical external columns (`∀ a ∈ S, ∀ b ∈ S, ∀ i ∉ S, M i a = M i b`; no external row
     condition is assumed):
     (a) every zero-sum contrast vector `w` supported on `S` (`∑ j ∈ S, w j = 0`, `∀ j ∉ S, w j = 0`)
         satisfies `M *ᵥ w = (d - c) • w`;
     (b) whenever `d = 0` and `0 < c`, every nonzero contrast vector `w ≠ 0` supported on `S`
         satisfies `M *ᵥ w = (-c) • w` and has strictly negative quadratic form
         `dotProduct w (M *ᵥ w) = -c * ∑ i, (w i)^2 < 0`;
     (c) when external column couplings into `Sᶜ` vanish (`∀ i ∉ S, ∀ a ∈ S, M i a = 0`), the block
         indicator `indS i := if i ∈ S then 1 else 0` satisfies
         `M *ᵥ indS = (d + ((S.card : ℝ) - 1) * c) • indS`, with strictly positive eigenvalue
         when `d = 0, 0 < c, 2 ≤ S.card`.
3. **Part 3 — Zero-Sum-Bank Equicorrelated Block Gram & PR Formula (Shared Module 18 Definitions):**
   - `exchangeable_unit_block_gram_and_pr_identity`: for ANY `2 ≤ m`, ANY `ρ ∈ [0, 1]`, and ANY
     orthonormal system `(c, e : Fin m → (Fin D → ℝ))` (`dotProduct c c = 1`, `∀ k, dotProduct c (e k) = 0`,
     `∀ k l, dotProduct (e k) (e l) = if k = l then 1 else 0`), on `z k := √ρ • c + √(1 - ρ) • e k`:
     (a) unit norm `dotProduct (z k) (z k) = 1`, constant pairwise overlap `dotProduct (z k) (z l) = ρ`
         (`k ≠ l`), and squared distance `dotProduct (z k - z l) (z k - z l) = 2 * (1 - ρ)`;
     (b) the `m × m` Gram matrix `G k l := dotProduct (z k) (z l)` equals `equiMat m ρ` identically,
         with exact trace/Frobenius Participation Ratio `matPR G = (m : ℝ) / (1 + ((m : ℝ) - 1) * ρ ^ 2)`
         (strictly decreasing in `ρ` on `[0, 1]`);
     (c) placing `z` alongside its sign-flipped mirror `-z` in `bank : Fin (m + m) → (Fin D → ℝ)`
         satisfies `∀ k, bank (Fin.castAdd m k) = z k` and exact zero global sum `∑ idx, bank idx = 0`,
         showing an equicorrelated block with overlap `ρ` (collapsing to rank-1 at `ρ = 1`) coexists
         with zero global vector mean.
4. **Part 4 — Cauchy–Schwarz Logit-Gap Bound & Orthonormal Slot Basis Separation:**
   - `near_collapsed_logit_gap_bound_and_orthogonal_cure`:
     (a) for ANY `h, z_a, z_b : Fin D → ℝ`,
         `(dotProduct h z_a - dotProduct h z_b) ^ 2 ≤ dotProduct h h * dotProduct (z_a - z_b) (z_a - z_b)`,
         and `z_a = z_b → dotProduct h z_a = dotProduct h z_b`;
     (b) for ANY `2 ≤ m ≤ D`, the standard orthonormal slots `slot k j := if j.val = k.val then 1 else 0`
         satisfy `dotProduct (slot k) (slot l) = if k = l then 1 else 0`, squared separation `2` for
         `k ≠ l`, Gram matrix `G = 1`, `matPR G = (m : ℝ)`, and unit logit gap `1` at `h = slot a`.
5. **Part 5 — Non-Vacuity Witness (`module19_nonvacuity_witness`):**
   - Explicitly instantiates all five preceding theorems (1a including nonzero-eigenvalue eigenvector
     `M_dir *ᵥ ![1, 1, 1] = 2 • ![1, 1, 1]`, 1b on strictly non-symmetric `M_dir`, 2a on BOTH a
     non-vacuous proper subset `S = {0, 1}` with asymmetric external rows and an isolated block
     `S = univ`, 3a at `m = 16, ρ = 97 / 100` with `matPR < 11 / 10` and `∑ bank32 = 0`, and 4a
     including a concrete zero-sum `4`-vector twin bank `bank4` plus orthonormal `Fin 16` slots).

HARD BOUNDARY (do not round up):
- (i) Pure finite-dimensional deterministic real linear algebra (`root := .mathematics`); no corpus
      sampling variance, gradient optimization dynamics, neural training curves, or empirical
      Task-2 accuracy rates are formalized here.
- (ii) `matPR` is the literal trace/Frobenius functional `(Tr G)² / ‖G‖_F²` imported from Module 18
       (`OutOfSampleSpectralTransferLaws`); its equivalence to eigenvalue PR for symmetric PSD
       matrices is not separately proved here, and no formal "cone" definition or `¬ PosSemidef`
       predicate is formalized (only literal `∑ bank = 0` and negative quadratic forms).
- (iii) Theorem 2a gives a sufficient condition on exact block-uniform matrices with identical
        external columns (`∀ a ∈ S, ∀ b ∈ S, ∀ i ∉ S, M i a = M i b`), with no converse; connecting
        this to approximate finite-corpus co-occurrence symmetries is an external modelling
        dictionary not formalized in Lean.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.OutOfSampleSpectralTransferLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ExchangeableSlotCollapse

open Foundation.Meta Foundation.Rung0.OutOfSampleSpectralTransfer
open scoped BigOperators

/-! ## Part 1: Exact Twin-Token Collapse of Linear Maps, Nonzero-Eigenvalue Eigenvectors & Directed Singular Vectors -/

section TwinTokenCollapse

/-- **Theorem 1a (Exact Twin-Token Collapse of Linear Maps, Nonzero-Eigenvalue Eigenvectors & Contrast Kernel):**
    For ANY real matrix `M : Matrix (Fin V) (Fin V) ℝ`:
    1. If rows `a, b` of `M` are twins (`∀ j, M a j = M b j`), then:
       - for EVERY linear projection/filter `P : Matrix (Fin V) (Fin D) ℝ`, `(M * P) a = (M * P) b`;
       - for EVERY `λ ≠ 0` and `u` with `M *ᵥ u = λ • u`, `u a = u b`.
    2. On ANY subset `S : Finset (Fin V)` of pairwise row-twins (`∀ a ∈ S, ∀ b ∈ S, ∀ j, M a j = M b j`),
       every eigenvector `u` with nonzero eigenvalue (`λ ≠ 0`, `M *ᵥ u = λ • u`) is constant on `S`.
    3. On ANY subset `S : Finset (Fin V)` of pairwise column-twins (`∀ a ∈ S, ∀ b ∈ S, ∀ i, M i a = M i b`),
       every zero-sum contrast vector `w` supported on `S` (`∑ j ∈ S, w j = 0`, `∀ j ∉ S, w j = 0`)
       lies in the kernel `M *ᵥ w = 0`. -/
theorem twin_row_linear_embedding_and_eigenvec_collapse {V : ℕ}
    (M : Matrix (Fin V) (Fin V) ℝ) :
    (∀ (a b : Fin V), (∀ j : Fin V, M a j = M b j) →
      (∀ {D : ℕ} (P : Matrix (Fin V) (Fin D) ℝ), (M * P) a = (M * P) b) ∧
      (∀ (lam : ℝ) (u : Fin V → ℝ), lam ≠ 0 → Matrix.mulVec M u = lam • u → u a = u b)) ∧
    (∀ (S : Finset (Fin V)),
      (∀ a ∈ S, ∀ b ∈ S, ∀ j : Fin V, M a j = M b j) →
      ∀ (lam : ℝ) (u : Fin V → ℝ), lam ≠ 0 → Matrix.mulVec M u = lam • u →
        ∀ a ∈ S, ∀ b ∈ S, u a = u b) ∧
    (∀ (S : Finset (Fin V)),
      (∀ a ∈ S, ∀ b ∈ S, ∀ i : Fin V, M i a = M i b) →
      ∀ (w : Fin V → ℝ), (∑ j ∈ S, w j = 0) → (∀ j : Fin V, j ∉ S → w j = 0) →
        Matrix.mulVec M w = 0) := by
  have hpair : ∀ (a b : Fin V), (∀ j : Fin V, M a j = M b j) →
      (∀ {D : ℕ} (P : Matrix (Fin V) (Fin D) ℝ), (M * P) a = (M * P) b) ∧
      (∀ (lam : ℝ) (u : Fin V → ℝ), lam ≠ 0 → Matrix.mulVec M u = lam • u → u a = u b) := by
    intro a b hrow
    constructor
    · intro D P
      ext k
      simp only [Matrix.mul_apply]
      exact Finset.sum_congr rfl fun j _ => by rw [hrow j]
    · intro lam u hlam heig
      have ha : (Matrix.mulVec M u) a = lam * u a := by
        simpa [Pi.smul_apply, smul_eq_mul] using congrFun heig a
      have hb : (Matrix.mulVec M u) b = lam * u b := by
        simpa [Pi.smul_apply, smul_eq_mul] using congrFun heig b
      have heq : (Matrix.mulVec M u) a = (Matrix.mulVec M u) b := by
        simp only [Matrix.mulVec, dotProduct]
        exact Finset.sum_congr rfl fun j _ => by rw [hrow j]
      have hmul : lam * u a = lam * u b := by linarith
      exact mul_left_cancel₀ hlam hmul
  refine ⟨hpair, ?_, ?_⟩
  · intro S hrowS lam u hlam heig a ha b hb
    exact (hpair a b (hrowS a ha b hb)).2 lam u hlam heig
  · intro S hcolS w hsum hsupp
    ext i
    simp only [Matrix.mulVec, dotProduct, Pi.zero_apply]
    by_cases hS : S.Nonempty
    · rcases hS with ⟨s0, hs0⟩
      have hsplit : ∑ j : Fin V, M i j * w j = ∑ j ∈ S, M i j * w j := by
        symm
        refine Finset.sum_subset (Finset.subset_univ S) ?_
        intro j _ hjS
        rw [hsupp j hjS, mul_zero]
      rw [hsplit]
      have hconst : ∑ j ∈ S, M i j * w j = ∑ j ∈ S, M i s0 * w j :=
        Finset.sum_congr rfl fun j hj => by rw [hcolS j hj s0 hs0 i]
      rw [hconst, ← Finset.mul_sum, hsum, mul_zero]
    · rw [Finset.not_nonempty_iff_eq_empty] at hS
      refine Finset.sum_eq_zero fun j _ => ?_
      have hj : j ∉ S := by rw [hS]; simp
      rw [hsupp j hj, mul_zero]

/-- **Theorem 1b (Directed Bipartite Twin Singular-Vector Collapse):**
    For ANY real matrix `M : Matrix (Fin V) (Fin V) ℝ` and ANY singular triple `(σ, u, v)` with
    `σ ≠ 0`, `M *ᵥ v = σ • u`, and `Mᵀ *ᵥ u = σ • v`:
    1. Row-twins (`∀ j, M a j = M b j`) force `u a = u b` (left singular collapse);
    2. Column-twins (`∀ i, M i a = M i b`) force `v a = v b` (right singular collapse);
    3. Doubly-twin tokens satisfy `u a = u b ∧ v a = v b`. -/
theorem directed_bipartite_twin_singular_collapse {V : ℕ}
    (M : Matrix (Fin V) (Fin V) ℝ) (σ : ℝ) (u v : Fin V → ℝ)
    (hσ : σ ≠ 0)
    (hleft : Matrix.mulVec M v = σ • u)
    (hright : Matrix.mulVec (Matrix.transpose M) u = σ • v) :
    (∀ a b : Fin V, (∀ j : Fin V, M a j = M b j) → u a = u b) ∧
    (∀ a b : Fin V, (∀ i : Fin V, M i a = M i b) → v a = v b) ∧
    (∀ a b : Fin V, (∀ j : Fin V, M a j = M b j) → (∀ i : Fin V, M i a = M i b) →
      u a = u b ∧ v a = v b) := by
  have hu : ∀ a b : Fin V, (∀ j : Fin V, M a j = M b j) → u a = u b := by
    intro a b hrow
    have ha : (Matrix.mulVec M v) a = σ * u a := by
      simpa [Pi.smul_apply, smul_eq_mul] using congrFun hleft a
    have hb : (Matrix.mulVec M v) b = σ * u b := by
      simpa [Pi.smul_apply, smul_eq_mul] using congrFun hleft b
    have heq : (Matrix.mulVec M v) a = (Matrix.mulVec M v) b := by
      simp only [Matrix.mulVec, dotProduct]
      exact Finset.sum_congr rfl fun j _ => by rw [hrow j]
    exact mul_left_cancel₀ hσ (by linarith)
  have hv : ∀ a b : Fin V, (∀ i : Fin V, M i a = M i b) → v a = v b := by
    intro a b hcol
    have ha : (Matrix.mulVec (Matrix.transpose M) u) a = σ * v a := by
      simpa [Pi.smul_apply, smul_eq_mul] using congrFun hright a
    have hb : (Matrix.mulVec (Matrix.transpose M) u) b = σ * v b := by
      simpa [Pi.smul_apply, smul_eq_mul] using congrFun hright b
    have heq : (Matrix.mulVec (Matrix.transpose M) u) a = (Matrix.mulVec (Matrix.transpose M) u) b := by
      simp only [Matrix.mulVec, dotProduct, Matrix.transpose_apply]
      exact Finset.sum_congr rfl fun i _ => by rw [hcol i]
    exact mul_left_cancel₀ hσ (by linarith)
  exact ⟨hu, hv, fun a b hr hc => ⟨hu a b hr, hv a b hc⟩⟩

end TwinTokenCollapse

/-! ## Part 2: Uniform Block-Coupled Exchangeable Class & Zero-Diagonal Negative Contrast Eigenvalue -/

section ExchangeableBlockObstruction

/-- **Theorem 2a (Exchangeable-Block Exact Contrast Eigenvalue & Zero-Diagonal Negative Quadratic Form):**
    Let `S : Finset (Fin V)` be a block of a matrix `M : Matrix (Fin V) (Fin V) ℝ` with uniform
    diagonal `d`, uniform off-diagonal `c`, and identical external columns
    (`∀ a ∈ S, ∀ b ∈ S, ∀ i ∉ S, M i a = M i b`; no external row condition is assumed). Then:
    1. Every zero-sum contrast vector `w` supported on `S` (`∑ j ∈ S, w j = 0`, `∀ j ∉ S, w j = 0`)
       satisfies `Matrix.mulVec M w = (d - c) • w`;
    2. Whenever `d = 0` and `0 < c`, every nonzero contrast vector `w ≠ 0` supported on `S`
       satisfies `Matrix.mulVec M w = (-c) • w` and has strictly negative quadratic form
       `dotProduct w (Matrix.mulVec M w) = -c * ∑ i, (w i)^2 < 0`;
    3. If external column couplings into `Sᶜ` vanish (`∀ i ∉ S, ∀ a ∈ S, M i a = 0`), then the
       block indicator `indS i := if i ∈ S then 1 else 0` satisfies
       `Matrix.mulVec M indS = (d + ((S.card : ℝ) - 1) * c) • indS` (with strictly positive scalar
       `d + ((S.card : ℝ) - 1) * c > 0` whenever `d = 0, 0 < c, 2 ≤ S.card`). -/
theorem exchangeable_block_contrast_eigenvalue_and_negative_quadratic {V : ℕ}
    (M : Matrix (Fin V) (Fin V) ℝ) (S : Finset (Fin V)) (d c : ℝ)
    (hblock : ∀ a ∈ S, ∀ b ∈ S, M a b = if a = b then d else c)
    (hext_col : ∀ a ∈ S, ∀ b ∈ S, ∀ i : Fin V, i ∉ S → M i a = M i b) :
    (∀ w : Fin V → ℝ, (∑ j ∈ S, w j = 0) → (∀ j : Fin V, j ∉ S → w j = 0) →
      Matrix.mulVec M w = (d - c) • w) ∧
    (d = 0 → 0 < c → ∀ w : Fin V → ℝ, (∑ j ∈ S, w j = 0) → (∀ j : Fin V, j ∉ S → w j = 0) →
      w ≠ 0 →
      Matrix.mulVec M w = (-c) • w ∧
      dotProduct w (Matrix.mulVec M w) = -c * ∑ i : Fin V, (w i) ^ 2 ∧
      dotProduct w (Matrix.mulVec M w) < 0) ∧
    ((∀ i : Fin V, i ∉ S → ∀ a ∈ S, M i a = 0) →
      let indS : Fin V → ℝ := fun i => if i ∈ S then 1 else 0
      Matrix.mulVec M indS = (d + ((S.card : ℝ) - 1) * c) • indS ∧
      (d = 0 → 0 < c → 2 ≤ S.card → 0 < d + ((S.card : ℝ) - 1) * c)) := by
  have hcontr : ∀ w : Fin V → ℝ, (∑ j ∈ S, w j = 0) → (∀ j : Fin V, j ∉ S → w j = 0) →
      Matrix.mulVec M w = (d - c) • w := by
    intro w hsum hsupp
    ext i
    simp only [Matrix.mulVec, dotProduct, Pi.smul_apply, smul_eq_mul]
    have hrestrict : ∑ j : Fin V, M i j * w j = ∑ j ∈ S, M i j * w j := by
      symm
      refine Finset.sum_subset (Finset.subset_univ S) ?_
      intro j _ hjS; rw [hsupp j hjS, mul_zero]
    rw [hrestrict]
    by_cases hiS : i ∈ S
    · have hterm : ∑ j ∈ S, M i j * w j =
          (∑ j ∈ S, if i = j then (d - c) * w j else 0) + (∑ j ∈ S, c * w j) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun j hj => ?_
        rw [hblock i hiS j hj]
        split_ifs <;> ring
      rw [hterm, Finset.sum_ite_eq, if_pos hiS, ← Finset.mul_sum, hsum, mul_zero, add_zero]
    · rw [hsupp i hiS, mul_zero]
      by_cases hne : S.Nonempty
      · rcases hne with ⟨s0, hs0⟩
        have hconst : ∑ j ∈ S, M i j * w j = ∑ j ∈ S, M i s0 * w j :=
          Finset.sum_congr rfl fun j hj => by rw [hext_col j hj s0 hs0 i hiS]
        rw [hconst, ← Finset.mul_sum, hsum, mul_zero]
      · rw [Finset.not_nonempty_iff_eq_empty] at hne
        rw [hne, Finset.sum_empty]
  refine ⟨hcontr, ?_, ?_⟩
  · intro hd hc w hsum hsupp hw_ne
    have heig : Matrix.mulVec M w = (-c) • w := by
      have h := hcontr w hsum hsupp
      rw [hd, zero_sub] at h; exact h
    have hquad : dotProduct w (Matrix.mulVec M w) = -c * ∑ i : Fin V, (w i) ^ 2 := by
      rw [heig]
      simp only [dotProduct, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => by ring
    have hwsq_pos : 0 < ∑ i : Fin V, (w i) ^ 2 := by
      have hex : ∃ i0 : Fin V, w i0 ≠ 0 := by
        by_contra hall; push Not at hall; exact hw_ne (funext hall)
      rcases hex with ⟨i0, hi0⟩
      have h0 : 0 < (w i0) ^ 2 := sq_pos_of_ne_zero hi0
      have hle : (w i0) ^ 2 ≤ ∑ i : Fin V, (w i) ^ 2 :=
        Finset.single_le_sum (f := fun i => (w i) ^ 2) (fun i _ => sq_nonneg _) (Finset.mem_univ i0)
      linarith
    exact ⟨heig, hquad, by rw [hquad]; nlinarith⟩
  · intro hzero indS
    constructor
    · ext i
      simp only [Matrix.mulVec, dotProduct, Pi.smul_apply, smul_eq_mul]
      have hrestrict : ∑ j : Fin V, M i j * indS j = ∑ j ∈ S, M i j := by
        have hstep : ∑ j : Fin V, M i j * indS j = ∑ j ∈ S, M i j * indS j := by
          symm
          refine Finset.sum_subset (Finset.subset_univ S) ?_
          intro j _ hjS; dsimp only [indS]; rw [if_neg hjS, mul_zero]
        rw [hstep]
        refine Finset.sum_congr rfl fun j hj => by dsimp only [indS]; rw [if_pos hj, mul_one]
      rw [hrestrict]
      by_cases hiS : i ∈ S
      · dsimp only [indS]; rw [if_pos hiS, mul_one]
        have hterm : ∑ j ∈ S, M i j =
            (∑ j ∈ S, if i = j then d - c else 0) + (∑ _j ∈ S, c) := by
          rw [← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun j hj => ?_
          rw [hblock i hiS j hj]; split_ifs <;> ring
        rw [hterm, Finset.sum_ite_eq, if_pos hiS, Finset.sum_const, nsmul_eq_mul]
        ring
      · dsimp only [indS]; rw [if_neg hiS, mul_zero]
        refine Finset.sum_eq_zero fun j hj => hzero i hiS j hj
    · intro hd hc hcard2
      have h2 : (2 : ℝ) ≤ (S.card : ℝ) := by exact_mod_cast hcard2
      rw [hd]; nlinarith

end ExchangeableBlockObstruction

/-! ## Part 3: Zero-Sum-Bank Equicorrelated Block Gram & PR Formula (Shared Module 18 Definitions) -/

section ZeroSumBankGramCollapse

/-- **Theorem 3a (Exact Equicorrelated Unit-Block Gram, Squared Distance & PR Formula in a Zero-Sum Bank):**
    For ANY `2 ≤ m`, ANY overlap `ρ ∈ [0, 1]`, and ANY orthonormal system
    `(c, e : Fin m → (Fin D → ℝ))` (`dotProduct c c = 1`, `∀ k, dotProduct c (e k) = 0`,
    `∀ k l, dotProduct (e k) (e l) = if k = l then 1 else 0`), define
    `z k := Real.sqrt ρ • c + Real.sqrt (1 - ρ) • e k`, Gram matrix `G k l := dotProduct (z k) (z l)`,
    and mirrored bank `bank := Fin.addCases z (fun k => -z k) : Fin (m + m) → (Fin D → ℝ)`. Then:
    1. Every `z k` has unit norm (`dotProduct (z k) (z k) = 1`), distinct indices satisfy
       `dotProduct (z k) (z l) = ρ` and squared separation `2 * (1 - ρ)`;
    2. `G = equiMat m ρ` identically, and `matPR G = (m : ℝ) / (1 + ((m : ℝ) - 1) * ρ ^ 2)`,
       whose closed-form expression is strictly decreasing for `0 ≤ ρ₁ < ρ₂`;
    3. `∀ k : Fin m, bank (Fin.castAdd m k) = z k` and `∑ idx : Fin (m + m), bank idx = 0`. -/
theorem exchangeable_unit_block_gram_and_pr_identity {m D : ℕ} (hm2 : 2 ≤ m)
    (ρ : ℝ) (hρ0 : 0 ≤ ρ) (hρ1 : ρ ≤ 1)
    (c : Fin D → ℝ) (e : Fin m → (Fin D → ℝ))
    (hc_unit : dotProduct c c = 1)
    (hce_orth : ∀ k : Fin m, dotProduct c (e k) = 0)
    (he_orthonorm : ∀ k l : Fin m, dotProduct (e k) (e l) = if k = l then 1 else 0) :
    let z : Fin m → (Fin D → ℝ) := fun k => Real.sqrt ρ • c + Real.sqrt (1 - ρ) • e k
    let G : Matrix (Fin m) (Fin m) ℝ := fun k l => dotProduct (z k) (z l)
    let bank : Fin (m + m) → (Fin D → ℝ) :=
      Fin.addCases z (fun k => -z k)
    (∀ k : Fin m, dotProduct (z k) (z k) = 1) ∧
    (∀ k l : Fin m, k ≠ l → dotProduct (z k) (z l) = ρ) ∧
    (∀ k l : Fin m, k ≠ l → dotProduct (z k - z l) (z k - z l) = 2 * (1 - ρ)) ∧
    (G = equiMat m ρ) ∧
    (matPR G = (m : ℝ) / (1 + ((m : ℝ) - 1) * ρ ^ 2)) ∧
    (∀ ρ₁ ρ₂ : ℝ, 0 ≤ ρ₁ → ρ₁ < ρ₂ →
      (m : ℝ) / (1 + ((m : ℝ) - 1) * ρ₂ ^ 2) < (m : ℝ) / (1 + ((m : ℝ) - 1) * ρ₁ ^ 2)) ∧
    (∀ k : Fin m, bank (Fin.castAdd m k) = z k) ∧
    (∑ idx : Fin (m + m), bank idx = 0) := by
  intro z G bank
  have h1mρ : 0 ≤ 1 - ρ := by linarith
  have hdot : ∀ k l : Fin m, dotProduct (z k) (z l) = if k = l then 1 else ρ := by
    intro k l
    dsimp only [z]
    have hexp : dotProduct (Real.sqrt ρ • c + Real.sqrt (1 - ρ) • e k)
        (Real.sqrt ρ • c + Real.sqrt (1 - ρ) • e l) =
        (Real.sqrt ρ) ^ 2 * dotProduct c c +
        Real.sqrt ρ * Real.sqrt (1 - ρ) * dotProduct c (e l) +
        Real.sqrt (1 - ρ) * Real.sqrt ρ * dotProduct c (e k) +
        (Real.sqrt (1 - ρ)) ^ 2 * dotProduct (e k) (e l) := by
      simp only [dotProduct, Pi.add_apply, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
      rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => by ring
    rw [hexp, Real.sq_sqrt hρ0, Real.sq_sqrt h1mρ, hc_unit, hce_orth l, hce_orth k, he_orthonorm k l]
    split_ifs <;> ring
  have hunit : ∀ k : Fin m, dotProduct (z k) (z k) = 1 := fun k => by rw [hdot k k, if_pos rfl]
  have hoff : ∀ k l : Fin m, k ≠ l → dotProduct (z k) (z l) = ρ := fun k l hkl => by
    rw [hdot k l, if_neg hkl]
  have hdist : ∀ k l : Fin m, k ≠ l → dotProduct (z k - z l) (z k - z l) = 2 * (1 - ρ) := by
    intro k l hkl
    have hexp : dotProduct (z k - z l) (z k - z l) =
        dotProduct (z k) (z k) - 2 * dotProduct (z k) (z l) + dotProduct (z l) (z l) := by
      simp only [dotProduct, Pi.sub_apply, Finset.mul_sum]
      rw [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => by ring
    rw [hexp, hunit k, hunit l, hoff k l hkl]; ring
  have hGeq : G = equiMat m ρ := by
    ext k l; exact hdot k l
  have hm_pos : (0 : ℝ) < (m : ℝ) := Nat.cast_pos.mpr (by omega)
  have hm_ge2 : (2 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm2
  have hm_ne : (m : ℝ) ≠ 0 := ne_of_gt hm_pos
  have hPR : matPR G = (m : ℝ) / (1 + ((m : ℝ) - 1) * ρ ^ 2) := by
    rw [hGeq]
    have htr : matTrace (equiMat m ρ) = (m : ℝ) := by unfold matTrace equiMat; simp
    have hfrob : matFrobSq (equiMat m ρ) = (m : ℝ) * (1 + ((m : ℝ) - 1) * ρ ^ 2) := by
      unfold matFrobSq equiMat
      have hrow : ∀ i : Fin m, ∑ j : Fin m, (if i = j then (1 : ℝ) else ρ) ^ 2 =
          1 + ((m : ℝ) - 1) * ρ ^ 2 := by
        intro i
        have hstep : ∑ j : Fin m, (if i = j then (1 : ℝ) else ρ) ^ 2 =
            (∑ j : Fin m, if i = j then (1 - ρ ^ 2) else 0) + (∑ _j : Fin m, ρ ^ 2) := by
          rw [← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun j _ => by split_ifs <;> ring
        rw [hstep, Finset.sum_ite_eq]
        simp only [Finset.mem_univ, ↓reduceIte, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
          nsmul_eq_mul]
        ring
      simp_rw [hrow]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    unfold matPR
    rw [htr, hfrob]
    have hden_ne : 1 + ((m : ℝ) - 1) * ρ ^ 2 ≠ 0 := by nlinarith [sq_nonneg ρ]
    field_simp [hm_ne, hden_ne]
  have hmono : ∀ ρ₁ ρ₂ : ℝ, 0 ≤ ρ₁ → ρ₁ < ρ₂ →
      (m : ℝ) / (1 + ((m : ℝ) - 1) * ρ₂ ^ 2) < (m : ℝ) / (1 + ((m : ℝ) - 1) * ρ₁ ^ 2) := by
    intro ρ₁ ρ₂ h1 hlt
    have hd1 : 0 < 1 + ((m : ℝ) - 1) * ρ₁ ^ 2 := by nlinarith [sq_nonneg ρ₁]
    have hd_lt : 1 + ((m : ℝ) - 1) * ρ₁ ^ 2 < 1 + ((m : ℝ) - 1) * ρ₂ ^ 2 := by
      have hsq : ρ₁ ^ 2 < ρ₂ ^ 2 := by nlinarith
      nlinarith
    exact div_lt_div_of_pos_left hm_pos hd1 hd_lt
  have hbank_left : ∀ k : Fin m, bank (Fin.castAdd m k) = z k := fun k => by
    dsimp only [bank]; exact Fin.addCases_left k
  have hzero_mean : ∑ idx : Fin (m + m), bank idx = 0 := by
    dsimp only [bank]
    rw [Fin.sum_univ_add]
    simp only [Fin.addCases_left, Fin.addCases_right, Finset.sum_neg_distrib, add_neg_cancel]
  exact ⟨hunit, hoff, hdist, hGeq, hPR, hmono, hbank_left, hzero_mean⟩

end ZeroSumBankGramCollapse

/-! ## Part 4: Cauchy–Schwarz Logit-Gap Bound & Orthonormal Slot Basis Separation -/

section LogitGapAndOrthogonalBasis

/-- **Theorem 4a (Cauchy–Schwarz Logit-Gap Bound vs. Orthonormal Slot Basis Separation):**
    1. **Cauchy–Schwarz logit-gap bound:** for ANY readout vector `h : Fin D → ℝ` and ANY two
       embedding vectors `z_a, z_b : Fin D → ℝ`:
       `(dotProduct h z_a - dotProduct h z_b) ^ 2 ≤ dotProduct h h * dotProduct (z_a - z_b) (z_a - z_b)`,
       and `z_a = z_b → dotProduct h z_a = dotProduct h z_b`.
    2. **Orthonormal slot basis separation:** for ANY `2 ≤ m ≤ D`, the standard orthonormal slot
       vectors `slot k j := if j.val = k.val then 1 else 0` (`k : Fin m`, `j : Fin D`) satisfy:
       - `dotProduct (slot k) (slot l) = if k = l then 1 else 0`;
       - distinct slots have squared separation `2`;
       - their `m × m` Gram matrix equals `1` with exact `matPR = m`;
       - unit readout `h = slot a` achieves logit gap `1` between target `a` and every rival `b ≠ a`. -/
theorem near_collapsed_logit_gap_bound_and_orthogonal_cure :
    (∀ {D : ℕ} (h z_a z_b : Fin D → ℝ),
      (dotProduct h z_a - dotProduct h z_b) ^ 2 ≤
        dotProduct h h * dotProduct (z_a - z_b) (z_a - z_b) ∧
      (z_a = z_b → dotProduct h z_a = dotProduct h z_b)) ∧
    (∀ {m D : ℕ}, 2 ≤ m → m ≤ D →
      let slot : Fin m → (Fin D → ℝ) := fun k j => if j.val = k.val then 1 else 0
      let G : Matrix (Fin m) (Fin m) ℝ := fun k l => dotProduct (slot k) (slot l)
      (∀ k l : Fin m, dotProduct (slot k) (slot l) = if k = l then 1 else 0) ∧
      (∀ k l : Fin m, k ≠ l → dotProduct (slot k - slot l) (slot k - slot l) = 2) ∧
      G = 1 ∧
      matPR G = (m : ℝ) ∧
      (∀ a b : Fin m, a ≠ b → dotProduct (slot a) (slot a) - dotProduct (slot a) (slot b) = 1)) := by
  constructor
  · intro D h z_a z_b
    constructor
    · have hsub : dotProduct h z_a - dotProduct h z_b = dotProduct h (z_a - z_b) := by
        simp only [dotProduct, Pi.sub_apply]
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [hsub]
      have hcs := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset (Fin D)) h (z_a - z_b)
      simpa only [dotProduct, sq] using hcs
    · intro heq; rw [heq]
  · intro m D hm2 hmD slot G
    have hdot : ∀ k l : Fin m, dotProduct (slot k) (slot l) = if k = l then 1 else 0 := by
      intro k l
      dsimp only [slot]
      simp only [dotProduct]
      let kD : Fin D := ⟨k.val, lt_of_lt_of_le k.isLt hmD⟩
      have hterm : ∀ j : Fin D,
          (if j.val = k.val then (1 : ℝ) else 0) * (if j.val = l.val then (1 : ℝ) else 0) =
          if j = kD then (if k = l then 1 else 0) else 0 := by
        intro j
        by_cases hj : j = kD
        · subst hj
          by_cases hkl : k = l
          · subst hkl; simp [kD]
          · have hne_val : k.val ≠ l.val := fun h => hkl (Fin.ext h)
            simp [kD, hkl, hne_val]
        · have hjne : j.val ≠ k.val := fun h => hj (Fin.ext h)
          simp [hj, hjne]
      simp_rw [hterm]
      simp
    have hdist : ∀ k l : Fin m, k ≠ l → dotProduct (slot k - slot l) (slot k - slot l) = 2 := by
      intro k l hkl
      have hexp : dotProduct (slot k - slot l) (slot k - slot l) =
          dotProduct (slot k) (slot k) - 2 * dotProduct (slot k) (slot l) + dotProduct (slot l) (slot l) := by
        simp only [dotProduct, Pi.sub_apply, Finset.mul_sum]
        rw [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [hexp, hdot k k, hdot l l, hdot k l, if_pos rfl, if_pos rfl, if_neg hkl]; ring
    have hG1 : G = 1 := by
      ext k l; change dotProduct (slot k) (slot l) = (1 : Matrix (Fin m) (Fin m) ℝ) k l
      rw [hdot k l, Matrix.one_apply]
    have hPR : matPR G = (m : ℝ) := by
      rw [hG1]
      unfold matPR matTrace matFrobSq
      have htr1 : ∑ i : Fin m, (1 : Matrix (Fin m) (Fin m) ℝ) i i = (m : ℝ) := by simp
      have hfrob1 : ∑ i : Fin m, ∑ j : Fin m, ((1 : Matrix (Fin m) (Fin m) ℝ) i j) ^ 2 = (m : ℝ) := by
        have hrow : ∀ i : Fin m, ∑ j : Fin m, ((1 : Matrix (Fin m) (Fin m) ℝ) i j) ^ 2 = 1 := by
          intro i
          have : ∀ j : Fin m, ((1 : Matrix (Fin m) (Fin m) ℝ) i j) ^ 2 = if i = j then 1 else 0 := by
            intro j; by_cases hij : i = j <;> simp [Matrix.one_apply, hij]
          simp [this]
        simp_rw [hrow]
        simp [Finset.sum_const, nsmul_eq_mul]
      have hm_ne : (m : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
      rw [htr1, hfrob1]; field_simp [hm_ne]
    have hgap : ∀ a b : Fin m, a ≠ b →
        dotProduct (slot a) (slot a) - dotProduct (slot a) (slot b) = 1 := by
      intro a b hab
      rw [hdot a a, hdot a b, if_pos rfl, if_neg hab]; ring
    exact ⟨hdot, hdist, hG1, hPR, hgap⟩

end LogitGapAndOrthogonalBasis

/-! ## Part 5: Non-Vacuity Witness (Instantiating Theorems 1a, 1b, 2a, 3a, 4a) -/

section NonVacuityWitness

/-- **Theorem 5 (Module 19 Non-Vacuity Witness — Instantiating Theorems 1a, 1b, 2a, 3a, 4a):**
    Explicit algebraic/real witness instantiating all five preceding theorems:
    1. Twin-row/col collapse, nonzero-eigenvalue eigenvector constancy, contrast kernel & directed
       singular collapse (1a & 1b): on the strictly non-symmetric `3 × 3` matrix
       `M_dir := ![![0, 0, 2], ![0, 0, 2], ![1, 1, 0]]` (`M_dir ≠ M_dirᵀ`) with doubly-twin `{0, 1}`:
       every linear projection collapses `(M_dir * P) 0 = (M_dir * P) 1`; the eigenvector
       `e_pos := ![1, 1, 1]` with nonzero eigenvalue `λ = 2` satisfies `e_pos 0 = e_pos 1`; the
       contrast vector `w_c := ![1, -1, 0]` lies in `ker(M_dir)`; singular triple `(2√2, u₁, v₁)`
       exhibits `u₁ 0 = u₁ 1`; and singular triple `(√2, u₂, v₂)` exhibits `v₂ 0 = v₂ 1`.
    2. Zero-diagonal negative-contrast eigenvalue & quadratic form (2a):
       - on the non-vacuous proper block `S = {0, 1}` of `M_ext := ![![0, 1/2, 3], ![1/2, 0, 5], ![7, 7, 0]]`
         (identical external column `M_ext 2 0 = 7 = M_ext 2 1`, asymmetric external rows `3 ≠ 5`),
         `w_c = ![1, -1, 0]` satisfies `M_ext *ᵥ w_c = (-1/2) • w_c` and negative quadratic form
         `dotProduct w_c (M_ext *ᵥ w_c) = -1 < 0`;
       - on `M_blk := ![![0, 1/2, 1/2], ![1/2, 0, 1/2], ![1/2, 1/2, 0]]` (`S = univ`), consensus
         `![1, 1, 1]` satisfies `M_blk *ᵥ ![1, 1, 1] = 1 • ![1, 1, 1]`.
    3. Zero-sum-bank equicorrelated block Gram PR (3a): for `m = 16`, `ρ = 97 / 100` in `Fin 17`,
       `G16 = equiMat 16 (97 / 100)`, `matPR G16 = 16 / (1 + 15 * (97 / 100)^2) < 11 / 10`,
       `∀ k, bank32 (Fin.castAdd 16 k) = z16 k`, and `∑ idx, bank32 idx = 0`.
    4. Zero-sum `4`-vector twin bank + Cauchy–Schwarz bound vs. orthonormal `Fin 16` slots (4a):
       `bank4 := ![![1, 0], ![1, 0], ![-1, 0], ![-1, 0]]` has `∑ bank4 = 0`, `bank4 0 = bank4 1`,
       and `∀ h, dotProduct h (bank4 0) = dotProduct h (bank4 1)`; Cauchy–Schwarz holds on
       `(![1, 1], ![1, 0], ![0, 1])`; and standard orthonormal `Fin 16` slots have `matPR = 16`
       and unit logit gap `1`. -/
theorem module19_nonvacuity_witness :
    let M_dir : Matrix (Fin 3) (Fin 3) ℝ := ![![0, 0, 2], ![0, 0, 2], ![1, 1, 0]]
    let w_c : Fin 3 → ℝ := ![1, -1, 0]
    let M_ext : Matrix (Fin 3) (Fin 3) ℝ := ![![0, 1 / 2, 3], ![1 / 2, 0, 5], ![7, 7, 0]]
    let M_blk : Matrix (Fin 3) (Fin 3) ℝ := ![![0, 1 / 2, 1 / 2], ![1 / 2, 0, 1 / 2], ![1 / 2, 1 / 2, 0]]
    let c17 : Fin 17 → ℝ := fun j => if j.val = 16 then 1 else 0
    let e17 : Fin 16 → (Fin 17 → ℝ) := fun k j => if j.val = k.val then 1 else 0
    let z16 : Fin 16 → (Fin 17 → ℝ) := fun k => Real.sqrt ((97 : ℝ) / 100) • c17 + Real.sqrt (1 - (97 : ℝ) / 100) • e17 k
    let G16 : Matrix (Fin 16) (Fin 16) ℝ := fun k l => dotProduct (z16 k) (z16 l)
    let bank32 : Fin (16 + 16) → (Fin 17 → ℝ) := Fin.addCases z16 (fun k => -z16 k)
    let bank4 : Fin 4 → (Fin 2 → ℝ) := ![![1, 0], ![1, 0], ![-1, 0], ![-1, 0]]
    -- (1) Non-symmetric twin-row/col collapse + λ=2 eigenvector + contrast kernel + directed left/right singular collapse (1a & 1b)
    (M_dir ≠ Matrix.transpose M_dir ∧
     (∀ {D : ℕ} (P : Matrix (Fin 3) (Fin D) ℝ), (M_dir * P) 0 = (M_dir * P) 1) ∧
     (Matrix.mulVec M_dir (![1, 1, 1] : Fin 3 → ℝ) = (2 : ℝ) • (![1, 1, 1] : Fin 3 → ℝ) ∧
      (![1, 1, 1] : Fin 3 → ℝ) 0 = (![1, 1, 1] : Fin 3 → ℝ) 1) ∧
     Matrix.mulVec M_dir w_c = 0 ∧
     (let u₁ : Fin 3 → ℝ := ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0]
      let v₁ : Fin 3 → ℝ := ![0, 0, 1]
      Matrix.mulVec M_dir v₁ = (2 * Real.sqrt 2) • u₁ ∧
      Matrix.mulVec (Matrix.transpose M_dir) u₁ = (2 * Real.sqrt 2) • v₁ ∧
      u₁ 0 = u₁ 1) ∧
     (let u₂ : Fin 3 → ℝ := ![0, 0, 1]
      let v₂ : Fin 3 → ℝ := ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0]
      Matrix.mulVec M_dir v₂ = Real.sqrt 2 • u₂ ∧
      Matrix.mulVec (Matrix.transpose M_dir) u₂ = Real.sqrt 2 • v₂ ∧
      v₂ 0 = v₂ 1)) ∧
    -- (2) Proper-block S={0,1} negative contrast eigenvalue & quadratic form (asymmetric external rows 3 ≠ 5) + consensus (2a)
    (Matrix.mulVec M_ext w_c = (-(1 : ℝ) / 2) • w_c ∧
     dotProduct w_c (Matrix.mulVec M_ext w_c) = -1 ∧
     dotProduct w_c (Matrix.mulVec M_ext w_c) < 0 ∧
     Matrix.mulVec M_blk (![1, 1, 1] : Fin 3 → ℝ) = (1 : ℝ) • (![1, 1, 1] : Fin 3 → ℝ)) ∧
    -- (3) m=16, ρ=97/100 zero-sum-bank equicorrelated Gram PR < 11/10 (3a)
    (G16 = equiMat 16 ((97 : ℝ) / 100) ∧
     matPR G16 = (16 : ℝ) / (1 + 15 * ((97 : ℝ) / 100) ^ 2) ∧
     matPR G16 < (11 : ℝ) / 10 ∧
     (∀ k : Fin 16, bank32 (Fin.castAdd 16 k) = z16 k) ∧
     ∑ idx : Fin (16 + 16), bank32 idx = 0) ∧
    -- (4) Concrete zero-sum 4-vector twin bank + Cauchy-Schwarz vs. orthonormal Fin 16 slot basis (4a)
    ((∑ idx : Fin 4, bank4 idx = 0 ∧
      bank4 0 = bank4 1 ∧
      ∀ h : Fin 2 → ℝ, dotProduct h (bank4 0) = dotProduct h (bank4 1)) ∧
     ((dotProduct (![1, 1] : Fin 2 → ℝ) ![1, 0] - dotProduct (![1, 1] : Fin 2 → ℝ) ![0, 1]) ^ 2 ≤
       dotProduct (![1, 1] : Fin 2 → ℝ) ![1, 1] *
       dotProduct ((![1, 0] : Fin 2 → ℝ) - ![0, 1]) ((![1, 0] : Fin 2 → ℝ) - ![0, 1])) ∧
     (let slot16 : Fin 16 → (Fin 16 → ℝ) := fun k j => if j.val = k.val then 1 else 0
      matPR (fun k l : Fin 16 => dotProduct (slot16 k) (slot16 l)) = 16 ∧
      ∀ a b : Fin 16, a ≠ b → dotProduct (slot16 a) (slot16 a) - dotProduct (slot16 a) (slot16 b) = 1)) := by
  intro M_dir w_c M_ext M_blk c17 e17 z16 G16 bank32 bank4
  -- Part (1): Theorems 1a & 1b on non-symmetric M_dir
  have hnonsym : M_dir ≠ Matrix.transpose M_dir := by
    intro h0
    have h02 : M_dir 0 2 = (Matrix.transpose M_dir) 0 2 := congrFun (congrFun h0 0) 2
    simp [M_dir, Matrix.transpose_apply] at h02
  have hrow01 : ∀ j : Fin 3, M_dir 0 j = M_dir 1 j := by
    intro j; fin_cases j <;> simp [M_dir]
  have hcol01 : ∀ i : Fin 3, M_dir i 0 = M_dir i 1 := by
    intro i; fin_cases i <;> simp [M_dir]
  have h1a := twin_row_linear_embedding_and_eigenvec_collapse M_dir
  have hS01_col : ∀ a ∈ ({0, 1} : Finset (Fin 3)), ∀ b ∈ ({0, 1} : Finset (Fin 3)),
      ∀ i : Fin 3, M_dir i a = M_dir i b := by
    intro a ha b hb i
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
    rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> fin_cases i <;> rfl
  have heig2 : Matrix.mulVec M_dir (![1, 1, 1] : Fin 3 → ℝ) = (2 : ℝ) • (![1, 1, 1] : Fin 3 → ℝ) := by
    ext i
    simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_three, Pi.smul_apply, smul_eq_mul]
    fin_cases i <;> simp [M_dir]
    norm_num
  have heig2_eq : (![1, 1, 1] : Fin 3 → ℝ) 0 = (![1, 1, 1] : Fin 3 → ℝ) 1 :=
    (h1a.1 0 1 hrow01).2 2 (![1, 1, 1] : Fin 3 → ℝ) (by norm_num) heig2
  have hker : Matrix.mulVec M_dir w_c = 0 :=
    h1a.2.2 {0, 1} hS01_col w_c
      (by simp [w_c])
      (by intro j hj; fin_cases j <;> simp [w_c] at hj ⊢)
  have hsqrt2_pos : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have hsqrt2_ne : Real.sqrt 2 ≠ 0 := ne_of_gt hsqrt2_pos
  have hsqrt2_sq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  have hsing1_l : Matrix.mulVec M_dir (![0, 0, 1] : Fin 3 → ℝ) =
      (2 * Real.sqrt 2) • (![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0] : Fin 3 → ℝ) := by
    ext i
    simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_three, Pi.smul_apply, smul_eq_mul]
    fin_cases i <;> simp [M_dir]
  have hsing1_r : Matrix.mulVec (Matrix.transpose M_dir)
      (![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0] : Fin 3 → ℝ) =
      (2 * Real.sqrt 2) • (![0, 0, 1] : Fin 3 → ℝ) := by
    ext i
    simp only [Matrix.mulVec, dotProduct, Matrix.transpose_apply, Fin.sum_univ_three, Pi.smul_apply, smul_eq_mul]
    fin_cases i <;> simp [M_dir]
    field_simp [hsqrt2_ne]; linarith
  have h1b_1 := directed_bipartite_twin_singular_collapse M_dir (2 * Real.sqrt 2)
    (![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0] : Fin 3 → ℝ) (![0, 0, 1] : Fin 3 → ℝ)
    (by positivity) hsing1_l hsing1_r
  have hsing2_l : Matrix.mulVec M_dir (![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0] : Fin 3 → ℝ) =
      Real.sqrt 2 • (![0, 0, 1] : Fin 3 → ℝ) := by
    ext i
    simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_three, Pi.smul_apply, smul_eq_mul]
    fin_cases i <;> simp [M_dir]
    field_simp [hsqrt2_ne]; linarith
  have hsing2_r : Matrix.mulVec (Matrix.transpose M_dir) (![0, 0, 1] : Fin 3 → ℝ) =
      Real.sqrt 2 • (![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0] : Fin 3 → ℝ) := by
    ext i
    simp only [Matrix.mulVec, dotProduct, Matrix.transpose_apply, Fin.sum_univ_three, Pi.smul_apply, smul_eq_mul]
    fin_cases i <;> simp [M_dir]
  have h1b_2 := directed_bipartite_twin_singular_collapse M_dir (Real.sqrt 2)
    (![0, 0, 1] : Fin 3 → ℝ) (![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0] : Fin 3 → ℝ)
    hsqrt2_ne hsing2_l hsing2_r
  -- Part (2): Theorem 2a on non-vacuous proper subset S = {0, 1} of M_ext AND on M_blk
  have hext_block : ∀ a ∈ ({0, 1} : Finset (Fin 3)), ∀ b ∈ ({0, 1} : Finset (Fin 3)),
      M_ext a b = if a = b then 0 else (1 : ℝ) / 2 := by
    intro a ha b hb
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
    rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> simp [M_ext]
  have hext_col : ∀ a ∈ ({0, 1} : Finset (Fin 3)), ∀ b ∈ ({0, 1} : Finset (Fin 3)),
      ∀ i : Fin 3, i ∉ ({0, 1} : Finset (Fin 3)) → M_ext i a = M_ext i b := by
    intro a ha b hb i hi
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb hi
    rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> fin_cases i <;> simp [M_ext] at hi ⊢
  have h2a_ext := exchangeable_block_contrast_eigenvalue_and_negative_quadratic M_ext {0, 1}
    0 ((1 : ℝ) / 2) hext_block hext_col
  have hw_sum01 : ∑ j ∈ ({0, 1} : Finset (Fin 3)), w_c j = 0 := by simp [w_c]
  have hw_supp01 : ∀ j : Fin 3, j ∉ ({0, 1} : Finset (Fin 3)) → w_c j = 0 := by
    intro j hj; fin_cases j <;> simp [w_c] at hj ⊢
  have hw_ne : w_c ≠ 0 := by
    intro h0; have := congrFun h0 0; norm_num [w_c] at this
  have h2a_neg := h2a_ext.2.1 rfl (by norm_num) w_c hw_sum01 hw_supp01 hw_ne
  have hblk_unif : ∀ a ∈ (Finset.univ : Finset (Fin 3)), ∀ b ∈ (Finset.univ : Finset (Fin 3)),
      M_blk a b = if a = b then 0 else (1 : ℝ) / 2 := by
    intro a _ b _; fin_cases a <;> fin_cases b <;> simp [M_blk]
  have h2a_blk := exchangeable_block_contrast_eigenvalue_and_negative_quadratic M_blk Finset.univ
    0 ((1 : ℝ) / 2) hblk_unif (by intro a _ b _ i hi; exact absurd (Finset.mem_univ i) hi)
  have h2a_cons := (h2a_blk.2.2 (fun i hi => absurd (Finset.mem_univ i) hi)).1
  -- Part (3): Theorem 3a on m=16, ρ=97/100
  have hc17_u : dotProduct c17 c17 = 1 := by
    simp only [dotProduct, c17]
    have hterm : ∀ j : Fin 17, (if j.val = 16 then (1 : ℝ) else 0) * (if j.val = 16 then 1 else 0) =
        if j = (16 : Fin 17) then 1 else 0 := by
      intro j; by_cases hj : j = (16 : Fin 17)
      · subst hj; simp
      · have hval : j.val ≠ 16 := fun h => hj (Fin.ext h)
        simp [hj, hval]
    simp_rw [hterm]
    simp only [Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
  have hce17 : ∀ k : Fin 16, dotProduct c17 (e17 k) = 0 := by
    intro k
    simp only [dotProduct, c17, e17]
    refine Finset.sum_eq_zero fun j _ => ?_
    by_cases h1 : j.val = 16
    · have h2 : (16 : ℕ) ≠ k.val := by omega
      simp [h1, h2]
    · simp [h1]
  have he17_on : ∀ k l : Fin 16, dotProduct (e17 k) (e17 l) = if k = l then 1 else 0 :=
    (near_collapsed_logit_gap_bound_and_orthogonal_cure.2 (m := 16) (D := 17) (by omega) (by omega)).1
  have h3a := exchangeable_unit_block_gram_and_pr_identity (m := 16) (D := 17) (by omega)
    ((97 : ℝ) / 100) (by norm_num) (by norm_num) c17 e17 hc17_u hce17 he17_on
  have hpr16_eq : matPR G16 = (16 : ℝ) / (1 + 15 * ((97 : ℝ) / 100) ^ 2) := by
    have h := h3a.2.2.2.2.1
    change matPR G16 = ((16 : ℕ) : ℝ) / (1 + (((16 : ℕ) : ℝ) - 1) * ((97 : ℝ) / 100) ^ 2) at h
    rw [h]; norm_num
  have hpr16_lt : matPR G16 < (11 : ℝ) / 10 := by
    rw [hpr16_eq]; norm_num
  -- Part (4): Concrete zero-sum 4-vector twin bank + Cauchy-Schwarz + Fin 16 orthonormal slots
  have hbank4_sum : ∑ idx : Fin 4, bank4 idx = 0 := by
    ext j; fin_cases j <;> simp [bank4, Fin.sum_univ_four]
  have hbank4_eq : bank4 0 = bank4 1 := by
    ext j; fin_cases j <;> simp [bank4]
  have h4a_orth := near_collapsed_logit_gap_bound_and_orthogonal_cure.2 (m := 16) (D := 16)
    (by omega) (by omega)
  refine ⟨?_, ?_, ?_, ?_⟩
  · exact ⟨hnonsym, (h1a.1 0 1 hrow01).1, ⟨heig2, heig2_eq⟩, hker,
        ⟨hsing1_l, hsing1_r, h1b_1.1 0 1 hrow01⟩,
        ⟨hsing2_l, hsing2_r, h1b_2.2.1 0 1 hcol01⟩⟩
  · refine ⟨?_, ?_, h2a_neg.2.2, ?_⟩
    · have hneg : -(1 : ℝ) / 2 = -((1 : ℝ) / 2) := by ring
      rw [hneg]; exact h2a_neg.1
    · rw [h2a_neg.2.1]; simp [w_c, Fin.sum_univ_three]; norm_num
    · have hind : (fun i : Fin 3 => if i ∈ (Finset.univ : Finset (Fin 3)) then (1 : ℝ) else 0) =
          (![1, 1, 1] : Fin 3 → ℝ) := by ext i; fin_cases i <;> simp
      rw [hind] at h2a_cons
      norm_num at h2a_cons
      simpa using h2a_cons
  · exact ⟨h3a.2.2.2.1, hpr16_eq, hpr16_lt, h3a.2.2.2.2.2.2.1, h3a.2.2.2.2.2.2.2⟩
  · refine ⟨⟨hbank4_sum, hbank4_eq, fun h => (near_collapsed_logit_gap_bound_and_orthogonal_cure.1 h (bank4 0) (bank4 1)).2 hbank4_eq⟩,
        (near_collapsed_logit_gap_bound_and_orthogonal_cure.1 (![1, 1] : Fin 2 → ℝ) ![1, 0] ![0, 1]).1,
        by simpa using h4a_orth.2.2.2.1, h4a_orth.2.2.2.2⟩

end NonVacuityWitness

/-! ## Registered Foundation Nodes (Module 19 — 6 Kernel-Checked Theorems, `root := .mathematics`) -/

section RegisteredNodes

def node_twin_row_linear_embedding_and_eigenvec_collapse : NodeMeta :=
  { decl := ``twin_row_linear_embedding_and_eigenvec_collapse,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT TWIN-TOKEN LINEAR, EIGENVECTOR & KERNEL COLLAPSE: row-twins a,b (∀ j, M a j = M b j) collapse under every linear projection (M*P) a = (M*P) b and every eigenvector with nonzero eigenvalue (λ ≠ 0, M*ᵥu = λ•u → u a = u b); pairwise row-twins on S force constancy of every nonzero-eigenvalue eigenvector on S, and pairwise column-twins on S place every zero-sum contrast vector supported on S in ker(M)",
    paper := "Foundation/Rung0_Substrate/ExchangeableSlotCollapseLaws.lean (Module 19, Part 1)" }

def node_directed_bipartite_twin_singular_collapse : NodeMeta :=
  { decl := ``directed_bipartite_twin_singular_collapse,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "DIRECTED BIPARTITE TWIN SINGULAR-VECTOR COLLAPSE: for any real matrix M and singular triple (σ, u, v) with σ ≠ 0, M*ᵥv = σ•u and Mᵀ*ᵥu = σ•v, row-twins force u a = u b, column-twins force v a = v b, and doubly-twin tokens satisfy u a = u b ∧ v a = v b",
    paper := "Foundation/Rung0_Substrate/ExchangeableSlotCollapseLaws.lean (Module 19, Part 1)" }

def node_exchangeable_block_contrast_eigenvalue_and_negative_quadratic : NodeMeta :=
  { decl := ``exchangeable_block_contrast_eigenvalue_and_negative_quadratic,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXCHANGEABLE-BLOCK CONTRAST EIGENVALUE & ZERO-DIAGONAL NEGATIVE QUADRATIC FORM: on any uniform block S (diag d, off-diag c, identical external columns M i a = M i b for i ∉ S), every zero-sum contrast vector w supported on S satisfies M*ᵥw = (d - c)•w (with strictly negative quadratic form -c ∑ w_i² < 0 when d = 0, c > 0, w ≠ 0); when external columns into Sᶜ vanish, indS satisfies M*ᵥindS = (d + (|S| - 1)c)•indS",
    paper := "Foundation/Rung0_Substrate/ExchangeableSlotCollapseLaws.lean (Module 19, Part 2)" }

def node_exchangeable_unit_block_gram_and_pr_identity : NodeMeta :=
  { decl := ``exchangeable_unit_block_gram_and_pr_identity,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ZERO-SUM-BANK EQUICORRELATED BLOCK GRAM & PR FORMULA (MODULE 18 DEFINITIONS): for m ≥ 2, ρ ∈ [0,1], and an orthonormal system (c, e) (c·c = 1, c·e_k = 0, e_k·e_l = δ_{kl}), unit vectors z_k = √ρ•c + √(1-ρ)•e_k have pairwise overlap ρ, squared separation 2(1-ρ), Gram G = equiMat m ρ, exact matPR G = m / (1 + (m - 1) ρ²) (strictly decreasing on [0, ∞)), and embed as the first m entries of a zero-sum mirrored bank (∑ bank = 0)",
    paper := "Foundation/Rung0_Substrate/ExchangeableSlotCollapseLaws.lean (Module 19, Part 3)" }

def node_near_collapsed_logit_gap_bound_and_orthogonal_cure : NodeMeta :=
  { decl := ``near_collapsed_logit_gap_bound_and_orthogonal_cure,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CAUCHY-SCHWARZ LOGIT-GAP BOUND VS. ORTHONORMAL SLOT BASIS SEPARATION: proves (h·z_a - h·z_b)² ≤ (h·h)((z_a - z_b)·(z_a - z_b)) and z_a = z_b → h·z_a = h·z_b, whereas orthonormal standard slots on Fin D (2 ≤ m ≤ D) achieve squared separation 2, G = 1, matPR = m, and unit logit gap 1",
    paper := "Foundation/Rung0_Substrate/ExchangeableSlotCollapseLaws.lean (Module 19, Part 4)" }

def node_module19_nonvacuity_witness : NodeMeta :=
  { decl := ``module19_nonvacuity_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "MODULE 19 NON-VACUITY WITNESS (THEOREMS 1a–4a): witnesses non-symmetric twin collapse, λ=2 eigenvector constancy & directed left/right singular collapse on M_dir; proper-block S={0,1} negative contrast eigenvalue -1/2 & quadratic form -1 on M_ext (asymmetric rows 3≠5) plus consensus +1 on M_blk; m=16 ρ=97/100 zero-sum-bank Gram PR < 11/10; and concrete zero-sum 4-vector twin bank vs orthonormal Fin 16 slot basis matPR = 16",
    paper := "Foundation/Rung0_Substrate/ExchangeableSlotCollapseLaws.lean (Module 19, Part 5)" }

end RegisteredNodes

end Foundation.Rung0.ExchangeableSlotCollapse

#print axioms Foundation.Rung0.ExchangeableSlotCollapse.twin_row_linear_embedding_and_eigenvec_collapse
#print axioms Foundation.Rung0.ExchangeableSlotCollapse.directed_bipartite_twin_singular_collapse
#print axioms Foundation.Rung0.ExchangeableSlotCollapse.exchangeable_block_contrast_eigenvalue_and_negative_quadratic
#print axioms Foundation.Rung0.ExchangeableSlotCollapse.exchangeable_unit_block_gram_and_pr_identity
#print axioms Foundation.Rung0.ExchangeableSlotCollapse.near_collapsed_logit_gap_bound_and_orthogonal_cure
#print axioms Foundation.Rung0.ExchangeableSlotCollapse.module19_nonvacuity_witness
