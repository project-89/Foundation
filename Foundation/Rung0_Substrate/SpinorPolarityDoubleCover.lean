/-
Rung 0 (substrate) — SPINOR POLARITY DOUBLE-COVER BRIDGE:
CENTRAL-SIGN NESTING, SQUARE-ROOT-OF-SIGN LOOP PARITY, UNIQUE SPHERE-MAXIMAL ANTIPODAL SEPARATION,
NON-ABELIAN COMMUTATOR ANTIPODALITY, AND QUOTIENT POLARITY BLINDNESS
(cross-program bridge connecting Dirac/Clifford spinors `2T`, `2^{1+4}_-` to nested polarity,
negation, and order-sensitive perspective-taking).

WHAT THIS MODULE PROVES (kernel-checked, zero custom axioms; Mathlib + `SemanticManifoldBridge`
+ `ActiveQuestioningAgency` + `BinaryTetrahedralObstruction` + `FrobeniusSchurObstruction`):
1. EUCLIDEAN METRIC BRIDGE & UNIQUE SPHERE-MAXIMAL ANTIPODALITY:
   * `sqDist_eq_dotProduct_sub` & `euclidDist_eq_euclidNorm_sub`: exact identification between
     `ActiveQuestioningAgency.euclidDist` and `SemanticManifoldBridge.euclidNorm (u - v)`.
   * `euclidDist_neg_self`: `euclidDist (-v) v = 2 * euclidNorm v`.
   * `euclidDist_le_two_mul_norm_of_eq_norm` & `antipodal_eq_two_mul_norm_iff`: for any two vectors
     `u, v` on the same sphere (`euclidNorm u = euclidNorm v`), `euclidDist u v ≤ 2 * euclidNorm v`,
     with equality if and only if `u = -v` (unique sphere-maximality of antipodal separation).
2. CENTRAL-SIGN NESTING, SQUARE-ROOT-OF-SIGN PARITY, AND COMMUTATOR ANTIPODALITY (`ρ z = -1`):
   * `spinor_z_pow_mulVec`: for any matrix representation `ρ : G →* Matrix (Fin n) (Fin n) ℝ` with
     `ρ z = -1`, arbitrary nesting depth `k` tracks exact sign parity:
     `ρ (z ^ k) *ᵥ v = (-1 : ℝ) ^ k • v`.
   * `spinor_polarity_loop_parity`: if `ρ z = -1` and `g * g = z`, then
     `ρ (g ^ (2 * k)) *ᵥ v = (-1 : ℝ) ^ k • v` (period-4 sign alternation: `4k` restores `+v`,
     `4k + 2` flips to `-v`).
   * `spinor_antipodal_separation` & `spinor_antipodal_separation_orth`: multiplying any word `w`
     by `z` produces exact antipodal vector flip `ρ (z * w.prod) *ᵥ v = -(ρ w.prod *ᵥ v)` and exact
     Euclidean separation `2 * euclidNorm (ρ w.prod *ᵥ v)`; when `ρ` is orthogonal, the separation
     is `2 * euclidNorm v`, attained on the sphere `euclidNorm u = euclidNorm v` if and only if
     `u = ρ (z * w.prod) *ᵥ v` (strictly positive whenever `v ≠ 0`).
   * `spinor_nonabelian_commutator_antipodal` & `abelian_rep_commutator_zero_sep` /
     `abelian_matrix_rep_commutator_zero_dist`: if `a * b = z * (b * a)` and `ρ z = -1`, then
     `ρ (a * b) *ᵥ v = -(ρ (b * a) *ᵥ v)` with Euclidean separation `2 * euclidNorm (ρ (b * a) *ᵥ v)`
     (`2 * euclidNorm v` when orthogonal), whereas any homomorphism with abelian image collapses
     `φ (a * b) = φ (b * a)` (`0` Euclidean separation for real matrix reps).
3. QUOTIENT POLARITY BLINDNESS & EXPLICIT `2T` / `2^{1+4}_-` INSTANTIATIONS:
   * `quotient_loop_parity_blind`: for ANY homomorphism `φ : G →* H` killing `z` (`φ z = 1`),
     (a) if `g * g = z` then `φ (g ^ (2 * k)) = 1` for every `k : ℕ`,
     (b) `φ (z * w.prod) = φ w.prod` for every word `w : List G`, and
     (c) if `a * b = z * (b * a)` then `φ (a * b) = φ (b * a)`.
   * Direct instantiations on `BinaryTetrahedral` (`2T`) and `Extraspecial32Minus` (`2^{1+4}_-`):
     - Order-4 square and anticommutator witnesses: `binaryTetrahedral_qI_sq`,
       `binaryTetrahedral_qI_qJ_anticomm`, `extraspecial32Minus_qi_sq`,
       `extraspecial32Minus_qi_qj_anticomm`.
     - Quotient blindness theorems: `binaryTetrahedral_so3_polarity_blind` (`2T →* SO(3)`),
       `extraspecial32Minus_so4_polarity_blind` (`2^{1+4}_- →* SO(4)`),
       `extraspecial32Minus_real_lt_eight_polarity_blind` (`2^{1+4}_- →* M_n(ℝ)` for `n < 8`),
       and strict nonzero-vector separation impossibility
       `extraspecial32Minus_real_lt_eight_no_polarity_separation` (`v ≠ 0` excludes `n = 0`).
     - Positive faithful orthogonal spinor witnesses:
       `binaryTetrahedralLeftOrth : BinaryTetrahedral →* Matrix (Fin 4) (Fin 4) ℝ` (faithful 4D
       orthogonal Hurwitz left-multiplication action with `zElem ↦ -1`, contrasting with `SO(3)`),
       and `rhoMinusSO8Mat : Extraspecial32Minus →* Matrix (Fin 8) (Fin 8) ℝ` (faithful 8D
       orthogonal realification from `FrobeniusSchurObstruction.rhoMinusSO8` with `zElem ↦ -1`,
       sharp at dimension `8` versus `n < 8` impossibility for `v ≠ 0`).

SCOPE (honest; do not round up):
- Pure group theory, real orthogonal representation theory, and finite-dimensional Euclidean (`ℓ²`)
  geometry over `ℝ`.
- Part 2 requires ONLY `ρ z = -1` (neither centrality of `z` nor `z ^ 2 = 1` is needed in the
  general monoid theorems; centrality and order-2 involution hold in the `2T` and `2^{1+4}_-`
  instantiations). In `spinor_polarity_loop_parity`, the general theorem certifies period-4 sign
  alternation from `ρ (g ^ 2) = -1` (which also occurs for ordinary `90°` planar rotations); the
  `720°` spinor double-cover interpretation applies specifically to double covers such as `2T`.
