/-
Rung 0 (substrate) — VOCAL MANIFOLD DIMENSION SCALING, MULTI-SCALE TRAJECTORY DISAMBIGUATION,
BURG RESOLVENT FULL-RANK PRESERVATION, AND DIMENSION-INVARIANT LIVING `CliffordCLR` LAWS.

Companion Lean 4 formalization for Phase 1B (`D ∈ {32, 64, 128, 256}` full-rank ZeroNN
`LivingPlatonicManifold` vocal trajectory dimension sweep).

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + Rung-0 modules only, zero `sorry`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only):

1. **Full-Rank Burg Resolvent Spectral Positivity & Effective-Dimension Scaling
   (`burg_resolvent_full_rank_and_isotropic_pr_scaling`, `root := .mathematics`):**
   - For any finite spectrum `λ : Fin D → ℝ` with upper shift `τ` satisfying `∀ i, λ i < τ`,
     the Burg Resolvent weights `g i := (τ - λ i)⁻¹` are strictly positive on ALL `D` modes
     (`∀ i, 0 < g i`), strictly order-preserving (`λ i < λ j → g i < g j`), and for positive
     uniformly balanced resolvent weights on `D₁ < D₂` active modes, the Participation Ratio
     strictly expands (`(D₁ : ℝ) < (D₂ : ℝ)`) while spectral concentration strictly drops
     (`1 / (D₂ : ℝ) < 1 / (D₁ : ℝ)`).

2. **Nested Manifold Dimension Scaling Pythagorean Law (`nested_manifold_dimension_scaling_law`,
   `root := .mathematics`):**
   - In any real `InnerProductSpace ℝ E` with an orthonormal manifold basis `e : Fin D₂ → E`
     and `hD : D₁ ≤ D₂`, projecting any vocal state `y : E` onto the first `k` coordinates
     satisfies the exact Pythagorean decomposition
       `‖y - proj D₁ y‖² = ‖y - proj D₂ y‖² + ∑ i ∈ Finset.univ with D₁ ≤ i.val, ⟪e i, y⟫²`.
   - Hence residual error is monotonically non-increasing in dimension (`‖y - proj D₂ y‖² ≤ ‖y - proj D₁ y‖²`),
     and strictly decreases (`<`) if and only if at least one newly added dimension `i` (`D₁ ≤ i.val`)
     carries nonzero projection `⟪e i, y⟫ ≠ 0`.

3. **Multi-Scale `BellTransport` Trajectory Disambiguation (`multiscale_trajectory_disambiguation`,
   `root := .mathematics`):**
   - Splitting a multi-scale vocal trajectory state into instantaneous center `c : Fin d_c → ℝ`
     and log-spaced context `ctx : Fin d_x → ℝ` (`concatState c ctx : Fin (d_c + d_x) → ℝ`):
       - Exact Gram additivity: `gramMatrix (concat) = gramMatrix c + gramMatrix ctx`;
       - Exact squared separation: `‖concat c₁ ctx₁ - concat c₂ ctx₂‖² = ‖c₁ - c₂‖² + ‖ctx₁ - ctx₂‖²`;
       - Strict disambiguation witness: two trajectories sharing an identical instantaneous center
         (`c₁ = c₂`, zero single-frame distance) have strictly positive separation whenever their
         coarticulatory context differs (`ctx₁ ≠ ctx₂`).

4. **Dimension-Invariant `O(D)`-Equivariant Living `CliffordCLR` on `S^{D-1}`
   (`dimension_invariant_living_clifford_clr_on_sphere`, `root := .rooted`):**
   - For ANY manifold dimension `D : ℕ`, unit-sphere trajectory states `u, v : Fin D → ℝ`,
     and any orthogonal basis rotation `Q : Matrix (Fin D) (Fin D) ℝ` (`Qᵀ * Q = 1`):
       - Exact `O(D)` invariance of bond alignment `(Q *ᵥ u) ⬝ᵥ (Q *ᵥ v) = u ⬝ᵥ v` and of BOTH
         `vocalCLR_U1` and `vocalCLR_SU2` drifts;
       - Exact Spine specialization `vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K`;
       - Dimension-independent activation biconditional (`4 < c * r`), autonomous boundary release
         (`c * r ≤ 4 → drift < 0`), and strict interior-vs-boundary self-softening (`K_bdry < K_in`)
         across ALL dimensions `D` with zero dimension-dependent retuning of the threshold `r_c = 4`.

HARD BOUNDARY (do not round up):
- Proves exact deterministic spectral-resolvent positivity, finite-dimensional Hilbert-space
  Pythagorean projection scaling, multi-scale Euclidean/Gram additivity, and single-bond
  `O(D)`-invariant `CliffordCLR` ODE laws.
- Out-of-sample generalization error, noise amplification at excessive dimension (`IsotropySNRTradeoff`),
  and human perceptual naturalness across `D ∈ {32, 64, 128, 256}` remain empirical measurements.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CoupledVocalManifoldBridge
import Foundation.Rung0_Substrate.SharedResonance
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality
import Foundation.Rung0_Substrate.CliffordMotherPrimitive

open scoped BigOperators RealInnerProductSpace Matrix
open Finset Real Foundation.Meta

namespace Foundation.Rung0.VocalManifoldDimensionScaling

open Foundation.Rung0.CoupledVocalManifoldBridge
open Foundation.Rung0.CliffordMotherPrimitive
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.SharedResonance

noncomputable section

/-! ## Section 1: Full-Rank Burg Resolvent Positivity & Isotropic PR Scaling -/

/-- Closed-form Burg Resolvent spectral weight `g_i = (τ - λ_i)⁻¹`. -/
def resolventWeight (τ lam : ℝ) : ℝ := (τ - lam)⁻¹

/-- Diagonal participation ratio `(∑ w_i)^2 / (∑ w_i^2)` for nonnegative spectral weights. -/
def diagPR {D : ℕ} (w : Fin D → ℝ) : ℝ :=
  (∑ i : Fin D, w i) ^ 2 / ∑ i : Fin D, (w i) ^ 2

/-- For constant positive weights `w_i = c > 0` on `D > 0` modes, `diagPR w = D`. -/
lemma diagPR_const {D : ℕ} (hD : 0 < D) {c : ℝ} (hc : 0 < c) :
    diagPR (fun _ : Fin D => c) = (D : ℝ) := by
  unfold diagPR
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hDpos : (0 : ℝ) < (D : ℝ) := Nat.cast_pos.mpr hD
  field_simp [hDpos.ne', hc.ne']