- For `2T`, the negative theorem covers `SO(3)` homomorphisms (`binaryTetrahedral_no_faithful_so3`),
  not all real representations of dimension `< 4`.
- Makes no empirical neural-network or natural-language-processing claims.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.SemanticManifoldBridge
import Foundation.Rung0_Substrate.ActiveQuestioningAgency
import Foundation.Rung0_Substrate.BinaryTetrahedralObstruction
import Foundation.Rung0_Substrate.FrobeniusSchurObstruction

namespace Foundation.Rung0.SpinorPolarityDoubleCover

open Foundation.Meta
open Foundation.Rung0.SemanticManifoldBridge
  (euclidNorm euclidNorm_nonneg euclidNorm_sq euclidNorm_neg euclidNorm_smul
   euclidNorm_add_le orth_preserves_euclidNorm)
open Foundation.Rung0.ActiveQuestioningAgency (sqDist euclidDist euclidDist_sq)
open Foundation.Rung0.BinaryTetrahedralObstruction
  (BinaryTetrahedral binaryTetrahedral_no_faithful_so3 hurwitzQuat)
open Foundation.Rung0.FrobeniusSchurObstruction
  (Extraspecial32Minus extraspecial32Minus_no_nonabelian_so4
   extraspecial32Minus_no_nonabelian_real_lt_eight rhoMinusSO8 rhoMinusSO8_injective
   realifyℂ4 realifyℂ4_neg realifyℂ4_one)
open scoped Matrix BigOperators Quaternion

/-! ## Part 1: Euclidean Metric Bridge & Unique Sphere-Maximal Antipodality -/

/-- Exact identity connecting `ActiveQuestioningAgency.sqDist` and `dotProduct (u - v) (u - v)`. -/
theorem sqDist_eq_dotProduct_sub {n : ℕ} (u v : Fin n → ℝ) :
    sqDist u v = dotProduct (u - v) (u - v) := by
  unfold sqDist dotProduct
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [Pi.sub_apply, sq]

/-- Exact identity connecting `ActiveQuestioningAgency.euclidDist` and
`SemanticManifoldBridge.euclidNorm (u - v)`. -/
theorem euclidDist_eq_euclidNorm_sub {n : ℕ} (u v : Fin n → ℝ) :
    euclidDist u v = euclidNorm (u - v) := by
  unfold euclidDist euclidNorm
  rw [sqDist_eq_dotProduct_sub]

/-- Nonzero vectors have strictly positive Euclidean norm. -/
lemma euclidNorm_pos_of_ne_zero {n : ℕ} {v : Fin n → ℝ} (hv : v ≠ 0) :
    0 < euclidNorm v := by
  have hnn := euclidNorm_nonneg v
  refine lt_of_le_of_ne hnn ?_
  intro h0
  apply hv
  have hdot : dotProduct v v = 0 := by
    rw [← euclidNorm_sq, ← h0]
    norm_num
  unfold dotProduct at hdot
  have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => mul_self_nonneg (v i))).mp hdot
  ext i
  exact mul_self_eq_zero.mp (hall i (Finset.mem_univ i))

/-- Exact antipodal separation: `euclidDist (-v) v = 2 * euclidNorm v`. -/
theorem euclidDist_neg_self {n : ℕ} (v : Fin n → ℝ) :
    euclidDist (-v) v = 2 * euclidNorm v := by
  rw [euclidDist_eq_euclidNorm_sub]
  have hsub : (-v) - v = (-2 : ℝ) • v := by
    ext i
    simp only [Pi.sub_apply, Pi.neg_apply, Pi.smul_apply, smul_eq_mul]
    ring
  rw [hsub, euclidNorm_smul]
  norm_num

/-- Sphere diameter upper bound: any two vectors of equal norm satisfy
`euclidDist u v ≤ 2 * euclidNorm v`. -/
theorem euclidDist_le_two_mul_norm_of_eq_norm {n : ℕ} {u v : Fin n → ℝ}
    (heq : euclidNorm u = euclidNorm v) :
    euclidDist u v ≤ 2 * euclidNorm v := by
  rw [euclidDist_eq_euclidNorm_sub, sub_eq_add_neg]
  have htri := euclidNorm_add_le u (-v)
  rw [euclidNorm_neg, heq] at htri
  linarith

/-- Unique sphere-maximality characterization: among vectors `u` on the sphere
`euclidNorm u = euclidNorm v`, `euclidDist u v = 2 * euclidNorm v` holds if and only if
`u = -v`. -/
theorem antipodal_eq_two_mul_norm_iff {n : ℕ} {u v : Fin n → ℝ}
    (heq : euclidNorm u = euclidNorm v) :
    euclidDist u v = 2 * euclidNorm v ↔ u = -v := by
  constructor
  · intro hdist
    have hsq : dotProduct (u - v) (u - v) = 4 * dotProduct v v := by
      have h1 : euclidDist u v ^ 2 = (2 * euclidNorm v) ^ 2 := by rw [hdist]
      rw [euclidDist_sq, sqDist_eq_dotProduct_sub, mul_pow, euclidNorm_sq] at h1
      linarith
    have hnorm_u : dotProduct u u = dotProduct v v := by
      rw [← euclidNorm_sq, ← euclidNorm_sq, heq]
    have hpar : dotProduct (u + v) (u + v) + dotProduct (u - v) (u - v) =
        2 * dotProduct u u + 2 * dotProduct v v := by
      simp only [dotProduct, Pi.add_apply, Pi.sub_apply]
      rw [← Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => by ring
    have hsum0 : dotProduct (u + v) (u + v) = 0 := by linarith
    have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => mul_self_nonneg ((u + v) i))).mp hsum0
    ext i
    have hi : u i + v i = 0 := mul_self_eq_zero.mp (hall i (Finset.mem_univ i))
    simp only [Pi.neg_apply]
    linarith
  · intro huv
    subst huv
    exact euclidDist_neg_self v

/-! ## Part 2: Central-Sign Nesting, Square-Root-of-Sign Parity & Commutator Antipodality -/