/-- **Full-Rank Burg Resolvent Spectral Positivity & Effective-Dimension Scaling:**
Every mode of `(τ I - K)⁻¹` with `λ_i < τ` stays strictly positive (zero hard-cutoff collapse),
higher eigenvalues receive strictly larger resolvent weight, and expanding isotropic active
dimensions `0 < D₁ < D₂` strictly expands `diagPR` and strictly decreases concentration `1 / D`. -/
theorem burg_resolvent_full_rank_and_isotropic_pr_scaling {D D₁ D₂ : ℕ}
    (τ : ℝ) (lam : Fin D → ℝ) (hτ : ∀ i : Fin D, lam i < τ)
    (hD₁ : 0 < D₁) (hDlt : D₁ < D₂) {c : ℝ} (hc : 0 < c) :
    (∀ i : Fin D, 0 < resolventWeight τ (lam i)) ∧
      (∀ i j : Fin D, lam i < lam j → resolventWeight τ (lam i) < resolventWeight τ (lam j)) ∧
      (diagPR (fun _ : Fin D₁ => c) < diagPR (fun _ : Fin D₂ => c)) ∧
      ((1 : ℝ) / (D₂ : ℝ) < (1 : ℝ) / (D₁ : ℝ)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro i
    unfold resolventWeight
    exact inv_pos.mpr (sub_pos.mpr (hτ i))
  · intro i j hij
    unfold resolventWeight
    have hpos_j : 0 < τ - lam j := sub_pos.mpr (hτ j)
    have hlt : τ - lam j < τ - lam i := by linarith
    exact inv_strictAnti₀ hpos_j hlt
  · rw [diagPR_const hD₁ hc, diagPR_const (lt_trans hD₁ hDlt) hc]
    exact Nat.cast_lt.mpr hDlt
  · exact one_div_lt_one_div_of_lt (Nat.cast_pos.mpr hD₁) (Nat.cast_lt.mpr hDlt)

/-! ## Section 2: Nested Manifold Dimension Scaling Pythagorean Law -/

/-- Orthogonal projection of `y : E` onto a subset `S : Finset (Fin D)` of an orthonormal basis `e`. -/
def subProj {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {D : ℕ}
    (e : Fin D → E) (S : Finset (Fin D)) (y : E) : E :=
  ∑ i ∈ S, inner ℝ (e i) y • e i

/-- Inner product of `subProj e S y` with `e j` equals `⟪e j, y⟫` if `j ∈ S` and `0` otherwise. -/
lemma inner_subProj_basis {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {D : ℕ}
    {e : Fin D → E} (he : Orthonormal ℝ e) (S : Finset (Fin D)) (y : E) (j : Fin D) :
    inner ℝ (subProj e S y) (e j) = if j ∈ S then inner ℝ (e j) y else 0 := by
  unfold subProj
  rw [sum_inner]
  have hterm : ∀ i : Fin D, inner ℝ (inner ℝ (e i) y • e i) (e j) =
      if i = j then inner ℝ (e j) y else 0 := by
    intro i
    rw [inner_smul_left, RCLike.conj_to_real]
    by_cases h : i = j
    · subst h
      rw [if_pos rfl, real_inner_self_eq_norm_sq, he.1 i]
      ring
    · rw [if_neg h, he.2 h, mul_zero]
  simp_rw [hterm]
  simp [Finset.sum_ite_eq']

/-- Norm squared of `subProj e S y` equals `∑ i ∈ S, ⟪e i, y⟫²`. -/
lemma norm_sq_subProj {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {D : ℕ}
    {e : Fin D → E} (he : Orthonormal ℝ e) (S : Finset (Fin D)) (y : E) :
    ‖subProj e S y‖ ^ 2 = ∑ i ∈ S, (inner ℝ (e i) y) ^ 2 := by
  rw [← real_inner_self_eq_norm_sq]
  conv_lhs => arg 2; unfold subProj
  rw [sum_inner]
  refine Finset.sum_congr rfl fun j hj => ?_
  rw [inner_smul_left, RCLike.conj_to_real, real_inner_comm (subProj e S y) (e j),
    inner_subProj_basis he S y j, if_pos hj]
  ring

/-- Inner product of `y` with `subProj e S y` equals `∑ i ∈ S, ⟪e i, y⟫²`. -/
lemma inner_self_subProj {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {D : ℕ}
    {e : Fin D → E} (S : Finset (Fin D)) (y : E) :
    inner ℝ y (subProj e S y) = ∑ i ∈ S, (inner ℝ (e i) y) ^ 2 := by
  unfold subProj
  rw [inner_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [inner_smul_right, real_inner_comm (e j) y]
  ring

/-- Exact Bessel residual identity: `‖y - subProj e S y‖² = ‖y‖² - ∑ i ∈ S, ⟪e i, y⟫²`. -/
lemma norm_sq_sub_subProj {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {D : ℕ}
    {e : Fin D → E} (he : Orthonormal ℝ e) (S : Finset (Fin D)) (y : E) :
    ‖y - subProj e S y‖ ^ 2 = ‖y‖ ^ 2 - ∑ i ∈ S, (inner ℝ (e i) y) ^ 2 := by
  rw [norm_sub_sq_real, norm_sq_subProj he S y, inner_self_subProj S y]
  ring

/-- **Nested Manifold Dimension Scaling Pythagorean Law:**
For any nested subsets `S₁ ⊆ S₂` of an orthonormal manifold basis `e` (e.g., `D₁ ≤ D₂` active
resolvent axes), the approximation error splits orthogonally:
  `‖y - subProj e S₁ y‖² = ‖y - subProj e S₂ y‖² + ∑ i ∈ S₂ \ S₁, ⟪e i, y⟫²`.
Hence higher dimension never hurts approximation error and strictly reduces it iff at least one
newly added dimension has nonzero projection onto `y`. -/
theorem nested_manifold_dimension_scaling_law {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] {D : ℕ} {e : Fin D → E} (he : Orthonormal ℝ e)
    (S₁ S₂ : Finset (Fin D)) (hsub : S₁ ⊆ S₂) (y : E) :
    (‖y - subProj e S₁ y‖ ^ 2 =
        ‖y - subProj e S₂ y‖ ^ 2 + ∑ i ∈ S₂ \ S₁, (inner ℝ (e i) y) ^ 2) ∧
      (‖y - subProj e S₂ y‖ ^ 2 ≤ ‖y - subProj e S₁ y‖ ^ 2) ∧
      (‖y - subProj e S₂ y‖ ^ 2 < ‖y - subProj e S₁ y‖ ^ 2 ↔
        ∃ i ∈ S₂ \ S₁, inner ℝ (e i) y ≠ 0) := by
  have hsplit : ∑ i ∈ S₂, (inner ℝ (e i) y) ^ 2 =
      ∑ i ∈ S₁, (inner ℝ (e i) y) ^ 2 + ∑ i ∈ S₂ \ S₁, (inner ℝ (e i) y) ^ 2 := by
    rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset hsub]
  have hpyth : ‖y - subProj e S₁ y‖ ^ 2 =
      ‖y - subProj e S₂ y‖ ^ 2 + ∑ i ∈ S₂ \ S₁, (inner ℝ (e i) y) ^ 2 := by
    rw [norm_sq_sub_subProj he S₁ y, norm_sq_sub_subProj he S₂ y, hsplit]
    ring
  have hnonneg : 0 ≤ ∑ i ∈ S₂ \ S₁, (inner ℝ (e i) y) ^ 2 :=
    Finset.sum_nonneg fun i _ => sq_nonneg _
  refine ⟨hpyth, by linarith, ?_⟩
  constructor
  · intro hlt
    have hpos : 0 < ∑ i ∈ S₂ \ S₁, (inner ℝ (e i) y) ^ 2 := by linarith
    by_contra hall
    push Not at hall
    have hzero : ∑ i ∈ S₂ \ S₁, (inner ℝ (e i) y) ^ 2 = 0 :=
      Finset.sum_eq_zero fun i hi => by rw [hall i hi]; norm_num
    linarith
  · rintro ⟨i₀, hi₀, hne⟩
    have hpos : 0 < ∑ i ∈ S₂ \ S₁, (inner ℝ (e i) y) ^ 2 :=
      Finset.sum_pos' (fun i _ => sq_nonneg _) ⟨i₀, hi₀, sq_pos_of_ne_zero hne⟩
    linarith

/-! ## Section 3: Multi-Scale `BellTransport` Trajectory Disambiguation -/

/-- Concatenate instantaneous center coordinates `c : Fin d_c → ℝ` with multi-scale context
coordinates `ctx : Fin d_x → ℝ` into `Fin (d_c + d_x) → ℝ`. -/
def concatState {d_c d_x : ℕ} (c : Fin d_c → ℝ) (ctx : Fin d_x → ℝ) (i : Fin (d_c + d_x)) : ℝ :=
  if h : i.val < d_c then c ⟨i.val, h⟩ else ctx ⟨i.val - d_c, by omega⟩

lemma concatState_dot {d_c d_x : ℕ} (c₁ c₂ : Fin d_c → ℝ) (x₁ x₂ : Fin d_x → ℝ) :
    ZeroNNFrontier.dot (concatState c₁ x₁) (concatState c₂ x₂) =
      ZeroNNFrontier.dot c₁ c₂ + ZeroNNFrontier.dot x₁ x₂ := by
  unfold ZeroNNFrontier.dot
  rw [Fin.sum_univ_add]
  have hL1 : ∀ k : Fin d_c, concatState c₁ x₁ (Fin.castAdd d_x k) = c₁ k := fun k => by
    unfold concatState; simp [k.isLt]
  have hL2 : ∀ k : Fin d_c, concatState c₂ x₂ (Fin.castAdd d_x k) = c₂ k := fun k => by
    unfold concatState; simp [k.isLt]
  have hR1 : ∀ k : Fin d_x, concatState c₁ x₁ (Fin.natAdd d_c k) = x₁ k := fun k => by
    unfold concatState; simp
  have hR2 : ∀ k : Fin d_x, concatState c₂ x₂ (Fin.natAdd d_c k) = x₂ k := fun k => by
    unfold concatState; simp
  simp_rw [hL1, hL2, hR1, hR2]

lemma concatState_sub {d_c d_x : ℕ} (c₁ c₂ : Fin d_c → ℝ) (x₁ x₂ : Fin d_x → ℝ) :
    (fun i => concatState c₁ x₁ i - concatState c₂ x₂ i) =
      concatState (fun i => c₁ i - c₂ i) (fun i => x₁ i - x₂ i) := by
  funext i
  unfold concatState
  split_ifs <;> rfl

/-- **Multi-Scale `BellTransport` Trajectory Disambiguation Law:**
Stacking instantaneous vocal frames `c` with multi-scale context bells `ctx` adds their Gram
matrices and squared distances exactly; consequently, two utterances with an identical center frame
(`c₁ = c₂`, distance `0` in a single-frame space) are strictly separated whenever their
coarticulatory contexts differ (`ctx₁ ≠ ctx₂`). -/
theorem multiscale_trajectory_disambiguation {n d_c d_x : ℕ}
    (c : Fin n → Fin d_c → ℝ) (ctx : Fin n → Fin d_x → ℝ)
    (c₁ c₂ : Fin d_c → ℝ) (x₁ x₂ : Fin d_x → ℝ) :
    (gramMatrix (fun i => concatState (c i) (ctx i)) = gramMatrix c + gramMatrix ctx) ∧
      (errorSq (concatState c₁ x₁) (concatState c₂ x₂) = errorSq c₁ c₂ + errorSq x₁ x₂) ∧
      (c₁ = c₂ → x₁ ≠ x₂ → 0 < errorSq (concatState c₁ x₁) (concatState c₂ x₂)) := by
  have hgram : gramMatrix (fun i => concatState (c i) (ctx i)) = gramMatrix c + gramMatrix ctx := by
    ext i j
    simp only [gramMatrix, Matrix.of_apply, Matrix.add_apply]
    exact concatState_dot (c i) (c j) (ctx i) (ctx j)
  have herr : errorSq (concatState c₁ x₁) (concatState c₂ x₂) = errorSq c₁ c₂ + errorSq x₁ x₂ := by
    have hsq : ∀ {m : ℕ} (u v : Fin m → ℝ), errorSq u v = ZeroNNFrontier.dot (fun i => u i - v i) (fun i => u i - v i) := by
      intro m u v
      unfold errorSq ZeroNNFrontier.dot
      refine Finset.sum_congr rfl fun i _ => by ring
    rw [hsq, hsq, hsq, concatState_sub, concatState_dot]
  refine ⟨hgram, herr, ?_⟩
  intro hc hne
  rw [herr, hc]
  have hz : errorSq c₂ c₂ = 0 := by
    unfold errorSq
    simp
  rw [hz, zero_add]
  have hex : ∃ j : Fin d_x, x₁ j ≠ x₂ j := by
    by_contra hall
    push Not at hall
    exact hne (funext hall)
  obtain ⟨j₀, hj₀⟩ := hex
  unfold errorSq
  exact Finset.sum_pos' (fun j _ => sq_nonneg _) ⟨j₀, Finset.mem_univ j₀, sq_pos_of_ne_zero (sub_ne_zero.mpr hj₀)⟩

/-! ## Section 4: Dimension-Invariant `O(D)`-Equivariant Living `CliffordCLR` on `S^{D-1}` -/

/-- **HEADLINE (`root := .rooted`) — Dimension-Invariant `O(D)`-Equivariant Living `CliffordCLR`:**
For ANY manifold dimension `D` (`32, 64, 128, 256, ...`), orthogonal frame map `Q ∈ O(D)`, and
consecutive vocal states `u, v : Fin D → ℝ`, the alignment `u ⬝ᵥ v`, BOTH `U(1)` and `SU(2)`
living `CliffordCLR` drifts, the Spine specialization `Spine.clr`, the exact activation threshold
`4 < c * r`, autonomous boundary release `c * r ≤ 4`, and interior-vs-boundary self-softening
`K_bdry < K_in` hold identically with ZERO dimension-dependent threshold shift. -/
theorem dimension_invariant_living_clifford_clr_on_sphere {D : ℕ}
    (η r : ℝ) (hη : 0 < η) (hr : 0 < r)
    (Q : Matrix (Fin D) (Fin D) ℝ) (hQ : Qᵀ * Q = 1)
    (u v : Fin D → ℝ) :
    (∀ K, vocalCLR_U1 η r 1 K = Spine.clr η (1 / r) 0 K) ∧
      (∀ K, vocalCLR_U1 η r ((Q *ᵥ u) ⬝ᵥ (Q *ᵥ v)) K = vocalCLR_U1 η r (u ⬝ᵥ v) K ∧
        vocalCLR_SU2 η r ((Q *ᵥ u) ⬝ᵥ (Q *ᵥ v)) K = vocalCLR_SU2 η r (u ⬝ᵥ v) K) ∧
      (∀ c, 0 < c → ((∃! K, 0 < K ∧ vocalCLR_U1 η r c K = 0) ↔ 4 < c * r) ∧
        ((∃! K, 0 < K ∧ vocalCLR_SU2 η r c K = 0) ↔ 4 < c * r)) ∧
      (∀ c K, c * r ≤ 4 → 0 < K → vocalCLR_U1 η r c K < 0 ∧ vocalCLR_SU2 η r c K < 0) ∧
      (∀ c_bdry c_in K_bdry K_in, 0 < c_bdry → c_bdry < c_in → 0 < K_bdry → 0 < K_in →
        (vocalCLR_U1 η r c_bdry K_bdry = 0 → vocalCLR_U1 η r c_in K_in = 0 → K_bdry < K_in) ∧
        (vocalCLR_SU2 η r c_bdry K_bdry = 0 → vocalCLR_SU2 η r c_in K_in = 0 → K_bdry < K_in)) := by
  have hmain := living_clifford_clr_vocal_trajectory_laws (n := 1) (m := 1) η r hη hr Q Q 1 hQ hQ u v
  refine ⟨hmain.1, ?_, hmain.2.2.1, hmain.2.2.2.1, hmain.2.2.2.2.1⟩
  intro K
  rw [SharedResonance.inner Q hQ u v]
  exact ⟨rfl, rfl⟩

/-! ## Registered Foundation Nodes -/

def node_burg_resolvent_full_rank_and_isotropic_pr_scaling : NodeMeta :=
  { decl := ``burg_resolvent_full_rank_and_isotropic_pr_scaling, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: full-rank Burg Graph Laplacian Resolvent (tau I - K)^{-1} vs rank-collapsed Nematic Lohe"],
    title := "Full-rank Burg resolvent positivity and strict PR expansion as active manifold dimensions D1 < D2 grow",
    paper := "VocalManifoldDimensionScaling.lean; SpectralLoheNystromDuality.lean" }

def node_nested_manifold_dimension_scaling_law : NodeMeta :=
  { decl := ``nested_manifold_dimension_scaling_law, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: nested orthogonal manifold readout approximation error across D1 <= D2"],
    title := "Nested manifold dimension scaling Pythagorean law: error decreases strictly iff added axes carry nonzero vocal projection",
    paper := "VocalManifoldDimensionScaling.lean" }

def node_multiscale_trajectory_disambiguation : NodeMeta :=
  { decl := ``multiscale_trajectory_disambiguation, rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: instantaneous frame vs multi-scale BellTransport vocal trajectory coordinates"],
    title := "Multi-scale BellTransport vocal trajectory Gram additivity and strict disambiguation of identical center frames under distinct contexts",
    paper := "VocalManifoldDimensionScaling.lean; BellTransport.lean" }

def node_dimension_invariant_living_clifford_clr_on_sphere : NodeMeta :=
  { decl := ``dimension_invariant_living_clifford_clr_on_sphere, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: single-bond O(D)-invariant alignment-coupled CliffordCLR ODEs across arbitrary dimension D; empirical perceptual scaling remains tested"],
    title := "Dimension-invariant O(D)-equivariant living CliffordCLR on S^{D-1}: universal r_c = 4 threshold and boundary release across all manifold dimensions",
    paper := "VocalManifoldDimensionScaling.lean; CoupledVocalManifoldBridge.lean" }

end

end Foundation.Rung0.VocalManifoldDimensionScaling