/-- **ARBITRARY-DEPTH SIGN-FLIP NESTING:**
for any matrix representation `ρ : G →* Matrix (Fin n) (Fin n) ℝ` sending `z` to `-1`,
applying `z ^ k` flips state polarity by exact parity `(-1 : ℝ) ^ k • v` at arbitrary nesting
depth `k : ℕ`. -/
theorem spinor_z_pow_mulVec {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) {z : G} (hz : ρ z = -1)
    (k : ℕ) (v : Fin n → ℝ) :
    ρ (z ^ k) *ᵥ v = (-1 : ℝ) ^ k • v := by
  induction k with
  | zero =>
    simp
  | succ k ih =>
    rw [pow_succ, map_mul, ← Matrix.mulVec_mulVec, hz, Matrix.neg_mulVec, Matrix.one_mulVec,
      Matrix.mulVec_neg, ih, pow_succ]
    ext i
    simp only [Pi.neg_apply, Pi.smul_apply, smul_eq_mul]
    ring

/-- **SQUARE-ROOT-OF-SIGN LOOP-PARITY LAW:**
if `ρ z = -1` and `g * g = z` (so `ρ (g ^ 2) = -1`), then iterating `g ^ 2` `k` times yields
`ρ (g ^ (2 * k)) *ᵥ v = (-1 : ℝ) ^ k • v`:
- Even counts (`g ^ (4 * k)`) restore `+v`;
- Odd counts (`g ^ (4 * k + 2)`) invert polarity to `-v`.
(In double covers such as `2T`, where `qI` covers a `180°` rotation, `g ^ 2` is a `360°` loop and
`g ^ 4` is a `720°` spinor cycle.) -/
theorem spinor_polarity_loop_parity {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) {g z : G} (hz : ρ z = -1) (hsq : g * g = z)
    (k : ℕ) (v : Fin n → ℝ) :
    ρ (g ^ (2 * k)) *ᵥ v = (-1 : ℝ) ^ k • v ∧
    ρ (g ^ (4 * k)) *ᵥ v = v ∧
    ρ (g ^ (4 * k + 2)) *ᵥ v = -v := by
  have hg2 : g ^ 2 = z := by simpa [sq] using hsq
  have h2k : ρ (g ^ (2 * k)) *ᵥ v = (-1 : ℝ) ^ k • v := by
    rw [pow_mul, hg2]
    exact spinor_z_pow_mulVec ρ hz k v
  have h4k : ρ (g ^ (4 * k)) *ᵥ v = v := by
    have h4 : 4 * k = 2 * (2 * k) := by ring
    rw [h4, pow_mul, hg2, spinor_z_pow_mulVec ρ hz (2 * k) v, Even.neg_one_pow (even_two_mul k),
      one_smul]
  have h4k2 : ρ (g ^ (4 * k + 2)) *ᵥ v = -v := by
    have h42 : 4 * k + 2 = 2 * (2 * k + 1) := by ring
    rw [h42, pow_mul, hg2, spinor_z_pow_mulVec ρ hz (2 * k + 1) v,
      Odd.neg_one_pow ⟨k, rfl⟩, neg_one_smul]
  exact ⟨h2k, h4k, h4k2⟩

/-- **ANTIPODAL SEPARATION (GENERAL MATRIX REPRESENTATION):**
for any representation `ρ : G →* Matrix (Fin n) (Fin n) ℝ` with `ρ z = -1`, any word `w : List G`,
and any state `v : Fin n → ℝ`, multiplying by `z` flips the transported vector to its exact
antipode `-(ρ w.prod *ᵥ v)` with Euclidean separation `2 * euclidNorm (ρ w.prod *ᵥ v)`. -/
theorem spinor_antipodal_separation {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) {z : G} (hz : ρ z = -1)
    (w : List G) (v : Fin n → ℝ) :
    ρ (z * w.prod) *ᵥ v = -(ρ w.prod *ᵥ v) ∧
    euclidDist (ρ (z * w.prod) *ᵥ v) (ρ w.prod *ᵥ v) = 2 * euclidNorm (ρ w.prod *ᵥ v) := by
  have hflip : ρ (z * w.prod) *ᵥ v = -(ρ w.prod *ᵥ v) := by
    rw [map_mul, hz, neg_mul, one_mul, Matrix.neg_mulVec]
  refine ⟨hflip, ?_⟩
  rw [hflip, euclidDist_neg_self]

/-- **UNIQUE SPHERE-MAXIMAL ANTIPODAL SEPARATION (ORTHOGONAL REPRESENTATION):**
when `(ρ w.prod)ᵀ * ρ w.prod = 1` (in particular for any orthogonal representation `ρ`) and
`ρ z = -1`, then for every state `v : Fin n → ℝ`:
1. `euclidDist (ρ (z * w.prod) *ᵥ v) (ρ w.prod *ᵥ v) = 2 * euclidNorm v`;
2. Every vector `u` on the sphere `euclidNorm u = euclidNorm v` satisfies
   `euclidDist u (ρ w.prod *ᵥ v) ≤ 2 * euclidNorm v`, with equality **if and only if**
   `u = ρ (z * w.prod) *ᵥ v` (strict unique maximum on the sphere);
3. For every nonzero state `v ≠ 0`, the separation is strictly positive and the two states are
   distinct. -/
theorem spinor_antipodal_separation_orth {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) {z : G} (hz : ρ z = -1)
    (w : List G) (horth : (ρ w.prod)ᵀ * ρ w.prod = 1) (v : Fin n → ℝ) :
    euclidDist (ρ (z * w.prod) *ᵥ v) (ρ w.prod *ᵥ v) = 2 * euclidNorm v ∧
    (∀ u : Fin n → ℝ, euclidNorm u = euclidNorm v →
      euclidDist u (ρ w.prod *ᵥ v) ≤ euclidDist (ρ (z * w.prod) *ᵥ v) (ρ w.prod *ᵥ v) ∧
      (euclidDist u (ρ w.prod *ᵥ v) = 2 * euclidNorm v ↔ u = ρ (z * w.prod) *ᵥ v)) ∧
    (v ≠ 0 → 0 < euclidDist (ρ (z * w.prod) *ᵥ v) (ρ w.prod *ᵥ v) ∧
      ρ (z * w.prod) *ᵥ v ≠ ρ w.prod *ᵥ v) := by
  have hbase := spinor_antipodal_separation ρ hz w v
  have hnorm : euclidNorm (ρ w.prod *ᵥ v) = euclidNorm v :=
    orth_preserves_euclidNorm horth v
  have hdist : euclidDist (ρ (z * w.prod) *ᵥ v) (ρ w.prod *ᵥ v) = 2 * euclidNorm v := by
    rw [hbase.2, hnorm]
  refine ⟨hdist, ?_, ?_⟩
  · intro u hu
    have heq_norm : euclidNorm u = euclidNorm (ρ w.prod *ᵥ v) := hu.trans hnorm.symm
    refine ⟨?_, ?_⟩
    · rw [hdist, ← hnorm]
      exact euclidDist_le_two_mul_norm_of_eq_norm heq_norm
    · rw [← hnorm, antipodal_eq_two_mul_norm_iff heq_norm, hbase.1]
  · intro hv
    have hpos : 0 < euclidDist (ρ (z * w.prod) *ᵥ v) (ρ w.prod *ᵥ v) := by
      rw [hdist]
      linarith [euclidNorm_pos_of_ne_zero hv]
    refine ⟨hpos, ?_⟩
    intro heq
    rw [heq] at hpos
    simp [euclidDist, sqDist] at hpos

/-- **NON-ABELIAN COMMUTATOR ANTIPODALITY (ORDER-SENSITIVE PERSPECTIVE TAKING):**
if two operators `a, b : G` anticommute through `z` (`a * b = z * (b * a)`) and `ρ z = -1`, then
reversing operator order flips the state to its exact antipode `ρ (a * b) *ᵥ v = -(ρ (b * a) *ᵥ v)`
with Euclidean separation `2 * euclidNorm (ρ (b * a) *ᵥ v)` (equal to `2 * euclidNorm v` whenever
`ρ (b * a)` is orthogonal). -/
theorem spinor_nonabelian_commutator_antipodal {G : Type*} [Monoid G] {n : ℕ}
    (ρ : G →* Matrix (Fin n) (Fin n) ℝ) {a b z : G}
    (hz : ρ z = -1) (hanti : a * b = z * (b * a)) (v : Fin n → ℝ) :
    ρ (a * b) *ᵥ v = -(ρ (b * a) *ᵥ v) ∧
    euclidDist (ρ (a * b) *ᵥ v) (ρ (b * a) *ᵥ v) = 2 * euclidNorm (ρ (b * a) *ᵥ v) ∧
    ((ρ (b * a))ᵀ * ρ (b * a) = 1 →
      euclidDist (ρ (a * b) *ᵥ v) (ρ (b * a) *ᵥ v) = 2 * euclidNorm v) := by
  have hflip : ρ (a * b) *ᵥ v = -(ρ (b * a) *ᵥ v) := by
    rw [hanti, map_mul, hz, neg_mul, one_mul, Matrix.neg_mulVec]
  have hdist : euclidDist (ρ (a * b) *ᵥ v) (ρ (b * a) *ᵥ v) = 2 * euclidNorm (ρ (b * a) *ᵥ v) := by
    rw [hflip, euclidDist_neg_self]
  refine ⟨hflip, hdist, fun horth => ?_⟩
  rw [hdist, orth_preserves_euclidNorm horth v]

/-- **ABELIAN ORDER BLINDNESS CONTRAST:**
any homomorphism `φ : G →* H` whose images of `a` and `b` commute (`φ a * φ b = φ b * φ a`)
satisfies `φ (a * b) = φ (b * a)`. -/
theorem abelian_rep_commutator_zero_sep {G H : Type*} [Monoid G] [Monoid H]
    (φ : G →* H) {a b : G} (hcomm : φ a * φ b = φ b * φ a) :
    φ (a * b) = φ (b * a) := by
  rw [map_mul, map_mul, hcomm]

/-- Matrix-vector specialization of `abelian_rep_commutator_zero_sep`: identically zero Euclidean
separation between `φ (a * b) *ᵥ v` and `φ (b * a) *ᵥ v`. -/
theorem abelian_matrix_rep_commutator_zero_dist {G : Type*} [Monoid G] {n : ℕ}
    (φ : G →* Matrix (Fin n) (Fin n) ℝ) {a b : G} (hcomm : φ a * φ b = φ b * φ a)
    (v : Fin n → ℝ) :
    φ (a * b) *ᵥ v = φ (b * a) *ᵥ v ∧
    euclidDist (φ (a * b) *ᵥ v) (φ (b * a) *ᵥ v) = 0 := by
  have h := abelian_rep_commutator_zero_sep φ hcomm
  rw [h]
  exact ⟨rfl, by simp [euclidDist, sqDist]⟩

/-! ## Part 3: Quotient Polarity Blindness & Direct `2T` / `2^{1+4}_-` Instantiations -/

/-- **QUOTIENT POLARITY & LOOP-PARITY BLINDNESS:**
for ANY homomorphism `φ : G →* H` killing `z` (`φ z = 1`):
1. Every square root `g` of `z` (`g * g = z`) collapses all even powers to the identity:
   `φ (g ^ (2 * k)) = 1` for every `k : ℕ`;
2. Every central-sign flip on any word `w : List G` is invisible: `φ (z * w.prod) = φ w.prod`;
3. Every anticommuting pair (`a * b = z * (b * a)`) collapses to commuting images:
   `φ (a * b) = φ (b * a)`. -/
theorem quotient_loop_parity_blind {G H : Type*} [Monoid G] [Monoid H]
    (φ : G →* H) {z : G} (hker : φ z = 1) :
    (∀ (g : G), g * g = z → ∀ k : ℕ, φ (g ^ (2 * k)) = 1) ∧
    (∀ w : List G, φ (z * w.prod) = φ w.prod) ∧
    (∀ a b : G, a * b = z * (b * a) → φ (a * b) = φ (b * a)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro g hsq k
    have hg2 : g ^ 2 = z := by simpa [sq] using hsq
    rw [pow_mul, hg2, map_pow, hker, one_pow]
  · intro w
    rw [map_mul, hker, one_mul]
  · intro a b hanti
    rw [hanti, map_mul, hker, one_mul]

/-! ### Instantiation 1: Binary Tetrahedral Group `2T` (`BinaryTetrahedral`) -/

/-- Order-4 square witness inside `2T`: `qI * qI = zElem`. -/
theorem binaryTetrahedral_qI_sq :
    BinaryTetrahedral.qI * BinaryTetrahedral.qI = BinaryTetrahedral.zElem := by
  apply Subtype.ext; apply Subtype.ext
  change BinaryTetrahedral.qI.1.1 * BinaryTetrahedral.qI.1.1 = BinaryTetrahedral.zElem.1.1
  apply Quaternion.ext <;>
    simp [BinaryTetrahedral.qI, BinaryTetrahedral.zElem, hurwitzQuat,
      Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]

/-- Anticommutator witness inside `2T`: `qI * qJ = zElem * (qJ * qI)`. -/
theorem binaryTetrahedral_qI_qJ_anticomm :
    BinaryTetrahedral.qI * BinaryTetrahedral.qJ =
      BinaryTetrahedral.zElem * (BinaryTetrahedral.qJ * BinaryTetrahedral.qI) := by
  apply Subtype.ext; apply Subtype.ext
  change BinaryTetrahedral.qI.1.1 * BinaryTetrahedral.qJ.1.1 =
    BinaryTetrahedral.zElem.1.1 * (BinaryTetrahedral.qJ.1.1 * BinaryTetrahedral.qI.1.1)
  apply Quaternion.ext <;>
    simp [BinaryTetrahedral.qI, BinaryTetrahedral.qJ, BinaryTetrahedral.zElem, hurwitzQuat,
      Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]

/-- **`2T →* SO(3)` QUOTIENT POLARITY BLINDNESS:**
every homomorphism `φ : BinaryTetrahedral →* SO(3)` kills `zElem`, collapses every loop
`φ (qI ^ (2 * k)) = 1`, collapses `φ (zElem * w.prod) = φ w.prod` at every word `w`, and collapses
the non-abelian commutator pair `φ (qI * qJ) = φ (qJ * qI)`. -/
theorem binaryTetrahedral_so3_polarity_blind
    (φ : BinaryTetrahedral →* Matrix.specialOrthogonalGroup (Fin 3) ℝ) :
    φ BinaryTetrahedral.zElem = 1 ∧
    (∀ k : ℕ, φ (BinaryTetrahedral.qI ^ (2 * k)) = 1) ∧
    (∀ w : List BinaryTetrahedral, φ (BinaryTetrahedral.zElem * w.prod) = φ w.prod) ∧
    φ (BinaryTetrahedral.qI * BinaryTetrahedral.qJ) =
      φ (BinaryTetrahedral.qJ * BinaryTetrahedral.qI) := by
  have hker : φ BinaryTetrahedral.zElem = 1 := (binaryTetrahedral_no_faithful_so3 φ).1
  obtain ⟨hloop, hword, hcomm⟩ := quotient_loop_parity_blind φ hker
  exact ⟨hker, hloop BinaryTetrahedral.qI binaryTetrahedral_qI_sq, hword,
    hcomm BinaryTetrahedral.qI BinaryTetrahedral.qJ binaryTetrahedral_qI_qJ_anticomm⟩

/-- Explicit 4×4 left-multiplication matrix of a quaternion `q ∈ ℍ` on `ℝ⁴ ≅ ℍ`. -/
def quatLeftMat (q : ℍ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![q.re,  -q.imI, -q.imJ, -q.imK;
     q.imI,  q.re,  -q.imK,  q.imJ;
     q.imJ,  q.imK,  q.re,  -q.imI;
     q.imK, -q.imJ,  q.imI,  q.re]

private lemma quatLeftMat_one : quatLeftMat (1 : ℍ) = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [quatLeftMat]

private lemma quatLeftMat_mul (p q : ℍ) :
    quatLeftMat (p * q) = quatLeftMat p * quatLeftMat q := by
  ext i j; fin_cases i <;> fin_cases j <;>
    (simp [quatLeftMat, Matrix.mul_apply, Fin.sum_univ_four,
      Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul, Quaternion.imK_mul]; ring)

private lemma quatLeftMat_transpose (q : ℍ) : (quatLeftMat q)ᵀ = quatLeftMat (star q) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [quatLeftMat]

private lemma quatLeftMat_injective : Function.Injective quatLeftMat := by
  intro p q h
  apply Quaternion.ext
  · simpa [quatLeftMat] using congrFun (congrFun h 0) 0
  · simpa [quatLeftMat] using congrFun (congrFun h 1) 0
  · simpa [quatLeftMat] using congrFun (congrFun h 2) 0
  · simpa [quatLeftMat] using congrFun (congrFun h 3) 0

/-- **EXPLICIT FAITHFUL 4D ORTHOGONAL REAL SPINOR REPRESENTATION OF `2T` (`BinaryTetrahedral`):**
left multiplication by Hurwitz unit quaternions on `ℝ⁴`, sending `zElem = -1` to `-I₄`. -/
noncomputable def binaryTetrahedralLeftOrth : BinaryTetrahedral →* Matrix (Fin 4) (Fin 4) ℝ where
  toFun g := quatLeftMat g.1.1
  map_one' := quatLeftMat_one
  map_mul' g h := quatLeftMat_mul g.1.1 h.1.1

theorem binaryTetrahedralLeftOrth_injective : Function.Injective binaryTetrahedralLeftOrth := by
  intro g h hEq
  apply Subtype.ext
  apply Subtype.ext
  exact quatLeftMat_injective hEq

theorem binaryTetrahedralLeftOrth_orth (g : BinaryTetrahedral) :
    (binaryTetrahedralLeftOrth g)ᵀ * binaryTetrahedralLeftOrth g = 1 := by
  change (quatLeftMat g.1.1)ᵀ * quatLeftMat g.1.1 = 1
  rw [quatLeftMat_transpose, ← quatLeftMat_mul, (Unitary.mem_iff.mp g.1.2).1, quatLeftMat_one]

theorem binaryTetrahedralLeftOrth_zElem :
    binaryTetrahedralLeftOrth BinaryTetrahedral.zElem = -1 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [binaryTetrahedralLeftOrth, quatLeftMat, BinaryTetrahedral.zElem, hurwitzQuat]

/-- **POSITIVE FAITHFUL `2T` 4D SPINOR WITNESS (CONTRAST WITH `SO(3)`):**
on `ℝ⁴`, `binaryTetrahedralLeftOrth` is injective, tracks exact period-4 loop parity on `qI`
(`qI ^ (2 * k) ↦ (-1) ^ k • v`), achieves unique sphere-maximal `2 ‖v‖` antipodal separation under
`zElem * w.prod`, and separates `qI * qJ` from `qJ * qI` by `2 ‖v‖`. -/
theorem binaryTetrahedral_spinor_realizes_polarity (w : List BinaryTetrahedral) (k : ℕ)
    (v : Fin 4 → ℝ) :
    Function.Injective binaryTetrahedralLeftOrth ∧
    binaryTetrahedralLeftOrth (BinaryTetrahedral.qI ^ (2 * k)) *ᵥ v = (-1 : ℝ) ^ k • v ∧
    euclidDist
      (binaryTetrahedralLeftOrth (BinaryTetrahedral.zElem * w.prod) *ᵥ v)
      (binaryTetrahedralLeftOrth w.prod *ᵥ v) = 2 * euclidNorm v ∧
    (∀ u : Fin 4 → ℝ, euclidNorm u = euclidNorm v →
      euclidDist u (binaryTetrahedralLeftOrth w.prod *ᵥ v) ≤ 2 * euclidNorm v ∧
      (euclidDist u (binaryTetrahedralLeftOrth w.prod *ᵥ v) = 2 * euclidNorm v ↔
        u = binaryTetrahedralLeftOrth (BinaryTetrahedral.zElem * w.prod) *ᵥ v)) ∧
    euclidDist
      (binaryTetrahedralLeftOrth (BinaryTetrahedral.qI * BinaryTetrahedral.qJ) *ᵥ v)
      (binaryTetrahedralLeftOrth (BinaryTetrahedral.qJ * BinaryTetrahedral.qI) *ᵥ v) =
        2 * euclidNorm v := by
  have hloop := (spinor_polarity_loop_parity binaryTetrahedralLeftOrth
    binaryTetrahedralLeftOrth_zElem binaryTetrahedral_qI_sq k v).1
  have hsep := spinor_antipodal_separation_orth binaryTetrahedralLeftOrth
    binaryTetrahedralLeftOrth_zElem w (binaryTetrahedralLeftOrth_orth w.prod) v
  have hcomm := (spinor_nonabelian_commutator_antipodal binaryTetrahedralLeftOrth
    binaryTetrahedralLeftOrth_zElem binaryTetrahedral_qI_qJ_anticomm v).2.2
    (binaryTetrahedralLeftOrth_orth (BinaryTetrahedral.qJ * BinaryTetrahedral.qI))
  refine ⟨binaryTetrahedralLeftOrth_injective, hloop, hsep.1, ?_, hcomm⟩
  intro u hu
  have hmax := hsep.2.1 u hu
  rw [hsep.1] at hmax
  exact hmax

/-! ### Instantiation 2: Order-32 Extraspecial Group `2^{1+4}_-` (`Extraspecial32Minus`) -/

/-- Order-4 square witness inside `2^{1+4}_-`: `qi * qi = zElem`. -/
theorem extraspecial32Minus_qi_sq :
    Extraspecial32Minus.qi * Extraspecial32Minus.qi = Extraspecial32Minus.zElem := by
  decide

/-- Anticommutator witness inside `2^{1+4}_-`: `qi * qj = zElem * (qj * qi)`. -/
theorem extraspecial32Minus_qi_qj_anticomm :
    Extraspecial32Minus.qi * Extraspecial32Minus.qj =
      Extraspecial32Minus.zElem * (Extraspecial32Minus.qj * Extraspecial32Minus.qi) := by
  decide

/-- **`2^{1+4}_- →* SO(4)` QUOTIENT POLARITY BLINDNESS:**
every homomorphism `φ : Extraspecial32Minus →* SO(4)` kills `zElem`, collapses every loop
`φ (qi ^ (2 * k)) = 1`, collapses `φ (zElem * w.prod) = φ w.prod`, and collapses
`φ (qi * qj) = φ (qj * qi)`. -/
theorem extraspecial32Minus_so4_polarity_blind
    (φ : Extraspecial32Minus →* Matrix.specialOrthogonalGroup (Fin 4) ℝ) :
    φ Extraspecial32Minus.zElem = 1 ∧
    (∀ k : ℕ, φ (Extraspecial32Minus.qi ^ (2 * k)) = 1) ∧
    (∀ w : List Extraspecial32Minus, φ (Extraspecial32Minus.zElem * w.prod) = φ w.prod) ∧
    φ (Extraspecial32Minus.qi * Extraspecial32Minus.qj) =
      φ (Extraspecial32Minus.qj * Extraspecial32Minus.qi) := by
  have hker : φ Extraspecial32Minus.zElem = 1 := (extraspecial32Minus_no_nonabelian_so4 φ).1
  obtain ⟨hloop, hword, hcomm⟩ := quotient_loop_parity_blind φ hker
  exact ⟨hker, hloop Extraspecial32Minus.qi extraspecial32Minus_qi_sq, hword,
    hcomm Extraspecial32Minus.qi Extraspecial32Minus.qj extraspecial32Minus_qi_qj_anticomm⟩

/-- **GENERAL REAL DIMENSION-`< 8` POLARITY BLINDNESS FOR `2^{1+4}_-`:**
for every dimension `n < 8` and every `σ : Extraspecial32Minus →* M_n(ℝ)`, `σ` kills `zElem` and
is completely blind to `qi` loop parity, central-sign word flips, and `qi, qj` order reversal. -/
theorem extraspecial32Minus_real_lt_eight_polarity_blind {n : ℕ} (hn : n < 8)
    (σ : Extraspecial32Minus →* Matrix (Fin n) (Fin n) ℝ) :
    σ Extraspecial32Minus.zElem = 1 ∧
    (∀ k : ℕ, σ (Extraspecial32Minus.qi ^ (2 * k)) = 1) ∧
    (∀ w : List Extraspecial32Minus, σ (Extraspecial32Minus.zElem * w.prod) = σ w.prod) ∧
    σ (Extraspecial32Minus.qi * Extraspecial32Minus.qj) =
      σ (Extraspecial32Minus.qj * Extraspecial32Minus.qi) := by
  have hker : σ Extraspecial32Minus.zElem = 1 :=
    (extraspecial32Minus_no_nonabelian_real_lt_eight hn σ).1
  obtain ⟨hloop, hword, hcomm⟩ := quotient_loop_parity_blind σ hker
  exact ⟨hker, hloop Extraspecial32Minus.qi extraspecial32Minus_qi_sq, hword,
    hcomm Extraspecial32Minus.qi Extraspecial32Minus.qj extraspecial32Minus_qi_qj_anticomm⟩

/-- **STRICT NONZERO-VECTOR POLARITY SEPARATION IMPOSSIBILITY IN DIMENSIONS `n < 8`:**
for every dimension `n < 8`, every real representation `σ : Extraspecial32Minus →* M_n(ℝ)`, every
word `w`, and every nonzero state `v ≠ 0` (which excludes the degenerate `n = 0` case), central-sign
flip separation is identically `0` and strictly below `2 * euclidNorm v`. -/
theorem extraspecial32Minus_real_lt_eight_no_polarity_separation {n : ℕ} (hn : n < 8)
    (σ : Extraspecial32Minus →* Matrix (Fin n) (Fin n) ℝ)
    (w : List Extraspecial32Minus) {v : Fin n → ℝ} (hv : v ≠ 0) :
    euclidDist (σ (Extraspecial32Minus.zElem * w.prod) *ᵥ v) (σ w.prod *ᵥ v) = 0 ∧
    euclidDist (σ (Extraspecial32Minus.zElem * w.prod) *ᵥ v) (σ w.prod *ᵥ v) < 2 * euclidNorm v := by
  have heq : σ (Extraspecial32Minus.zElem * w.prod) = σ w.prod :=
    (extraspecial32Minus_real_lt_eight_polarity_blind hn σ).2.2.1 w
  have hzero : euclidDist (σ (Extraspecial32Minus.zElem * w.prod) *ᵥ v) (σ w.prod *ᵥ v) = 0 := by
    rw [heq]
    simp [euclidDist, sqDist]
  exact ⟨hzero, by rw [hzero]; linarith [euclidNorm_pos_of_ne_zero hv]⟩

/-- Explicit 8D real orthogonal spinor representation of `2^{1+4}_-` lifted from
`FrobeniusSchurObstruction.rhoMinusSO8` into `Matrix (Fin 8) (Fin 8) ℝ`. -/
noncomputable def rhoMinusSO8Mat : Extraspecial32Minus →* Matrix (Fin 8) (Fin 8) ℝ :=
  (Matrix.specialOrthogonalGroup (Fin 8) ℝ).subtype.comp rhoMinusSO8

theorem rhoMinusSO8Mat_injective : Function.Injective rhoMinusSO8Mat :=
  Subtype.val_injective.comp rhoMinusSO8_injective

theorem rhoMinusSO8Mat_orth (g : Extraspecial32Minus) :
    (rhoMinusSO8Mat g)ᵀ * rhoMinusSO8Mat g = 1 :=
  (Matrix.mem_orthogonalGroup_iff' (Fin 8) ℝ).mp
    (Matrix.mem_specialOrthogonalGroup_iff.mp (rhoMinusSO8 g).2).1

theorem rhoMinusSO8Mat_zElem :
    rhoMinusSO8Mat Extraspecial32Minus.zElem = -1 := by
  have hz_comm : ∀ g : Extraspecial32Minus,
      Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ g *
        Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ Extraspecial32Minus.zElem =
      Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ Extraspecial32Minus.zElem *
        Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ g := by
    intro g
    rw [← map_mul, ← map_mul]
    congr 1
    revert g
    decide
  have hscalar := Foundation.Rung0.FrobeniusSchurObstruction.rhoMinus_centralizer_eq_scalar
    (Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ Extraspecial32Minus.zElem) hz_comm
  set c : ℂ := Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ Extraspecial32Minus.zElem 0 0
  have hsq : Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ Extraspecial32Minus.zElem *
      Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ Extraspecial32Minus.zElem = 1 := by
    rw [← map_mul, show Extraspecial32Minus.zElem * Extraspecial32Minus.zElem = 1 by decide, map_one]
  have hc2 : c ^ 2 = 1 := by
    have h00 := congrFun (congrFun hsq 0) 0
    rw [hscalar] at h00
    simp [Matrix.mul_apply, Fin.sum_univ_four] at h00
    simpa [sq] using h00
  have hc_ne1 : c ≠ 1 := by
    intro hc1
    have h1 : Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ Extraspecial32Minus.zElem =
        Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ 1 := by
      rw [hscalar, hc1, one_smul, map_one]
    exact Extraspecial32Minus.zElem_ne_one
      (Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ_injective h1)
  have hc_neg1 : c = -1 := (sq_eq_one_iff.mp hc2).resolve_left hc_ne1
  have hzC : Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ Extraspecial32Minus.zElem = -1 := by
    rw [hscalar, hc_neg1, neg_one_smul]
  change realifyℂ4 (Foundation.Rung0.FrobeniusSchurObstruction.rhoMinusℂ Extraspecial32Minus.zElem) = -1
  rw [hzC, realifyℂ4_neg, realifyℂ4_one]

/-- **POSITIVE FAITHFUL `2^{1+4}_-` SPINOR WITNESS IN `SO(8)` (SHARP DIMENSION-8 CONTRAST):**
on `ℝ⁸`, `rhoMinusSO8Mat` is injective, tracks exact loop parity on `qi`, achieves unique
sphere-maximal `2 ‖v‖` antipodal separation under `zElem * w.prod`, and separates `qi * qj` from
`qj * qi` by `2 ‖v‖` — contrasting with `extraspecial32Minus_real_lt_eight_no_polarity_separation`
for every nonzero state in every dimension `n < 8`. -/
theorem extraspecial32Minus_spinor_so8_realizes_polarity (w : List Extraspecial32Minus) (k : ℕ)
    (v : Fin 8 → ℝ) :
    Function.Injective rhoMinusSO8Mat ∧
    rhoMinusSO8Mat (Extraspecial32Minus.qi ^ (2 * k)) *ᵥ v = (-1 : ℝ) ^ k • v ∧
    euclidDist
      (rhoMinusSO8Mat (Extraspecial32Minus.zElem * w.prod) *ᵥ v)
      (rhoMinusSO8Mat w.prod *ᵥ v) = 2 * euclidNorm v ∧
    (∀ u : Fin 8 → ℝ, euclidNorm u = euclidNorm v →
      euclidDist u (rhoMinusSO8Mat w.prod *ᵥ v) ≤ 2 * euclidNorm v ∧
      (euclidDist u (rhoMinusSO8Mat w.prod *ᵥ v) = 2 * euclidNorm v ↔
        u = rhoMinusSO8Mat (Extraspecial32Minus.zElem * w.prod) *ᵥ v)) ∧
    euclidDist
      (rhoMinusSO8Mat (Extraspecial32Minus.qi * Extraspecial32Minus.qj) *ᵥ v)
      (rhoMinusSO8Mat (Extraspecial32Minus.qj * Extraspecial32Minus.qi) *ᵥ v) =
        2 * euclidNorm v := by
  have hloop := (spinor_polarity_loop_parity rhoMinusSO8Mat
    rhoMinusSO8Mat_zElem extraspecial32Minus_qi_sq k v).1
  have hsep := spinor_antipodal_separation_orth rhoMinusSO8Mat
    rhoMinusSO8Mat_zElem w (rhoMinusSO8Mat_orth w.prod) v
  have hcomm := (spinor_nonabelian_commutator_antipodal rhoMinusSO8Mat
    rhoMinusSO8Mat_zElem extraspecial32Minus_qi_qj_anticomm v).2.2
    (rhoMinusSO8Mat_orth (Extraspecial32Minus.qj * Extraspecial32Minus.qi))
  refine ⟨rhoMinusSO8Mat_injective, hloop, hsep.1, ?_, hcomm⟩
  intro u hu
  have hmax := hsep.2.1 u hu
  rw [hsep.1] at hmax
  exact hmax

/-! ## Registered Rung-0 nodes -/

def node_antipodal_eq_two_mul_norm_iff : NodeMeta :=
  { decl := ``antipodal_eq_two_mul_norm_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "UNIQUE SPHERE-MAXIMAL ANTIPODALITY: for vectors u, v of equal Euclidean norm, euclidDist u v = 2 * euclidNorm v iff u = -v",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_spinor_z_pow_mulVec : NodeMeta :=
  { decl := ``spinor_z_pow_mulVec, rung := 0, kind := .proven, root := .mathematics,
    title := "SIGN-FLIP NESTING PARITY: for any matrix representation ρ with ρ z = -1, arbitrary nesting depth k tracks exact sign polarity ρ (z ^ k) *ᵥ v = (-1) ^ k • v",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_spinor_polarity_loop_parity : NodeMeta :=
  { decl := ``spinor_polarity_loop_parity, rung := 0, kind := .proven, root := .mathematics,
    title := "SQUARE-ROOT-OF-SIGN PARITY LAW: if ρ z = -1 and g * g = z, then ρ (g ^ (2k)) *ᵥ v = (-1) ^ k • v (4k restores +v, 4k+2 inverts to -v)",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_spinor_antipodal_separation_orth : NodeMeta :=
  { decl := ``spinor_antipodal_separation_orth, rung := 0, kind := .proven, root := .mathematics,
    title := "UNIQUE SPHERE-MAXIMAL ANTIPODAL SEPARATION: when ρ z = -1 and ρ w.prod is orthogonal, ρ (z * w.prod) *ᵥ v is the unique maximizer of euclidDist to ρ w.prod *ᵥ v on the sphere of radius ‖v‖, attaining 2 ‖v‖",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_spinor_nonabelian_commutator_antipodal : NodeMeta :=
  { decl := ``spinor_nonabelian_commutator_antipodal, rung := 0, kind := .proven, root := .mathematics,
    title := "NON-ABELIAN COMMUTATOR ANTIPODALITY: if a * b = z * (b * a) and ρ z = -1, then ρ (a * b) *ᵥ v = -(ρ (b * a) *ᵥ v) with Euclidean separation 2 ‖ρ (b * a) *ᵥ v‖",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_abelian_matrix_rep_commutator_zero_dist : NodeMeta :=
  { decl := ``abelian_matrix_rep_commutator_zero_dist, rung := 0, kind := .proven, root := .mathematics,
    title := "ABELIAN ORDER-REVERSAL ZERO SEPARATION: whenever φ a * φ b = φ b * φ a in a real matrix representation, euclidDist (φ (a * b) *ᵥ v) (φ (b * a) *ᵥ v) = 0",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_quotient_loop_parity_blind : NodeMeta :=
  { decl := ``quotient_loop_parity_blind, rung := 0, kind := .proven, root := .mathematics,
    title := "QUOTIENT POLARITY & LOOP-PARITY BLINDNESS: any homomorphism φ killing z (φ z = 1) collapses φ (g ^ (2k)) = 1, φ (z * w.prod) = φ w.prod, and φ (a * b) = φ (b * a) for anticommuting pairs",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_binaryTetrahedral_so3_polarity_blind : NodeMeta :=
  { decl := ``binaryTetrahedral_so3_polarity_blind, rung := 0, kind := .proven, root := .mathematics,
    title := "2T → SO(3) POLARITY BLINDNESS: every homomorphism φ : BinaryTetrahedral →* SO(3) kills zElem, collapses φ (qI ^ (2k)) = 1, and forces φ (qI * qJ) = φ (qJ * qI)",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_binaryTetrahedral_spinor_realizes_polarity : NodeMeta :=
  { decl := ``binaryTetrahedral_spinor_realizes_polarity, rung := 0, kind := .proven, root := .mathematics,
    title := "2T FAITHFUL 4D ORTHOGONAL SPINOR POLARITY WITNESS: left Hurwitz quaternion action on ℝ⁴ is injective and realizes exact period-4 loop parity on qI and unique sphere-maximal 2 ‖v‖ antipodal and commutator separation",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_extraspecial32Minus_so4_polarity_blind : NodeMeta :=
  { decl := ``extraspecial32Minus_so4_polarity_blind, rung := 0, kind := .proven, root := .mathematics,
    title := "2^{1+4}_- → SO(4) POLARITY BLINDNESS: every homomorphism φ : Extraspecial32Minus →* SO(4) kills zElem, collapses φ (qi ^ (2k)) = 1, and forces φ (qi * qj) = φ (qj * qi)",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_extraspecial32Minus_real_lt_eight_polarity_blind : NodeMeta :=
  { decl := ``extraspecial32Minus_real_lt_eight_polarity_blind, rung := 0, kind := .proven, root := .mathematics,
    title := "2^{1+4}_- REAL DIMENSION-<8 POLARITY BLINDNESS: for every n < 8, every homomorphism σ : Extraspecial32Minus →* Mₙ(ℝ) kills zElem, collapses σ (qi ^ (2k)) = 1, and forces σ (qi * qj) = σ (qj * qi)",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_extraspecial32Minus_real_lt_eight_no_polarity_separation : NodeMeta :=
  { decl := ``extraspecial32Minus_real_lt_eight_no_polarity_separation, rung := 0, kind := .proven,
    root := .mathematics,
    title := "2^{1+4}_- DIMENSION-<8 ZERO SEPARATION: for every n < 8, σ : Extraspecial32Minus →* Mₙ(ℝ), and nonzero v ≠ 0, central-sign separation is 0 < 2 ‖v‖",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_rhoMinusSO8Mat_zElem : NodeMeta :=
  { decl := ``rhoMinusSO8Mat_zElem, rung := 0, kind := .proven, root := .mathematics,
    title := "SO(8) REALIFICATION CENTRAL-SIGN INVOLUTION: rhoMinusSO8Mat sends Extraspecial32Minus.zElem to -I₈ (proved via Schur centralizer + injectivity)",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

def node_extraspecial32Minus_spinor_so8_realizes_polarity : NodeMeta :=
  { decl := ``extraspecial32Minus_spinor_so8_realizes_polarity, rung := 0, kind := .proven,
    root := .mathematics,
    title := "2^{1+4}_- FAITHFUL SO(8) SPINOR POLARITY WITNESS: injective 8D realification rhoMinusSO8Mat realizes exact loop parity and unique sphere-maximal 2 ‖v‖ antipodal and commutator separation",
    paper := "SpinorPolarityDoubleCover.lean; Wave 8 Spinor-Polarity Bridge" }

end Foundation.Rung0.SpinorPolarityDoubleCover
