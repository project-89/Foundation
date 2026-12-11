/-
Rung 0 (substrate) — CRYSTALLIZED L2 META-COHERENCE WITNESS LATTICE:
EXACT O(n) EQUIVARIANCE (INCLUDING IMPROPER REFLECTIONS det Q = -1),
EXACT MODULE-76 `bistable_n3` NON-ABELIAN CLIFFORD-CLR (`R_gww`) THREE-REGIME PHASE DIAGRAM,
ITERATED REAFFERENT-CUT ZERO SELF-ECHO DRIFT VS. BOUNDED NONLINEAR UNCUT ECHO SATURATION,
NON-RIGIDITY ORTHOGONAL COEXISTENCE, DOMINANCE FLIP & ACTIVE REFUTATION EXTINCTION,
AND O(12)-COVARIANT CHORDAL NLERP WITNESS BLENDING ON S^{11}.

WHAT IS PROVEN (5 registered Rung-0 `NodeMeta` nodes; `0 sorry`; standard Lean foundations
`[propext, Classical.choice, Quot.sound]` only):

1. **`l2Witness_orth_equivariant_and_eigen_invariant`**:
   For every orthogonal matrix `Q : Matrix (Fin n) (Fin n) ℝ` (`Qᵀ * Q = 1`, automatically
   `Q * Qᵀ = 1`, explicitly including improper reflections `det Q = -1`), the rank-1 symmetric
   meta-coherence update `metaUpdate M α ξ = M + α • vecMulVec ξ ξ` and witness rotor
   conjugation `U ↦ Q * U * Qᵀ` satisfy:
   - exact `O(n)` equivariance `metaUpdate (Q * M * Qᵀ) α (Q *ᵥ ξ) = Q * metaUpdate M α ξ * Qᵀ`,
   - symmetry preservation (`Mᵀ = M → (metaUpdate M α ξ)ᵀ = metaUpdate M α ξ` and `(Q * M * Qᵀ)ᵀ = Q * M * Qᵀ`),
   - rotor conjugation homomorphism & orthogonality preservation (`Uᵀ * U = 1 → (Q * U * Qᵀ)ᵀ * (Q * U * Qᵀ) = 1`),
   - exact invariance of trace `trace (Q * M * Qᵀ) = trace M`, Frobenius norm squared
     `frobNormSq (Q * M * Qᵀ) = frobNormSq M`, and Rayleigh/quadratic form
     `quadForm (Q * M * Qᵀ) (Q *ᵥ v) = quadForm M v`, plus eigenvector transport,
   - explicit improper reflection witness `reflectFirst n` (`n ≥ 1`, instantiated at `n = 12` as
     `reflect12 : Matrix (Fin 12) (Fin 12) ℝ`) proving `reflect12ᵀ * reflect12 = 1`,
     `Matrix.det reflect12 = -1`, and direct application to all invariants at `n = 12`.

2. **`l2Witness_reafferent_cut_iterated_zero_drift`**:
   For the `ReafferentCut`-gated L2 witness transition `(M, U) ↦ (M', U')` over arbitrary
   `T : ℕ` self-emitted reflection steps (`∀ t < T, isSelf t = true`):
   - with `ReafferentCut` enabled (`reafferentCut = true`): exact zero drift `M_T = M_0` and
     `U_T = U_0` identically (zero hallucinated certainty across arbitrary reflection depth),
   - for the raw pre-CLR rank-1 write with `ReafferentCut` disabled (`reafferentCut = false`):
     exact trace telescoping `trace M_T = trace M_0 + ∑ t < T, α t * (ξ t ⬝ᵥ ξ t)`, strict
     separation `trace_cut < trace_uncut` and `quadForm_cut < quadForm_uncut` for `T ≥ 1`, `α₀ > 0`,
   - for the living nonlinear `R_gww` `CliffordCLR` trajectory `clrTrajGww` (`0 < η ≤ r / 2`,
     `4 < c * r`): the `ReafferentCut` cold-start mode stays identically `0` (`clrTrajGww η r c 0 t = 0`),
     while an uncut self-echo impulse `α > 0` stays strictly positive, ignites past `4 / 5` in
     finite steps into a hallucinated latched basin, AND remains strictly bounded by
     `max α (c * r / 2)` for all `t` (bounded nonlinear saturation — never diverging linearly to `∞`).

3. **`l2Witness_coldStart_bistable_crystallization_and_peeling`**:
   For the exact runtime Module-76 `mode="bistable_n3"` non-Abelian `CliffordCLR` response
   `R_gww k = (10 * k + 17 * k^3) / (20 + 7 * k^2 + 17 * k^3)`
   `= (0.5 * k + 0.85 * k^3) / (1 + 0.35 * k^2 + 0.85 * k^3)`
   and discrete Euler step `clrStepGww η r c k = k + η * (c * R_gww k - 2 * k / r)` under
   `0 < η ≤ r / 2`:
   - cold-start matrix `M_0 = 0` has zero basin depth (`trace 0 = 0`, `frobNormSq 0 = 0`, `quadForm 0 v = 0`),
   - **Slope & Turán overhang**: `R_gww 0 = 0`, `HasDerivAt R_gww (1 / 2) 0`, and
     `R_gww (4 / 5) / (4 / 5) = 1305 / 2074 > 1 / 2`, certifying a genuine 1st-order activation
     threshold `r_act ≤ 4148 / 1305 < 4`, plus bounded saturation `0 ≤ clrTrajGww ≤ max k₀ (c * r / 2)`,
   - **Regime A (Supercritical Cold-Start Ignition, `r_eff = c * r > 4`, runtime `c = 1, r = 26/5`)**:
     origin slope `(c * r - 4) / (2 * r) > 0`, strict positive drift on all `0 < k ≤ 4 / 5`
     (explicitly including runtime `21/50 = 0.42` and `9/20 = 0.45`), finite-time amplification from
     any cold-start impulse `k₀ > 0` into the persistent latched branch `> 4 / 5`, and upper
     fixed point `k_hi ∈ (2, 13/5)` at runtime `c = 1, r = 26/5`,
   - **Regime B (1st-Order GWW Bistable Sleep/Retention Window, `4148/1305 < r_eff < 4`,
     runtime `c = 18/25, r = 26/5 ⇒ r_eff = 468/125 = 3.744`)**:
     origin slope `(c * r - 4) / (2 * r) < 0`, geometric sub-threshold noise peeling to `0` for
     all `0 ≤ k₀` with `(17 * c * r - 14) * k₀ ^ 2 < 10 * (4 - c * r)` (explicitly covering all
     `0 ≤ k₀ ≤ 1 / 5` at runtime `r_eff = 468 / 125`), IVT existence of both a positive saddle
     `k_saddle ∈ (0, 4 / 5)` and an upper latched fixed point `k_hi ∈ (4 / 5, 2)`, persistent
     sleep retention `∀ t, 4 / 5 ≤ clrTrajGww η r c k₀ t` for every `k₀ ≥ 4 / 5`, and strict
     positive drift on `[4 / 5, 1]` with negative drift at `k = 2` at runtime `r_eff = 468 / 125`,
   - **Regime C (Subcritical Extinction / Refutation, `0 ≤ r_eff < 3`)**:
     exact global algebraic upper bound `∀ k ≥ 0, R_gww k ≤ (2 / 3) * k` (via the positive sum of
     squares `34 k^3 - 37 k^2 + 10 = 34 k (k - 1)^2 + 31 (k - 17/31)^2 + 21/31 > 0`), yielding
     strict geometric contraction `clrTrajGww η r c k₀ t ≤ (1 - η * (2/r - 2*c/3))^t * k₀ → 0`.

4. **`l2Witness_nonrigidity_theme_shift`**:
   On two orthogonal unit modes `e₁ ⊥ e₂` (`modalMetaTensor λ₁ λ₂ e₁ e₂ = λ₁ e₁ e₁ᵀ + λ₂ e₂ e₂ᵀ`):
   - **(a) Multi-Basin Coexistence & Dominance Flip** at exact runtime `r = 26/5`, self-supported
     `c₁ = 18/25` (`r_eff = 468/125 = 3.744`), externally corroborated `c₂ = 1` (`r_eff = 26/5 = 5.20`):
     fixed-point separation `4/5 < k_hi₁ < 2 < k_hi₂ < 13/5`, mode `e₁` remains stably latched
     `≥ 4 / 5` for all `t` (true multi-basin coexistence) while orthogonal `e₂` ignites from any
     cold-start impulse `lam₂₀ > 0` past `2` and surpasses `e₁` (`4/5 ≤ λ₁(t) < 2 < λ₂(t)` for all
     `t ≥ N`), flipping the dominant eigenmode cleanly,
   - **(b) Active Refutation / Subcritical Extinction** when corroboration is withdrawn
     (`0 ≤ c₁ * r < 3`) while `e₂` is externally corroborated (`4 < c₂ * r`, `lam₂₀ > 0`):
     refuted mode `λ₁(t) → 0` geometrically and drops strictly below `4 / 5` in finite steps while
     `λ₂(t)` latches strictly above `4 / 5`,
   - contrasted explicitly against a hardcoded static anchor `staticAnchorTraj e₁ t = e₁` (`0` drift
     and `0` alignment with `e₂` for all `t`).

5. **`l2Witness_nlerp_blend_orth_covariant_and_reafferent_zero_drift`**:
   For `coupleL2Witness sSelf sEmergent depth gain eps isSelf cut` implementing the chordal NLERP
   blend `unitVec ((1 - α) • sSelf + α • sEmergent)` with `α = gain * tanh depth` and suppression
   guard `(cut && isSelf) ∨ depth ≤ eps ∨ gain ≤ 0`:
   - exact `0`-drift under `ReafferentCut` (`isSelf = true, cut = true`), at cold start
     (`depth ≤ eps`), and for nonpositive gain (`gain ≤ 0`),
   - smooth gain bounds for `0 ≤ depth` and `0 ≤ gain ≤ 9 / 20`: `0 ≤ gain * tanh depth ≤ 9 / 20`,
     `1 / 10 ≤ 1 - 2 * (gain * tanh depth)` (antipodal singularity margin even if `tanh → 1`),
     strict bound `gain * tanh depth < gain` for `gain > 0`, strict positivity for `gain > 0, depth > 0`,
     and unconditional unit-sphere preservation `dotProduct s_out s_out = 1`,
   - strict alignment increase `sSelf · sEmergent < s_out · sEmergent` whenever active and non-collinear,
   - exact `O(n)` covariance for every `Qᵀ * Q = 1` and concrete `O(12)` improper-reflection
     covariance under `reflect12` (`det = -1`).

HONEST SCOPE:
- `isSelf : Bool` models the efference-copy self-emission flag; no biological efference-copy circuit
  or full numerical `12 × 12` eigensolver is formalized here.
- `R_gww k = (10 * k + 17 * k^3) / (20 + 7 * k^2 + 17 * k^3)` is the exact rational Module-76
  `mode="bistable_n3"` response evaluated in runtime `CliffordCLR`; finite-`N` Haar group integrals
  are outside this module.
- `coupleL2Witness` is chordal normalized linear interpolation (NLERP) on `S^{n-1}`, not
  constant-speed spherical geodesic SLERP.
-/
import Mathlib
import Foundation.Meta

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.CrystallizedL2WitnessLattice

open Foundation.Meta
open Filter Finset Matrix
open scoped BigOperators Matrix Topology

/-! ============================================================================
    SECTION 1 — MATRIX & VECTOR PRIMITIVES, O(n) EQUIVARIANCE & REFLECTION WITNESS
    ============================================================================ -/

section OrthEquivariance

/-- Symmetric rank-1 meta-coherence update `M' = M + α • (ξ ξᵀ)`. -/
def metaUpdate {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) (α : ℝ) (ξ : Fin n → ℝ) :
    Matrix (Fin n) (Fin n) ℝ :=
  M + α • Matrix.vecMulVec ξ ξ

/-- Squared Frobenius norm `‖M‖_F² = ∑_{i, j} M_{ij}²`. -/
def frobNormSq {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) : ℝ :=
  ∑ i : Fin n, ∑ j : Fin n, (M i j) ^ 2

/-- Rayleigh / quadratic form `vᵀ M v = dotProduct v (M *ᵥ v)`. -/
def quadForm {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) : ℝ :=
  dotProduct v (M *ᵥ v)

/-- Conjugation action `M ↦ Q M Qᵀ` of an orthogonal matrix `Q` on `n × n` matrices. -/
def conjMat {n : ℕ} (Q M : Matrix (Fin n) (Fin n) ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  Q * M * Qᵀ

/-- Explicit improper orthogonal reflection in `O(n)` (`n ≥ 1`): flips coordinate `0` and fixes
all other coordinates (`det = -1`). -/
def reflectFirst (n : ℕ) : Matrix (Fin n) (Fin n) ℝ :=
  Matrix.diagonal (fun i : Fin n => if i.val = 0 then (-1 : ℝ) else 1)

/-- Concrete `O(12)` improper reflection witness (`det = -1`). -/
abbrev reflect12 : Matrix (Fin 12) (Fin 12) ℝ := reflectFirst 12

lemma orth_mul_transpose {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1) :
    Q * Qᵀ = 1 :=
  mul_eq_one_comm.mp hQ

lemma reflectFirst_orth (n : ℕ) : (reflectFirst n)ᵀ * reflectFirst n = 1 := by
  ext i j
  rw [reflectFirst, Matrix.diagonal_transpose, Matrix.diagonal_mul_diagonal]
  by_cases hij : i = j
  · subst hij
    simp only [Matrix.diagonal_apply_eq, Matrix.one_apply_eq]
    split_ifs <;> ring
  · simp [Matrix.diagonal_apply_ne _ hij, Matrix.one_apply_ne hij]

lemma reflectFirst_det {n : ℕ} (hn : 0 < n) : Matrix.det (reflectFirst n) = -1 := by
  rw [reflectFirst, Matrix.det_diagonal]
  let i0 : Fin n := ⟨0, hn⟩
  rw [Finset.prod_eq_single i0]
  · simp [i0]
  · intro j _ hj
    have hval : j.val ≠ 0 := fun h => hj (Fin.ext h)
    simp [hval]
  · intro h; exact absurd (Finset.mem_univ i0) h

lemma reflect12_orth : reflect12ᵀ * reflect12 = 1 :=
  reflectFirst_orth 12

lemma reflect12_det : Matrix.det reflect12 = -1 :=
  reflectFirst_det (by omega)

lemma vecMulVec_mulVec_orth {n : ℕ} (Q : Matrix (Fin n) (Fin n) ℝ) (ξ : Fin n → ℝ) :
    Matrix.vecMulVec (Q *ᵥ ξ) (Q *ᵥ ξ) = Q * Matrix.vecMulVec ξ ξ * Qᵀ := by
  ext i j
  simp only [Matrix.vecMulVec_apply, Matrix.mul_apply, Matrix.transpose_apply,
    Matrix.mulVec, dotProduct]
  rw [Finset.sum_mul]
  trans ∑ k : Fin n, ∑ l : Fin n, Q i k * ξ k * (Q j l * ξ l)
  · refine Finset.sum_congr rfl fun k _ => ?_
    rw [Finset.mul_sum]
  · rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun l _ => ?_
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun k _ => by ring

lemma metaUpdate_orth_equivariant {n : ℕ} (Q M : Matrix (Fin n) (Fin n) ℝ) (α : ℝ)
    (ξ : Fin n → ℝ) :
    metaUpdate (conjMat Q M) α (Q *ᵥ ξ) = conjMat Q (metaUpdate M α ξ) := by
  unfold metaUpdate conjMat
  rw [vecMulVec_mulVec_orth, Matrix.mul_add, Matrix.add_mul,
    Matrix.mul_smul, Matrix.smul_mul]

lemma metaUpdate_symm {n : ℕ} {M : Matrix (Fin n) (Fin n) ℝ} (hM : Mᵀ = M)
    (α : ℝ) (ξ : Fin n → ℝ) :
    (metaUpdate M α ξ)ᵀ = metaUpdate M α ξ := by
  unfold metaUpdate
  rw [Matrix.transpose_add, hM, Matrix.transpose_smul, Matrix.transpose_vecMulVec]

lemma conjMat_symm {n : ℕ} {M : Matrix (Fin n) (Fin n) ℝ} (hM : Mᵀ = M)
    (Q : Matrix (Fin n) (Fin n) ℝ) :
    (conjMat Q M)ᵀ = conjMat Q M := by
  unfold conjMat
  rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose, hM, Matrix.mul_assoc]

lemma conjMat_mul {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1)
    (U₁ U₂ : Matrix (Fin n) (Fin n) ℝ) :
    conjMat Q U₁ * conjMat Q U₂ = conjMat Q (U₁ * U₂) := by
  unfold conjMat
  calc
    Q * U₁ * Qᵀ * (Q * U₂ * Qᵀ)
        = Q * U₁ * (Qᵀ * Q) * U₂ * Qᵀ := by simp only [Matrix.mul_assoc]
    _ = Q * (U₁ * U₂) * Qᵀ := by rw [hQ, Matrix.mul_one]; simp only [Matrix.mul_assoc]

lemma conjMat_orth_preserves {n : ℕ} {Q U : Matrix (Fin n) (Fin n) ℝ}
    (hQ : Qᵀ * Q = 1) (hU : Uᵀ * U = 1) :
    (conjMat Q U)ᵀ * conjMat Q U = 1 := by
  have hQ' : Q * Qᵀ = 1 := orth_mul_transpose hQ
  unfold conjMat
  calc
    (Q * U * Qᵀ)ᵀ * (Q * U * Qᵀ)
        = Q * Uᵀ * Qᵀ * (Q * U * Qᵀ) := by
          rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose]
          simp only [Matrix.mul_assoc]
    _ = Q * Uᵀ * (Qᵀ * Q) * U * Qᵀ := by simp only [Matrix.mul_assoc]
    _ = Q * (Uᵀ * U) * Qᵀ := by rw [hQ, Matrix.mul_one]; simp only [Matrix.mul_assoc]
    _ = 1 := by rw [hU, Matrix.mul_one, hQ']

lemma conjMat_mulVec {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1)
    (M : Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) :
    conjMat Q M *ᵥ (Q *ᵥ v) = Q *ᵥ (M *ᵥ v) := by
  unfold conjMat
  rw [Matrix.mulVec_mulVec, Matrix.mul_assoc (Q * M), hQ, Matrix.mul_one, ← Matrix.mulVec_mulVec]

lemma trace_conjMat {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1)
    (M : Matrix (Fin n) (Fin n) ℝ) :
    Matrix.trace (conjMat Q M) = Matrix.trace M := by
  unfold conjMat
  rw [Matrix.trace_mul_cycle, hQ, Matrix.one_mul]

lemma trace_vecMulVec {n : ℕ} (ξ : Fin n → ℝ) :
    Matrix.trace (Matrix.vecMulVec ξ ξ) = dotProduct ξ ξ := by
  simp [Matrix.trace, Matrix.diag_apply, Matrix.vecMulVec_apply, dotProduct]

lemma trace_metaUpdate {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) (α : ℝ) (ξ : Fin n → ℝ) :
    Matrix.trace (metaUpdate M α ξ) = Matrix.trace M + α * dotProduct ξ ξ := by
  unfold metaUpdate
  rw [Matrix.trace_add, Matrix.trace_smul, smul_eq_mul, trace_vecMulVec]

lemma frobNormSq_eq_trace_transpose_mul {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) :
    frobNormSq M = Matrix.trace (Mᵀ * M) := by
  unfold frobNormSq
  rw [Matrix.trace, Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply, sq]

lemma frobNormSq_conjMat {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1)
    (M : Matrix (Fin n) (Fin n) ℝ) :
    frobNormSq (conjMat Q M) = frobNormSq M := by
  rw [frobNormSq_eq_trace_transpose_mul, frobNormSq_eq_trace_transpose_mul]
  have hprod : (conjMat Q M)ᵀ * conjMat Q M = conjMat Q (Mᵀ * M) := by
    unfold conjMat
    calc
      (Q * M * Qᵀ)ᵀ * (Q * M * Qᵀ)
          = Q * Mᵀ * Qᵀ * (Q * M * Qᵀ) := by
            rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose]
            simp only [Matrix.mul_assoc]
      _ = Q * Mᵀ * (Qᵀ * Q) * M * Qᵀ := by simp only [Matrix.mul_assoc]
      _ = Q * (Mᵀ * M) * Qᵀ := by rw [hQ, Matrix.mul_one]; simp only [Matrix.mul_assoc]
  rw [hprod, trace_conjMat hQ]

lemma dotProduct_mulVec_orth {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1)
    (u v : Fin n → ℝ) :
    dotProduct (Q *ᵥ u) (Q *ᵥ v) = dotProduct u v := by
  have h : (Q *ᵥ u) ᵥ* Q = Qᵀ *ᵥ (Q *ᵥ u) := by
    ext j
    simp [Matrix.vecMul, Matrix.mulVec, dotProduct, mul_comm]
  rw [Matrix.dotProduct_mulVec, h, Matrix.mulVec_mulVec, hQ, Matrix.one_mulVec]

lemma quadForm_conjMat {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1)
    (M : Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) :
    quadForm (conjMat Q M) (Q *ᵥ v) = quadForm M v := by
  unfold quadForm
  rw [conjMat_mulVec hQ, dotProduct_mulVec_orth hQ]

lemma quadForm_vecMulVec {n : ℕ} (ξ v : Fin n → ℝ) :
    quadForm (Matrix.vecMulVec ξ ξ) v = (dotProduct ξ v) ^ 2 := by
  unfold quadForm
  simp only [dotProduct, Matrix.mulVec, Matrix.vecMulVec_apply]
  have h : ∀ i : Fin n, v i * ∑ j : Fin n, ξ i * ξ j * v j =
      (ξ i * v i) * ∑ j : Fin n, ξ j * v j := by
    intro i
    rw [Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  simp_rw [h]
  rw [← Finset.sum_mul, sq]

lemma quadForm_metaUpdate {n : ℕ} (M : Matrix (Fin n) (Fin n) ℝ) (α : ℝ) (ξ v : Fin n → ℝ) :
    quadForm (metaUpdate M α ξ) v = quadForm M v + α * (dotProduct ξ v) ^ 2 := by
  unfold quadForm metaUpdate
  rw [Matrix.add_mulVec, Matrix.smul_mulVec, dotProduct_add, dotProduct_smul, smul_eq_mul]
  change v ⬝ᵥ M *ᵥ v + α * quadForm (Matrix.vecMulVec ξ ξ) v = _
  rw [quadForm_vecMulVec]

lemma eigenvector_conjMat {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1)
    (M : Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) (lam : ℝ) (hv : M *ᵥ v = lam • v) :
    conjMat Q M *ᵥ (Q *ᵥ v) = lam • (Q *ᵥ v) := by
  rw [conjMat_mulVec hQ, hv, Matrix.mulVec_smul]

/-- **HEADLINE THEOREM 1 — Exact `O(n)` Equivariance & Spectral/Frobenius Invariance
(Explicitly Including Improper Reflections `det Q = -1`):**
Under every orthogonal matrix `Q ∈ O(n)` (`Qᵀ * Q = 1`, automatically `Q * Qᵀ = 1`),
the rank-1 symmetric meta-coherence update `metaUpdate`, witness rotor conjugation `conjMat`,
trace, Frobenius norm squared, quadratic/Rayleigh form, and eigenmode relations are all
exact `O(n)` invariants/equivariants — concretely witnessed at `n = 12` by the improper
reflection `reflect12` with `reflect12ᵀ * reflect12 = 1` and `Matrix.det reflect12 = -1`. -/
theorem l2Witness_orth_equivariant_and_eigen_invariant :
    (∀ {n : ℕ} (Q M U U₂ : Matrix (Fin n) (Fin n) ℝ) (α : ℝ) (ξ v : Fin n → ℝ),
      Qᵀ * Q = 1 →
      Q * Qᵀ = 1 ∧
      metaUpdate (conjMat Q M) α (Q *ᵥ ξ) = conjMat Q (metaUpdate M α ξ) ∧
      (Mᵀ = M → (metaUpdate M α ξ)ᵀ = metaUpdate M α ξ ∧ (conjMat Q M)ᵀ = conjMat Q M) ∧
      conjMat Q U * conjMat Q U₂ = conjMat Q (U * U₂) ∧
      (Uᵀ * U = 1 → (conjMat Q U)ᵀ * conjMat Q U = 1) ∧
      conjMat Q U *ᵥ (Q *ᵥ v) = Q *ᵥ (U *ᵥ v) ∧
      Matrix.trace (conjMat Q M) = Matrix.trace M ∧
      frobNormSq (conjMat Q M) = frobNormSq M ∧
      quadForm (conjMat Q M) (Q *ᵥ v) = quadForm M v ∧
      (∀ lam : ℝ, M *ᵥ v = lam • v → conjMat Q M *ᵥ (Q *ᵥ v) = lam • (Q *ᵥ v))) ∧
    (reflect12ᵀ * reflect12 = 1 ∧
      reflect12 * reflect12ᵀ = 1 ∧
      Matrix.det reflect12 = -1 ∧
      ∀ (M U : Matrix (Fin 12) (Fin 12) ℝ) (α : ℝ) (ξ v : Fin 12 → ℝ),
        metaUpdate (conjMat reflect12 M) α (reflect12 *ᵥ ξ) = conjMat reflect12 (metaUpdate M α ξ) ∧
        Matrix.trace (conjMat reflect12 M) = Matrix.trace M ∧
        frobNormSq (conjMat reflect12 M) = frobNormSq M ∧
        quadForm (conjMat reflect12 M) (reflect12 *ᵥ v) = quadForm M v ∧
        (Uᵀ * U = 1 → (conjMat reflect12 U)ᵀ * conjMat reflect12 U = 1)) := by
  refine ⟨fun Q M U U₂ α ξ v hQ => ?_, ?_⟩
  · exact ⟨orth_mul_transpose hQ,
      metaUpdate_orth_equivariant Q M α ξ,
      fun hM => ⟨metaUpdate_symm hM α ξ, conjMat_symm hM Q⟩,
      conjMat_mul hQ U U₂,
      fun hU => conjMat_orth_preserves hQ hU,
      conjMat_mulVec hQ U v,
      trace_conjMat hQ M,
      frobNormSq_conjMat hQ M,
      quadForm_conjMat hQ M v,
      fun lam hv => eigenvector_conjMat hQ M v lam hv⟩
  · refine ⟨reflect12_orth, orth_mul_transpose reflect12_orth, reflect12_det,
      fun M U α ξ v => ?_⟩
    exact ⟨metaUpdate_orth_equivariant reflect12 M α ξ,
      trace_conjMat reflect12_orth M,
      frobNormSq_conjMat reflect12_orth M,
      quadForm_conjMat reflect12_orth M v,
      fun hU => conjMat_orth_preserves reflect12_orth hU⟩

end OrthEquivariance

/-! ============================================================================
    SECTION 2 — EXACT MODULE-76 `bistable_n3` (`R_gww`) LIVING CLIFFORD-CLR
    THREE-REGIME PHASE DIAGRAM
    ============================================================================ -/

section BistableGwwCLR

/-- Exact Module-76 runtime `mode="bistable_n3"` non-Abelian `CliffordCLR` response
`r_nonabelian_bistable`:
`R_gww(k) = (10 k + 17 k^3) / (20 + 7 k^2 + 17 k^3)`
`= (0.5 k + 0.85 k^3) / (1 + 0.35 k^2 + 0.85 k^3)`. -/
noncomputable def R_gww (k : ℝ) : ℝ :=
  (10 * k + 17 * k ^ 3) / (20 + 7 * k ^ 2 + 17 * k ^ 3)

/-- Single explicit Euler step of living alignment-coupled `R_gww` `CliffordCLR`:
`clrStepGww η r c k = k + η * (c * R_gww k - 2 * k / r)`. -/
noncomputable def clrStepGww (η r c k : ℝ) : ℝ :=
  k + η * (c * R_gww k - 2 * k / r)

/-- Iterated `n`-step living `R_gww` `CliffordCLR` eigenmode trajectory. -/
noncomputable def clrTrajGww (η r c k₀ : ℝ) : ℕ → ℝ
  | 0 => k₀
  | n + 1 => clrStepGww η r c (clrTrajGww η r c k₀ n)

lemma R_gww_den_pos {k : ℝ} (hk : 0 ≤ k) : 0 < 20 + 7 * k ^ 2 + 17 * k ^ 3 := by
  positivity

lemma R_gww_eq_runtime_form (k : ℝ) :
    R_gww k = ((1 / 2 : ℝ) * k + (17 / 20 : ℝ) * k ^ 3) /
      (1 + (7 / 20 : ℝ) * k ^ 2 + (17 / 20 : ℝ) * k ^ 3) := by
  unfold R_gww
  have hnum : (1 / 2 : ℝ) * k + (17 / 20 : ℝ) * k ^ 3 = (10 * k + 17 * k ^ 3) / 20 := by ring
  have hden : 1 + (7 / 20 : ℝ) * k ^ 2 + (17 / 20 : ℝ) * k ^ 3 =
      (20 + 7 * k ^ 2 + 17 * k ^ 3) / 20 := by ring
  rw [hnum, hden, div_div_div_cancel_right₀ (by norm_num : (20 : ℝ) ≠ 0)]

lemma R_gww_zero : R_gww 0 = 0 := by
  simp [R_gww]

lemma R_gww_bounds {k : ℝ} (hk : 0 ≤ k) :
    0 ≤ R_gww k ∧ R_gww k < 1 ∧ (0 < k → 0 < R_gww k) := by
  unfold R_gww
  have hden : 0 < 20 + 7 * k ^ 2 + 17 * k ^ 3 := R_gww_den_pos hk
  refine ⟨div_nonneg (by positivity) hden.le, ?_, fun hkpos => div_pos (by positivity) hden⟩
  rw [div_lt_one hden]
  nlinarith [sq_nonneg (k - 5 / 7)]

lemma R_gww_mono {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) : R_gww a ≤ R_gww b := by
  have hb : 0 ≤ b := le_trans ha hab
  unfold R_gww
  rw [div_le_div_iff₀ (R_gww_den_pos ha) (R_gww_den_pos hb)]
  have hid :
      (10 * b + 17 * b ^ 3) * (20 + 7 * a ^ 2 + 17 * a ^ 3) -
        (10 * a + 17 * a ^ 3) * (20 + 7 * b ^ 2 + 17 * b ^ 3) =
      (b - a) * (200 + 270 * a * b +
        (1 / 2 : ℝ) * a ^ 2 * (119 * (b - 10 / 7) ^ 2 + 3060 / 7) +
        (1 / 2 : ℝ) * b ^ 2 * (119 * (a - 10 / 7) ^ 2 + 3060 / 7)) := by
    ring
  have hba : 0 ≤ b - a := sub_nonneg.mpr hab
  have hfac : 0 ≤ 200 + 270 * a * b +
      (1 / 2 : ℝ) * a ^ 2 * (119 * (b - 10 / 7) ^ 2 + 3060 / 7) +
      (1 / 2 : ℝ) * b ^ 2 * (119 * (a - 10 / 7) ^ 2 + 3060 / 7) := by
    positivity
  have hprod : 0 ≤ (b - a) * (200 + 270 * a * b +
      (1 / 2 : ℝ) * a ^ 2 * (119 * (b - 10 / 7) ^ 2 + 3060 / 7) +
      (1 / 2 : ℝ) * b ^ 2 * (119 * (a - 10 / 7) ^ 2 + 3060 / 7)) :=
    mul_nonneg hba hfac
  rw [← hid] at hprod
  linarith

lemma R_gww_hasDerivAt_zero : HasDerivAt R_gww (1 / 2) 0 := by
  have hnum : HasDerivAt (fun k : ℝ => 10 * k + 17 * k ^ 3) 10 0 := by
    have h1 := ((hasDerivAt_id' (0 : ℝ)).const_mul 10).add
      ((hasDerivAt_pow 3 (0 : ℝ)).const_mul 17)
    convert h1 using 1
    norm_num
  have hden : HasDerivAt (fun k : ℝ => 20 + 7 * k ^ 2 + 17 * k ^ 3) 0 0 := by
    have h1 := ((hasDerivAt_const (0 : ℝ) (20 : ℝ)).add
      ((hasDerivAt_pow 2 (0 : ℝ)).const_mul 7)).add
      ((hasDerivAt_pow 3 (0 : ℝ)).const_mul 17)
    convert h1 using 1
    norm_num
  have hdiv := hnum.div hden (by norm_num : (20 : ℝ) + 7 * 0 ^ 2 + 17 * 0 ^ 3 ≠ 0)
  unfold R_gww
  convert hdiv using 1
  norm_num

lemma clrRateGww_hasDerivAt_zero {r c : ℝ} (hr : r ≠ 0) :
    HasDerivAt (fun k : ℝ => c * R_gww k - 2 * k / r) ((c * r - 4) / (2 * r)) 0 := by
  have h1 : HasDerivAt (fun k : ℝ => c * R_gww k) (c * (1 / 2)) 0 :=
    R_gww_hasDerivAt_zero.const_mul c
  have h2 : HasDerivAt (fun k : ℝ => 2 * k / r) (2 / r) 0 := by
    have h := ((hasDerivAt_id' (0 : ℝ)).const_mul 2).div_const r
    convert h using 1
    ring
  have hsub := h1.sub h2
  convert hsub using 1
  field_simp [hr]
  ring

lemma R_gww_continuousOn : ContinuousOn R_gww (Set.Ici (0 : ℝ)) := by
  unfold R_gww
  refine ContinuousOn.div (by fun_prop) (by fun_prop) ?_
  intro k hk
  exact (R_gww_den_pos hk).ne'

lemma R_gww_turan_overhang :
    R_gww (4 / 5) / (4 / 5) = 1305 / 2074 ∧
    (1 / 2 : ℝ) < 1305 / 2074 ∧
    (4148 / 1305 : ℝ) < 4 := by
  unfold R_gww
  norm_num

/-- Exact global algebraic upper bound `R_gww k ≤ (2 / 3) * k` on `k ≥ 0`, proved via the
strictly positive sum-of-squares decomposition
`34 k^3 - 37 k^2 + 10 = 34 k (k - 1)^2 + 31 (k - 17/31)^2 + 21/31 > 0`. -/
lemma R_gww_le_two_thirds {k : ℝ} (hk : 0 ≤ k) : R_gww k ≤ (2 / 3) * k := by
  unfold R_gww
  have hden : 0 < 20 + 7 * k ^ 2 + 17 * k ^ 3 := R_gww_den_pos hk
  rw [div_le_iff₀ hden]
  have hsos : 0 ≤ 34 * k ^ 3 - 37 * k ^ 2 + 10 := by
    have h1 : 0 ≤ 34 * k * (k - 1) ^ 2 := by positivity
    have h2 : 0 ≤ 31 * (k - 17 / 31) ^ 2 := by positivity
    linarith [h1, h2]
  have hmul : 0 ≤ k * (34 * k ^ 3 - 37 * k ^ 2 + 10) := mul_nonneg hk hsos
  nlinarith

lemma clrStepGww_zero (η r c : ℝ) : clrStepGww η r c 0 = 0 := by
  simp [clrStepGww, R_gww_zero]

lemma clrTrajGww_zero (η r c : ℝ) : ∀ n : ℕ, clrTrajGww η r c 0 n = 0
  | 0 => rfl
  | n + 1 => by simp [clrTrajGww, clrTrajGww_zero η r c n, clrStepGww_zero]

lemma clrStepGww_nonneg_and_mono {η r c : ℝ} (hη : 0 < η) (hr : 0 < r) (hcfl : 2 * η ≤ r)
    (hc : 0 ≤ c) :
    (∀ k : ℝ, 0 ≤ k → 0 ≤ clrStepGww η r c k) ∧
    (∀ k : ℝ, 0 < k → 0 < c → 0 < clrStepGww η r c k) ∧
    (∀ a b : ℝ, 0 ≤ a → a ≤ b → clrStepGww η r c a ≤ clrStepGww η r c b) := by
  have h1m : 0 ≤ 1 - 2 * η / r := by
    rw [sub_nonneg, div_le_one hr]
    exact hcfl
  have hrw : ∀ k : ℝ, clrStepGww η r c k = (1 - 2 * η / r) * k + η * c * R_gww k := by
    intro k; unfold clrStepGww; ring
  refine ⟨fun k hk => ?_, fun k hk hcpos => ?_, fun a b ha hab => ?_⟩
  · rw [hrw]
    have hR := (R_gww_bounds hk).1
    nlinarith [mul_nonneg hη.le hc]
  · rw [hrw]
    have hR := (R_gww_bounds hk.le).2.2 hk
    have hpos : 0 < η * c * R_gww k := mul_pos (mul_pos hη hcpos) hR
    nlinarith
  · rw [hrw, hrw]
    have hRm : R_gww a ≤ R_gww b := R_gww_mono ha hab
    have hlin : (1 - 2 * η / r) * a ≤ (1 - 2 * η / r) * b :=
      mul_le_mul_of_nonneg_left hab h1m
    have hnonlin : η * c * R_gww a ≤ η * c * R_gww b :=
      mul_le_mul_of_nonneg_left hRm (mul_nonneg hη.le hc)
    linarith

/-- Unconditional bounded saturation of living `R_gww` `CliffordCLR`:
every trajectory from `k₀ ≥ 0` remains nonnegative, obeys the explicit ceiling contraction
`k_n ≤ c * r / 2 + (1 - 2 η / r)^n * max 0 (k₀ - c * r / 2)`, and never exceeds
`max k₀ (c * r / 2)` (no linear divergence to `∞`). -/
lemma clrTrajGww_bounded_saturation {η r c k₀ : ℝ} (hη : 0 < η) (hr : 0 < r)
    (hcfl : 2 * η ≤ r) (hc : 0 ≤ c) (hk₀ : 0 ≤ k₀) :
    let q := 1 - 2 * η / r
    (0 ≤ q ∧ q < 1) ∧
    (∀ n : ℕ, 0 ≤ clrTrajGww η r c k₀ n ∧
      clrTrajGww η r c k₀ n ≤ c * r / 2 + q ^ n * max 0 (k₀ - c * r / 2) ∧
      clrTrajGww η r c k₀ n ≤ max k₀ (c * r / 2)) := by
  dsimp only
  set q := 1 - 2 * η / r
  have hq0 : 0 ≤ q := by
    simp only [q, sub_nonneg, div_le_one hr]
    exact hcfl
  have hq1 : q < 1 := by
    have hpos : 0 < 2 * η / r := by positivity
    linarith
  have hstep_upper : ∀ k : ℝ, 0 ≤ k →
      clrStepGww η r c k ≤ q * k + (1 - q) * (c * r / 2) := by
    intro k hk
    have hR1 : R_gww k < 1 := (R_gww_bounds hk).2.1
    have h1 : η * c * R_gww k ≤ η * c := by
      have hηc : 0 ≤ η * c := mul_nonneg hη.le hc
      nlinarith
    have hid : q * k + (1 - q) * (c * r / 2) = (1 - 2 * η / r) * k + η * c := by
      simp only [q]
      field_simp [hr.ne']
      ring
    have hrw : clrStepGww η r c k = (1 - 2 * η / r) * k + η * c * R_gww k := by
      unfold clrStepGww; ring
    linarith
  have hmain : ∀ n : ℕ, 0 ≤ clrTrajGww η r c k₀ n ∧
      clrTrajGww η r c k₀ n ≤ c * r / 2 + q ^ n * max 0 (k₀ - c * r / 2) := by
    intro n
    induction n with
    | zero =>
      refine ⟨hk₀, ?_⟩
      simp only [clrTrajGww, pow_zero, one_mul]
      linarith [le_max_right (0 : ℝ) (k₀ - c * r / 2)]
    | succ n ih =>
      have hnn := (clrStepGww_nonneg_and_mono hη hr hcfl hc).1 _ ih.1
      refine ⟨hnn, ?_⟩
      change clrStepGww η r c (clrTrajGww η r c k₀ n) ≤ _
      calc
        clrStepGww η r c (clrTrajGww η r c k₀ n)
            ≤ q * clrTrajGww η r c k₀ n + (1 - q) * (c * r / 2) := hstep_upper _ ih.1
        _ ≤ q * (c * r / 2 + q ^ n * max 0 (k₀ - c * r / 2)) + (1 - q) * (c * r / 2) := by
              nlinarith [ih.2]
        _ = c * r / 2 + q ^ (n + 1) * max 0 (k₀ - c * r / 2) := by rw [pow_succ']; ring
  refine ⟨⟨hq0, hq1⟩, fun n => ?_⟩
  refine ⟨(hmain n).1, (hmain n).2, ?_⟩
  have hqn : q ^ n ≤ 1 := pow_le_one₀ hq0 hq1.le
  have hm0 : 0 ≤ max 0 (k₀ - c * r / 2) := le_max_left _ _
  have hmul : q ^ n * max 0 (k₀ - c * r / 2) ≤ max 0 (k₀ - c * r / 2) := by nlinarith
  have hmax : c * r / 2 + max 0 (k₀ - c * r / 2) = max k₀ (c * r / 2) := by
    rcases le_total k₀ (c * r / 2) with h | h
    · rw [max_eq_left (by linarith), max_eq_right h]; ring
    · rw [max_eq_right (by linarith), max_eq_left h]; ring
  linarith [(hmain n).2]

/-- Persistent latching invariance above `4 / 5` across BOTH Regime B (`4148/1305 < c * r < 4`)
and Regime A (`c * r > 4`). -/
lemma clrStepGww_latch_ge_four_fifths {η r c : ℝ} (hη : 0 < η) (hr : 0 < r)
    (hcfl : 2 * η ≤ r) (hcr : 4148 / 1305 < c * r) :
    (0 < c * R_gww (4 / 5) - 2 * (4 / 5) / r) ∧
    (∀ k : ℝ, 4 / 5 ≤ k → 4 / 5 < clrStepGww η r c k) ∧
    (∀ k₀ : ℝ, 4 / 5 ≤ k₀ → ∀ n : ℕ, 4 / 5 ≤ clrTrajGww η r c k₀ n) := by
  have hc_pos : 0 < c := by nlinarith
  have hR45 : R_gww (4 / 5) = 522 / 1037 := by unfold R_gww; norm_num
  have hdrift45 : 0 < c * R_gww (4 / 5) - 2 * (4 / 5) / r := by
    rw [hR45]
    have hdiv : 2 * (4 / 5 : ℝ) / r < c * (522 / 1037) := by
      rw [div_lt_iff₀ hr]
      linarith
    linarith
  have hstep : ∀ k : ℝ, 4 / 5 ≤ k → 4 / 5 < clrStepGww η r c k := by
    intro k hk
    have hmono := (clrStepGww_nonneg_and_mono hη hr hcfl hc_pos.le).2.2 (4 / 5) k (by norm_num) hk
    have hgt : 4 / 5 < clrStepGww η r c (4 / 5) := by
      unfold clrStepGww
      nlinarith
    linarith
  refine ⟨hdrift45, hstep, fun k₀ hk₀ n => ?_⟩
  induction n with
  | zero => exact hk₀
  | succ n ih => exact (hstep _ ih).le

/-- **Regime A (Supercritical Cold-Start Ignition, `c * r > 4`)**:
For every `0 < k ≤ 4 / 5`, `R_gww k ≥ k / 2` so `c * R_gww k - 2 * k / r ≥ k * (c * r - 4) / (2 * r) > 0`;
consequently ANY cold-start impulse `k₀ > 0` amplifies in finite steps strictly above `4 / 5` and
remains permanently latched `> 4 / 5`. -/
lemma clrTrajGww_regimeA_ignites {η r c : ℝ} (hη : 0 < η) (hr : 0 < r)
    (hcfl : 2 * η ≤ r) (hcr : 4 < c * r) :
    (∀ k : ℝ, 0 < k → k ≤ 4 / 5 →
      k * (c * r - 4) / (2 * r) ≤ c * R_gww k - 2 * k / r ∧ 0 < c * R_gww k - 2 * k / r) ∧
    (∀ k₀ : ℝ, 0 < k₀ →
      (∀ n : ℕ, 0 < clrTrajGww η r c k₀ n) ∧
      ∃ N : ℕ, ∀ n : ℕ, N ≤ n → 4 / 5 < clrTrajGww η r c k₀ n) := by
  have hc_pos : 0 < c := by nlinarith
  have hdrift : ∀ k : ℝ, 0 < k → k ≤ 4 / 5 →
      k * (c * r - 4) / (2 * r) ≤ c * R_gww k - 2 * k / r ∧ 0 < c * R_gww k - 2 * k / r := by
    intro k hk0 hk1
    have hden : 0 < 20 + 7 * k ^ 2 + 17 * k ^ 3 := R_gww_den_pos hk0.le
    have hRge : k / 2 ≤ R_gww k := by
      unfold R_gww
      rw [div_le_div_iff₀ (by norm_num : (0 : ℝ) < 2) hden]
      have hpos : 0 ≤ k ^ 3 * (27 - 17 * k) := mul_nonneg (pow_nonneg hk0.le 3) (by linarith)
      linarith
    have h1 : c * (k / 2) - 2 * k / r ≤ c * R_gww k - 2 * k / r := by nlinarith
    have halg : c * (k / 2) - 2 * k / r = k * (c * r - 4) / (2 * r) := by
      field_simp [hr.ne']
      ring
    have hpos : 0 < k * (c * r - 4) / (2 * r) := by positivity
    exact ⟨by linarith, by linarith⟩
  have hlatch := clrStepGww_latch_ge_four_fifths (c := c) hη hr hcfl (by linarith)
  refine ⟨hdrift, fun k₀ hk₀ => ?_⟩
  have hpos_all : ∀ n : ℕ, 0 < clrTrajGww η r c k₀ n := by
    intro n
    induction n with
    | zero => exact hk₀
    | succ n ih => exact (clrStepGww_nonneg_and_mono hη hr hcfl hc_pos.le).2.1 _ ih hc_pos
  refine ⟨hpos_all, ?_⟩
  have hcross : ∃ N : ℕ, 4 / 5 < clrTrajGww η r c k₀ N := by
    by_contra hnone
    push Not at hnone
    set δ := η * (c * r - 4) / (2 * r)
    have hδ_pos : 0 < δ := by positivity
    have hgrow : ∀ n : ℕ, (1 + δ) ^ n * k₀ ≤ clrTrajGww η r c k₀ n := by
      intro n
      induction n with
      | zero => simp [clrTrajGww]
      | succ n ih =>
        have hkn_pos := hpos_all n
        have hkn_le := hnone n
        have hstep_ge : (1 + δ) * clrTrajGww η r c k₀ n ≤ clrTrajGww η r c k₀ (n + 1) := by
          change (1 + δ) * clrTrajGww η r c k₀ n ≤ clrStepGww η r c (clrTrajGww η r c k₀ n)
          unfold clrStepGww
          have hd := (hdrift _ hkn_pos hkn_le).1
          have hmul : η * (clrTrajGww η r c k₀ n * (c * r - 4) / (2 * r)) =
              δ * clrTrajGww η r c k₀ n := by
            simp only [δ]; ring
          nlinarith
        calc
          (1 + δ) ^ (n + 1) * k₀ = (1 + δ) * ((1 + δ) ^ n * k₀) := by rw [pow_succ']; ring
          _ ≤ (1 + δ) * clrTrajGww η r c k₀ n := mul_le_mul_of_nonneg_left ih (by linarith)
          _ ≤ clrTrajGww η r c k₀ (n + 1) := hstep_ge
    obtain ⟨N, hN⟩ := exists_nat_gt ((4 / 5) / (δ * k₀))
    have hbern : 1 + (N : ℝ) * δ ≤ (1 + δ) ^ N := one_add_mul_le_pow (by linarith) N
    have h1 : (4 / 5 : ℝ) < (N : ℝ) * (δ * k₀) := by
      have h := (div_lt_iff₀ (mul_pos hδ_pos hk₀)).mp hN
      linarith
    have h2 : (4 / 5 : ℝ) < (1 + δ) ^ N * k₀ := by nlinarith
    linarith [hgrow N, hnone N]
  obtain ⟨N, hN⟩ := hcross
  refine ⟨N, fun n hn => ?_⟩
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
  clear hn
  induction m with
  | zero => simpa using hN
  | succ m ihm =>
    rw [← Nat.add_assoc]
    exact hlatch.2.1 _ ihm.le

/-- Exact runtime supercritical ignition (`c = 1, r = 26 / 5`): from any cold-start impulse
`k₀ > 0`, `clrTrajGww η (26 / 5) 1 k₀` crosses strictly above `2` in finite steps and remains
strictly `> 2`, while its upper fixed point lies strictly in `(2, 13 / 5)`. -/
lemma clrTrajGww_runtime_ext_exceeds_two {η : ℝ} (hη : 0 < η) (hcfl : 2 * η ≤ 26 / 5) :
    (∃ k_hi ∈ Set.Ioo (2 : ℝ) (13 / 5), 1 * R_gww k_hi - 2 * k_hi / (26 / 5) = 0) ∧
    (∀ k₀ : ℝ, 0 < k₀ → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → 2 < clrTrajGww η (26 / 5) 1 k₀ n) := by
  have hAt2 : 0 < (1 : ℝ) * R_gww 2 - 2 * 2 / (26 / 5) := by unfold R_gww; norm_num
  have hAt135 : (1 : ℝ) * R_gww (13 / 5) - 2 * (13 / 5) / (26 / 5) < 0 := by unfold R_gww; norm_num
  have hroot : ∃ k_hi ∈ Set.Ioo (2 : ℝ) (13 / 5), 1 * R_gww k_hi - 2 * k_hi / (26 / 5) = 0 := by
    have hcont : ContinuousOn (fun k : ℝ => 1 * R_gww k - 2 * k / (26 / 5)) (Set.Icc 2 (13 / 5)) := by
      refine ContinuousOn.sub ?_ (by fun_prop)
      exact continuousOn_const.mul (R_gww_continuousOn.mono fun k hk => by
        show (0 : ℝ) ≤ k; linarith [hk.1])
    have hmem : (0 : ℝ) ∈ Set.Icc ((1 : ℝ) * R_gww (13 / 5) - 2 * (13 / 5) / (26 / 5))
        ((1 : ℝ) * R_gww 2 - 2 * 2 / (26 / 5)) := ⟨hAt135.le, hAt2.le⟩
    obtain ⟨k_hi, hk_mem, hk_eq⟩ := intermediate_value_Icc' (by norm_num : (2 : ℝ) ≤ 13 / 5) hcont hmem
    refine ⟨k_hi, ⟨?_, ?_⟩, hk_eq⟩
    · refine lt_of_le_of_ne hk_mem.1 ?_
      intro h; rw [← h] at hk_eq; linarith
    · refine lt_of_le_of_ne hk_mem.2 ?_
      intro h; rw [h] at hk_eq; linarith
  have hstep2 : ∀ k : ℝ, 2 ≤ k → 2 < clrStepGww η (26 / 5) 1 k := by
    intro k hk
    have hmono := (clrStepGww_nonneg_and_mono hη (by norm_num : (0 : ℝ) < 26 / 5) hcfl
      (by norm_num : (0 : ℝ) ≤ 1)).2.2 2 k (by norm_num) hk
    have hgt : 2 < clrStepGww η (26 / 5) 1 2 := by
      unfold clrStepGww
      nlinarith
    linarith
  have hdrift_le2 : ∀ k : ℝ, 0 < k → k ≤ 2 →
      (15 / 1196 : ℝ) * k ≤ 1 * R_gww k - 2 * k / (26 / 5) := by
    intro k hk0 hk2
    have hden_pos : 0 < 20 + 7 * k ^ 2 + 17 * k ^ 3 := R_gww_den_pos hk0.le
    have hden_le : 20 + 7 * k ^ 2 + 17 * k ^ 3 ≤ 184 := by nlinarith [sq_nonneg k]
    have hnum_ge : 30 ≤ 30 + 186 * k ^ 2 - 85 * k ^ 3 := by
      have h1 : 0 ≤ k ^ 2 * (186 - 85 * k) := mul_nonneg (sq_nonneg k) (by linarith)
      linarith
    have hid : (1 : ℝ) * R_gww k - 2 * k / (26 / 5) =
        k * (30 + 186 * k ^ 2 - 85 * k ^ 3) / (13 * (20 + 7 * k ^ 2 + 17 * k ^ 3)) := by
      unfold R_gww
      field_simp [hden_pos.ne']
      ring
    rw [hid, le_div_iff₀ (by positivity)]
    have h1 : (15 / 1196 : ℝ) * k * (13 * (20 + 7 * k ^ 2 + 17 * k ^ 3)) ≤
        (15 / 1196 : ℝ) * k * (13 * 184) := by nlinarith
    nlinarith
  refine ⟨hroot, fun k₀ hk₀ => ?_⟩
  have hpos_all : ∀ n : ℕ, 0 < clrTrajGww η (26 / 5) 1 k₀ n := by
    intro n
    induction n with
    | zero => exact hk₀
    | succ n ih =>
      exact (clrStepGww_nonneg_and_mono hη (by norm_num : (0 : ℝ) < 26 / 5) hcfl
        (by norm_num : (0 : ℝ) ≤ 1)).2.1 _ ih (by norm_num)
  have hcross : ∃ N : ℕ, 2 < clrTrajGww η (26 / 5) 1 k₀ N := by
    by_contra hnone
    push Not at hnone
    set δ := η * (15 / 1196 : ℝ)
    have hδ_pos : 0 < δ := by positivity
    have hgrow : ∀ n : ℕ, (1 + δ) ^ n * k₀ ≤ clrTrajGww η (26 / 5) 1 k₀ n := by
      intro n
      induction n with
      | zero => simp [clrTrajGww]
      | succ n ih =>
        have hstep_ge : (1 + δ) * clrTrajGww η (26 / 5) 1 k₀ n ≤
            clrTrajGww η (26 / 5) 1 k₀ (n + 1) := by
          change (1 + δ) * clrTrajGww η (26 / 5) 1 k₀ n ≤
            clrStepGww η (26 / 5) 1 (clrTrajGww η (26 / 5) 1 k₀ n)
          unfold clrStepGww
          have hd := hdrift_le2 _ (hpos_all n) (hnone n)
          have hmul : η * ((15 / 1196 : ℝ) * clrTrajGww η (26 / 5) 1 k₀ n) =
              δ * clrTrajGww η (26 / 5) 1 k₀ n := by
            simp only [δ]; ring
          nlinarith
        calc
          (1 + δ) ^ (n + 1) * k₀ = (1 + δ) * ((1 + δ) ^ n * k₀) := by rw [pow_succ']; ring
          _ ≤ (1 + δ) * clrTrajGww η (26 / 5) 1 k₀ n := mul_le_mul_of_nonneg_left ih (by linarith)
          _ ≤ clrTrajGww η (26 / 5) 1 k₀ (n + 1) := hstep_ge
    obtain ⟨N, hN⟩ := exists_nat_gt (2 / (δ * k₀))
    have hbern : 1 + (N : ℝ) * δ ≤ (1 + δ) ^ N := one_add_mul_le_pow (by linarith) N
    have h1 : (2 : ℝ) < (N : ℝ) * (δ * k₀) := by
      have h := (div_lt_iff₀ (mul_pos hδ_pos hk₀)).mp hN
      linarith
    have h2 : (2 : ℝ) < (1 + δ) ^ N * k₀ := by nlinarith
    linarith [hgrow N, hnone N]
  obtain ⟨N, hN⟩ := hcross
  refine ⟨N, fun n hn => ?_⟩
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
  clear hn
  induction m with
  | zero => simpa using hN
  | succ m ihm =>
    rw [← Nat.add_assoc]
    exact hstep2 _ ihm.le

/-- Exact polynomial factorization of the `R_gww` drift rate `c * R_gww k - 2 * k / r`. -/
lemma clrRateGww_poly_eq {r c k : ℝ} (hr : r ≠ 0) (hk : 0 ≤ k) :
    c * R_gww k - 2 * k / r =
      k * (10 * (c * r - 4) + (17 * c * r - 14) * k ^ 2 - 34 * k ^ 3) /
        (r * (20 + 7 * k ^ 2 + 17 * k ^ 3)) := by
  unfold R_gww
  have hden : 20 + 7 * k ^ 2 + 17 * k ^ 3 ≠ 0 := (R_gww_den_pos hk).ne'
  field_simp [hr, hden]
  ring

/-- **Regime B Sub-Threshold Noise Peeling (`4148 / 1305 < c * r < 4`)**:
For every initial amplitude `0 ≤ k₀` inside the origin attraction neighborhood
`(17 * c * r - 14) * k₀ ^ 2 < 10 * (4 - c * r)` (which explicitly covers `[0, 1 / 5]` at exact
runtime `c = 18 / 25, r = 26 / 5`), `clrTrajGww η r c k₀` contracts geometrically to `0`
(strictly decreasing at every step when `k₀ > 0`). -/
lemma clrTrajGww_regimeB_subthreshold_peeling {η r c k₀ : ℝ} (hη : 0 < η) (hr : 0 < r)
    (hcfl : 2 * η ≤ r) (hcr_lo : 4148 / 1305 < c * r) (hcr_hi : c * r < 4)
    (hk₀ : 0 ≤ k₀) (hsmall : (17 * c * r - 14) * k₀ ^ 2 < 10 * (4 - c * r)) :
    let M := 10 * (4 - c * r) - (17 * c * r - 14) * k₀ ^ 2
    let q := 1 - η * M / (r * (20 + 7 * k₀ ^ 2 + 17 * k₀ ^ 3))
    (0 ≤ q ∧ q < 1) ∧
    (∀ n : ℕ, 0 ≤ clrTrajGww η r c k₀ n ∧ clrTrajGww η r c k₀ n ≤ q ^ n * k₀) ∧
    (0 < k₀ → ∀ n : ℕ, clrTrajGww η r c k₀ (n + 1) < clrTrajGww η r c k₀ n) ∧
    Tendsto (clrTrajGww η r c k₀) atTop (𝓝 0) := by
  dsimp only
  have hc_pos : 0 < c := by nlinarith
  have hcoeff_pos : 0 < 17 * c * r - 14 := by linarith
  set M := 10 * (4 - c * r) - (17 * c * r - 14) * k₀ ^ 2
  set D₀ := 20 + 7 * k₀ ^ 2 + 17 * k₀ ^ 3
  have hM_pos : 0 < M := by simp only [M]; linarith
  have hD₀_ge20 : 20 ≤ D₀ := by simp only [D₀]; nlinarith [sq_nonneg k₀, pow_nonneg hk₀ 3]
  have hD₀_pos : 0 < D₀ := by linarith
  set q := 1 - η * M / (r * D₀)
  have hq_lt1 : q < 1 := by
    have hpos : 0 < η * M / (r * D₀) := by positivity
    linarith
  have hq_nonneg : 0 ≤ q := by
    have hM_lt20 : M < 20 := by
      have h1 : 0 ≤ (17 * c * r - 14) * k₀ ^ 2 := mul_nonneg hcoeff_pos.le (sq_nonneg k₀)
      simp only [M]
      linarith
    have hnum : η * M ≤ r * D₀ := by nlinarith
    have hdiv : η * M / (r * D₀) ≤ 1 := (div_le_one (mul_pos hr hD₀_pos)).mpr hnum
    linarith
  have hstep : ∀ k : ℝ, 0 ≤ k → k ≤ k₀ →
      0 ≤ clrStepGww η r c k ∧ clrStepGww η r c k ≤ q * k ∧
      (0 < k → clrStepGww η r c k < k) := by
    intro k hk0 hkle
    have hnn := (clrStepGww_nonneg_and_mono hη hr hcfl hc_pos.le).1 k hk0
    have hDk_pos : 0 < 20 + 7 * k ^ 2 + 17 * k ^ 3 := R_gww_den_pos hk0
    have hDk_le : 20 + 7 * k ^ 2 + 17 * k ^ 3 ≤ D₀ := by
      simp only [D₀]
      have hsq : k ^ 2 ≤ k₀ ^ 2 := by nlinarith
      have hcu : k ^ 3 ≤ k₀ ^ 3 := by nlinarith
      linarith
    have hpoly_le : 10 * (c * r - 4) + (17 * c * r - 14) * k ^ 2 - 34 * k ^ 3 ≤ -M := by
      have hsq : k ^ 2 ≤ k₀ ^ 2 := by nlinarith
      have hcu : 0 ≤ 34 * k ^ 3 := by positivity
      have hprod : (17 * c * r - 14) * k ^ 2 ≤ (17 * c * r - 14) * k₀ ^ 2 :=
        mul_le_mul_of_nonneg_left hsq hcoeff_pos.le
      simp only [M]
      linarith
    have hrate_le : c * R_gww k - 2 * k / r ≤ -(M / (r * D₀)) * k := by
      rw [clrRateGww_poly_eq hr.ne' hk0]
      have h1 : k * (10 * (c * r - 4) + (17 * c * r - 14) * k ^ 2 - 34 * k ^ 3) ≤ k * (-M) :=
        mul_le_mul_of_nonneg_left hpoly_le hk0
      have h2 : k * (10 * (c * r - 4) + (17 * c * r - 14) * k ^ 2 - 34 * k ^ 3) /
          (r * (20 + 7 * k ^ 2 + 17 * k ^ 3)) ≤ -(k * M) / (r * (20 + 7 * k ^ 2 + 17 * k ^ 3)) := by
        apply div_le_div_of_nonneg_right _ (mul_pos hr hDk_pos).le
        linarith
      have h3 : (k * M) / (r * D₀) ≤ (k * M) / (r * (20 + 7 * k ^ 2 + 17 * k ^ 3)) := by
        apply div_le_div_of_nonneg_left (mul_nonneg hk0 hM_pos.le) (mul_pos hr hDk_pos)
        exact mul_le_mul_of_nonneg_left hDk_le hr.le
      have h4 : -(k * M) / (r * (20 + 7 * k ^ 2 + 17 * k ^ 3)) ≤ -(k * M) / (r * D₀) := by
        rw [neg_div, neg_div]
        linarith
      have h5 : -(k * M) / (r * D₀) = -(M / (r * D₀)) * k := by ring
      linarith
    have hle : clrStepGww η r c k ≤ q * k := by
      unfold clrStepGww
      have hmul : η * (c * R_gww k - 2 * k / r) ≤ η * (-(M / (r * D₀)) * k) :=
        mul_le_mul_of_nonneg_left hrate_le hη.le
      have halg : k + η * (-(M / (r * D₀)) * k) = q * k := by simp only [q]; ring
      linarith
    refine ⟨hnn, hle, fun hkpos => ?_⟩
    have hlt : q * k < k := by nlinarith
    linarith
  have hbound : ∀ n : ℕ, 0 ≤ clrTrajGww η r c k₀ n ∧ clrTrajGww η r c k₀ n ≤ q ^ n * k₀ ∧
      clrTrajGww η r c k₀ n ≤ k₀ := by
    intro n
    induction n with
    | zero => simp [clrTrajGww, hk₀]
    | succ n ih =>
      obtain ⟨hnn, hle, _⟩ := hstep _ ih.1 ih.2.2
      have hqn : q ^ (n + 1) ≤ 1 := pow_le_one₀ hq_nonneg hq_lt1.le
      have hpow : clrTrajGww η r c k₀ (n + 1) ≤ q ^ (n + 1) * k₀ := by
        change clrStepGww η r c (clrTrajGww η r c k₀ n) ≤ q ^ (n + 1) * k₀
        calc
          clrStepGww η r c (clrTrajGww η r c k₀ n) ≤ q * clrTrajGww η r c k₀ n := hle
          _ ≤ q * (q ^ n * k₀) := mul_le_mul_of_nonneg_left ih.2.1 hq_nonneg
          _ = q ^ (n + 1) * k₀ := by rw [pow_succ']; ring
      refine ⟨hnn, hpow, ?_⟩
      nlinarith
  have hdec : 0 < k₀ → ∀ n : ℕ, clrTrajGww η r c k₀ (n + 1) < clrTrajGww η r c k₀ n := by
    intro hk₀_pos n
    have hpos_n : 0 < clrTrajGww η r c k₀ n := by
      induction n with
      | zero => exact hk₀_pos
      | succ m ihm =>
        exact (clrStepGww_nonneg_and_mono hη hr hcfl hc_pos.le).2.1 _ ihm hc_pos
    exact (hstep _ (hbound n).1 (hbound n).2.2).2.2 hpos_n
  refine ⟨⟨hq_nonneg, hq_lt1⟩, fun n => ⟨(hbound n).1, (hbound n).2.1⟩, hdec, ?_⟩
  have hlim : Tendsto (fun n : ℕ => q ^ n * k₀) atTop (𝓝 (0 * k₀)) :=
    (tendsto_pow_atTop_nhds_zero_of_lt_one hq_nonneg hq_lt1).mul_const k₀
  rw [zero_mul] at hlim
  exact squeeze_zero (fun n => (hbound n).1) (fun n => (hbound n).2.1) hlim

/-- **Regime B Fixed-Point Existence (`4148 / 1305 < c * r < 4`)**:
Via IVT on `k ↦ c * R_gww k - 2 * k / r`, proves existence of BOTH a positive saddle threshold
`k_saddle ∈ (0, 4 / 5)` AND a positive latched upper fixed point `k_hi ∈ (4 / 5, 2)`. -/
lemma clrRateGww_regimeB_roots {r c : ℝ} (hr : 0 < r)
    (hcr_lo : 4148 / 1305 < c * r) (hcr_hi : c * r < 4) :
    (∃ k_saddle ∈ Set.Ioo (0 : ℝ) (4 / 5), c * R_gww k_saddle - 2 * k_saddle / r = 0) ∧
    (∃ k_hi ∈ Set.Ioo (4 / 5 : ℝ) 2, c * R_gww k_hi - 2 * k_hi / r = 0) := by
  have hc_pos : 0 < c := by nlinarith
  have hcont_all : ContinuousOn (fun k : ℝ => c * R_gww k - 2 * k / r) (Set.Ici 0) :=
    (continuousOn_const.mul R_gww_continuousOn).sub (by fun_prop)
  have hR45 : R_gww (4 / 5) = 522 / 1037 := by unfold R_gww; norm_num
  have hAt45 : 0 < c * R_gww (4 / 5) - 2 * (4 / 5) / r := by
    rw [hR45]
    have hdiv : 2 * (4 / 5 : ℝ) / r < c * (522 / 1037) := (div_lt_iff₀ hr).mpr (by linarith)
    linarith
  have hAt2 : c * R_gww 2 - 2 * 2 / r < 0 := by
    have hR2 : R_gww 2 < 1 := (R_gww_bounds (by norm_num : (0 : ℝ) ≤ 2)).2.1
    have h1 : c * R_gww 2 < c := by nlinarith [hc_pos]
    have h2 : c < 4 / r := (lt_div_iff₀ hr).mpr hcr_hi
    linarith
  constructor
  · -- Saddle `k_saddle ∈ (0, 4 / 5)`
    have hcoeff_pos : 0 < 17 * c * r - 14 := by linarith
    set kε := Real.sqrt (5 * (4 - c * r) / (17 * c * r - 14))
    have harg_pos : 0 < 5 * (4 - c * r) / (17 * c * r - 14) := by
      exact div_pos (by linarith) hcoeff_pos
    have hkε_pos : 0 < kε := Real.sqrt_pos.mpr harg_pos
    have hkε_sq : kε ^ 2 = 5 * (4 - c * r) / (17 * c * r - 14) := Real.sq_sqrt harg_pos.le
    have hkε_lt45 : kε < 4 / 5 := by
      have harg_lt : 5 * (4 - c * r) / (17 * c * r - 14) < (4 / 5 : ℝ) ^ 2 := by
        rw [div_lt_iff₀ hcoeff_pos]
        linarith
      have h1 : Real.sqrt (5 * (4 - c * r) / (17 * c * r - 14)) < Real.sqrt ((4 / 5 : ℝ) ^ 2) :=
        Real.sqrt_lt_sqrt harg_pos.le harg_lt
      rwa [Real.sqrt_sq (by norm_num : (0 : ℝ) ≤ 4 / 5)] at h1
    have hAtkε : c * R_gww kε - 2 * kε / r < 0 := by
      rw [clrRateGww_poly_eq hr.ne' hkε_pos.le]
      have hden_pos : 0 < r * (20 + 7 * kε ^ 2 + 17 * kε ^ 3) :=
        mul_pos hr (R_gww_den_pos hkε_pos.le)
      refine div_neg_of_neg_of_pos ?_ hden_pos
      have hterm : (17 * c * r - 14) * kε ^ 2 = 5 * (4 - c * r) := by
        rw [hkε_sq]; field_simp [hcoeff_pos.ne']
      have hpoly_neg : 10 * (c * r - 4) + (17 * c * r - 14) * kε ^ 2 - 34 * kε ^ 3 < 0 := by
        have hcu : 0 < 34 * kε ^ 3 := by positivity
        linarith
      exact mul_neg_of_pos_of_neg hkε_pos hpoly_neg
    have hcont : ContinuousOn (fun k : ℝ => c * R_gww k - 2 * k / r) (Set.Icc kε (4 / 5)) :=
      hcont_all.mono fun k hk => le_trans hkε_pos.le hk.1
    have hmem : (0 : ℝ) ∈ Set.Icc (c * R_gww kε - 2 * kε / r) (c * R_gww (4 / 5) - 2 * (4 / 5) / r) :=
      ⟨hAtkε.le, hAt45.le⟩
    obtain ⟨ks, hks_mem, hks_eq⟩ := intermediate_value_Icc hkε_lt45.le hcont hmem
    refine ⟨ks, ⟨lt_of_lt_of_le hkε_pos hks_mem.1, ?_⟩, hks_eq⟩
    refine lt_of_le_of_ne hks_mem.2 ?_
    intro h; rw [h] at hks_eq; linarith
  · -- Latched upper fixed point `k_hi ∈ (4 / 5, 2)`
    have hcont : ContinuousOn (fun k : ℝ => c * R_gww k - 2 * k / r) (Set.Icc (4 / 5) 2) :=
      hcont_all.mono fun k hk => by show (0 : ℝ) ≤ k; linarith [hk.1]
    have hmem : (0 : ℝ) ∈ Set.Icc (c * R_gww 2 - 2 * 2 / r) (c * R_gww (4 / 5) - 2 * (4 / 5) / r) :=
      ⟨hAt2.le, hAt45.le⟩
    obtain ⟨kh, hkh_mem, hkh_eq⟩ := intermediate_value_Icc' (by norm_num : (4 / 5 : ℝ) ≤ 2) hcont hmem
    refine ⟨kh, ⟨?_, ?_⟩, hkh_eq⟩
    · refine lt_of_le_of_ne hkh_mem.1 ?_
      intro h; rw [← h] at hkh_eq; linarith
    · refine lt_of_le_of_ne hkh_mem.2 ?_
      intro h; rw [h] at hkh_eq; linarith

/-- **Regime C (Subcritical Extinction / Refutation, `0 ≤ c * r < 3`)**:
From `R_gww k ≤ (2 / 3) * k`, every trajectory contracts geometrically to `0` at rate
`q = 1 - η * (2 / r - 2 * c / 3) ∈ [0, 1)`. -/
lemma clrTrajGww_regimeC_extinction {η r c k₀ : ℝ} (hη : 0 < η) (hr : 0 < r)
    (hcfl : 2 * η ≤ r) (hc : 0 ≤ c) (hcr : c * r < 3) (hk₀ : 0 ≤ k₀) :
    let q := 1 - η * (2 / r - 2 * c / 3)
    (0 ≤ q ∧ q < 1) ∧
    (∀ n : ℕ, 0 ≤ clrTrajGww η r c k₀ n ∧ clrTrajGww η r c k₀ n ≤ q ^ n * k₀) ∧
    Tendsto (clrTrajGww η r c k₀) atTop (𝓝 0) := by
  dsimp only
  set q := 1 - η * (2 / r - 2 * c / 3)
  have hrate_eq : η * (2 / r - 2 * c / 3) = 2 * η * (3 - c * r) / (3 * r) := by
    field_simp [hr.ne']
  have hq_lt1 : q < 1 := by
    have hpos : 0 < 2 * η * (3 - c * r) / (3 * r) := by
      exact div_pos (mul_pos (by linarith) (by linarith)) (by linarith)
    simp only [q]; linarith
  have hq_nonneg : 0 ≤ q := by
    have hcr_nn : 0 ≤ c * r := mul_nonneg hc hr.le
    have h1 : 2 * η * (3 - c * r) ≤ 3 * r := by nlinarith
    have hdiv : 2 * η * (3 - c * r) / (3 * r) ≤ 1 := (div_le_one (by linarith)).mpr h1
    simp only [q]; linarith
  have hstep : ∀ k : ℝ, 0 ≤ k → 0 ≤ clrStepGww η r c k ∧ clrStepGww η r c k ≤ q * k := by
    intro k hk
    refine ⟨(clrStepGww_nonneg_and_mono hη hr hcfl hc).1 k hk, ?_⟩
    have hRle : R_gww k ≤ (2 / 3) * k := R_gww_le_two_thirds hk
    have h1 : c * R_gww k ≤ c * ((2 / 3) * k) := mul_le_mul_of_nonneg_left hRle hc
    unfold clrStepGww
    have h2 : η * (c * R_gww k - 2 * k / r) ≤ η * (c * ((2 / 3) * k) - 2 * k / r) := by nlinarith
    have halg : k + η * (c * ((2 / 3) * k) - 2 * k / r) = q * k := by
      simp only [q]; ring
    linarith
  have hbound : ∀ n : ℕ, 0 ≤ clrTrajGww η r c k₀ n ∧ clrTrajGww η r c k₀ n ≤ q ^ n * k₀ := by
    intro n
    induction n with
    | zero => simp [clrTrajGww, hk₀]
    | succ n ih =>
      obtain ⟨hnn, hle⟩ := hstep _ ih.1
      refine ⟨hnn, ?_⟩
      change clrStepGww η r c (clrTrajGww η r c k₀ n) ≤ q ^ (n + 1) * k₀
      calc
        clrStepGww η r c (clrTrajGww η r c k₀ n) ≤ q * clrTrajGww η r c k₀ n := hle
        _ ≤ q * (q ^ n * k₀) := mul_le_mul_of_nonneg_left ih.2 hq_nonneg
        _ = q ^ (n + 1) * k₀ := by rw [pow_succ']; ring
  refine ⟨⟨hq_nonneg, hq_lt1⟩, hbound, ?_⟩
  have hlim : Tendsto (fun n : ℕ => q ^ n * k₀) atTop (𝓝 (0 * k₀)) :=
    (tendsto_pow_atTop_nhds_zero_of_lt_one hq_nonneg hq_lt1).mul_const k₀
  rw [zero_mul] at hlim
  exact squeeze_zero (fun n => (hbound n).1) (fun n => (hbound n).2) hlim

/-- **HEADLINE THEOREM 3 — Cold-Start Module-76 `R_gww` (`bistable_n3`) Living `CliffordCLR`
Three-Regime Crystallization, Sleep Peeling & Subcritical Extinction:**
From cold start `M_0 = 0` (zero basin depth), proves ALL three exact regimes of the runtime
`mode="bistable_n3"` response `R_gww k = (10 k + 17 k^3) / (20 + 7 k^2 + 17 k^3)` under
`0 < η ≤ r / 2`:
1. **Slope & Turán overhang + bounded saturation**: `R_gww 0 = 0`, `HasDerivAt R_gww (1/2) 0`,
   `R_gww (4/5) / (4/5) = 1305 / 2074 > 1/2` (`r_act ≤ 4148/1305 < 4`), and unconditional
   saturation `0 ≤ clrTrajGww ≤ max k₀ (c * r / 2)`.
2. **Regime A (Supercritical Cold-Start Ignition, `c * r > 4`, runtime `c = 1, r = 26/5`)**:
   positive origin slope `(c*r - 4)/(2*r) > 0`, strict positive drift on `(0, 4/5]` (explicitly at
   runtime `21/50 = 0.42` and `9/20 = 0.45`), finite-time ignition from any `k₀ > 0` into the
   persistent latched branch `> 4/5`, and runtime upper fixed point `k_hi ∈ (2, 13/5)`.
3. **Regime B (1st-Order GWW Bistable Sleep/Retention Window, `4148/1305 < c * r < 4`, runtime
   `c = 18/25, r = 26/5 ⇒ r_eff = 468/125 = 3.744`)**:
   negative origin slope, geometric sub-threshold noise peeling to `0` (explicitly on `[0, 1/5]` at
   runtime `468/125`), IVT existence of saddle `k_saddle ∈ (0, 4/5)` and latched upper fixed point
   `k_hi ∈ (4/5, 2)`, persistent sleep retention `∀ t, 4/5 ≤ clrTrajGww` from `k₀ ≥ 4/5`, and
   exact runtime positive drift on `[4/5, 1]` with negative drift at `k = 2`.
4. **Regime C (Subcritical Extinction / Refutation, `0 ≤ c * r < 3`)**:
   exact algebraic bound `∀ k ≥ 0, R_gww k ≤ (2/3) * k` and geometric contraction to `0` at rate
   `1 - η * (2/r - 2*c/3)`. -/
theorem l2Witness_coldStart_bistable_crystallization_and_peeling {n : ℕ}
    {η r : ℝ} (hη : 0 < η) (hr : 0 < r) (hcfl : 2 * η ≤ r) :
    (Matrix.trace (0 : Matrix (Fin n) (Fin n) ℝ) = 0 ∧
      frobNormSq (0 : Matrix (Fin n) (Fin n) ℝ) = 0 ∧
      ∀ v : Fin n → ℝ, quadForm (0 : Matrix (Fin n) (Fin n) ℝ) v = 0) ∧
    (R_gww 0 = 0 ∧
      HasDerivAt R_gww (1 / 2) 0 ∧
      R_gww (4 / 5) / (4 / 5) = 1305 / 2074 ∧
      (1 / 2 : ℝ) < 1305 / 2074 ∧
      (4148 / 1305 : ℝ) < 4 ∧
      (∀ k : ℝ, R_gww k = ((1 / 2 : ℝ) * k + (17 / 20 : ℝ) * k ^ 3) /
        (1 + (7 / 20 : ℝ) * k ^ 2 + (17 / 20 : ℝ) * k ^ 3)) ∧
      (∀ c k₀ : ℝ, 0 ≤ c → 0 ≤ k₀ → ∀ t : ℕ,
        0 ≤ clrTrajGww η r c k₀ t ∧ clrTrajGww η r c k₀ t ≤ max k₀ (c * r / 2))) ∧
    (∀ c : ℝ, 4 < c * r →
      (HasDerivAt (fun k : ℝ => c * R_gww k - 2 * k / r) ((c * r - 4) / (2 * r)) 0 ∧
        0 < (c * r - 4) / (2 * r)) ∧
      (∀ k : ℝ, 0 < k → k ≤ 4 / 5 → 0 < c * R_gww k - 2 * k / r) ∧
      (∀ k₀ : ℝ, 0 < k₀ →
        (∀ t : ℕ, 0 < clrTrajGww η r c k₀ t) ∧
        ∃ N : ℕ, ∀ t : ℕ, N ≤ t → 4 / 5 < clrTrajGww η r c k₀ t)) ∧
    (∀ c : ℝ, 4148 / 1305 < c * r → c * r < 4 →
      (HasDerivAt (fun k : ℝ => c * R_gww k - 2 * k / r) ((c * r - 4) / (2 * r)) 0 ∧
        (c * r - 4) / (2 * r) < 0) ∧
      (∀ k₀ : ℝ, 0 ≤ k₀ → (17 * c * r - 14) * k₀ ^ 2 < 10 * (4 - c * r) →
        (0 < k₀ → ∀ t : ℕ, clrTrajGww η r c k₀ (t + 1) < clrTrajGww η r c k₀ t) ∧
        Tendsto (clrTrajGww η r c k₀) atTop (𝓝 0)) ∧
      (∃ k_saddle ∈ Set.Ioo (0 : ℝ) (4 / 5), c * R_gww k_saddle - 2 * k_saddle / r = 0) ∧
      (∃ k_hi ∈ Set.Ioo (4 / 5 : ℝ) 2, c * R_gww k_hi - 2 * k_hi / r = 0) ∧
      (∀ k₀ : ℝ, 4 / 5 ≤ k₀ → ∀ t : ℕ, 4 / 5 ≤ clrTrajGww η r c k₀ t)) ∧
    ((∀ k : ℝ, 0 ≤ k → R_gww k ≤ (2 / 3) * k) ∧
      ∀ c k₀ : ℝ, 0 ≤ c → c * r < 3 → 0 ≤ k₀ →
        (∀ t : ℕ, 0 ≤ clrTrajGww η r c k₀ t ∧
          clrTrajGww η r c k₀ t ≤ (1 - η * (2 / r - 2 * c / 3)) ^ t * k₀) ∧
        Tendsto (clrTrajGww η r c k₀) atTop (𝓝 0)) ∧
    (((1 : ℝ) * (26 / 5) = 26 / 5 ∧ (4 : ℝ) < 26 / 5 ∧
        0 < (1 : ℝ) * R_gww (21 / 50) - 2 * (21 / 50) / (26 / 5) ∧
        0 < (1 : ℝ) * R_gww (9 / 20) - 2 * (9 / 20) / (26 / 5) ∧
        ∃ k_hi ∈ Set.Ioo (2 : ℝ) (13 / 5), 1 * R_gww k_hi - 2 * k_hi / (26 / 5) = 0) ∧
      ((18 / 25 : ℝ) * (26 / 5) = 468 / 125 ∧
        (4148 / 1305 : ℝ) < 468 / 125 ∧ (468 / 125 : ℝ) < 4 ∧
        (∀ k : ℝ, 0 < k → k ≤ 1 / 5 → (18 / 25 : ℝ) * R_gww k - 2 * k / (26 / 5) < 0) ∧
        (∀ k : ℝ, 4 / 5 ≤ k → k ≤ 1 → 0 < (18 / 25 : ℝ) * R_gww k - 2 * k / (26 / 5)) ∧
        (18 / 25 : ℝ) * R_gww 2 - 2 * 2 / (26 / 5) < 0 ∧
        (∀ η_rt k₀ : ℝ, 0 < η_rt → 2 * η_rt ≤ 26 / 5 → 0 ≤ k₀ → k₀ ≤ 1 / 5 →
          Tendsto (clrTrajGww η_rt (26 / 5) (18 / 25) k₀) atTop (𝓝 0)))) := by
  refine ⟨⟨Matrix.trace_zero _ _, by simp [frobNormSq], fun v => by simp [quadForm]⟩,
    ⟨R_gww_zero, R_gww_hasDerivAt_zero, R_gww_turan_overhang.1, R_gww_turan_overhang.2.1,
      R_gww_turan_overhang.2.2, R_gww_eq_runtime_form,
      fun c k₀ hc hk₀ t =>
        ⟨((clrTrajGww_bounded_saturation hη hr hcfl hc hk₀).2 t).1,
          ((clrTrajGww_bounded_saturation hη hr hcfl hc hk₀).2 t).2.2⟩⟩,
    fun c hcr => ?_, fun c hcr_lo hcr_hi => ?_,
    ⟨fun k hk => R_gww_le_two_thirds hk, fun c k₀ hc hcr hk₀ =>
      ⟨(clrTrajGww_regimeC_extinction hη hr hcfl hc hcr hk₀).2.1,
        (clrTrajGww_regimeC_extinction hη hr hcfl hc hcr hk₀).2.2⟩⟩,
    ?_, ?_⟩
  · -- Regime A
    have hA := clrTrajGww_regimeA_ignites hη hr hcfl hcr
    exact ⟨⟨clrRateGww_hasDerivAt_zero hr.ne', div_pos (by linarith) (by linarith)⟩,
      fun k hk0 hk1 => (hA.1 k hk0 hk1).2, hA.2⟩
  · -- Regime B
    have hroots := clrRateGww_regimeB_roots hr hcr_lo hcr_hi
    have hlatch := clrStepGww_latch_ge_four_fifths hη hr hcfl hcr_lo
    refine ⟨⟨clrRateGww_hasDerivAt_zero hr.ne', div_neg_of_neg_of_pos (by linarith) (by linarith)⟩,
      fun k₀ hk₀ hsmall => ?_, hroots.1, hroots.2, hlatch.2.2⟩
    have hpeel := clrTrajGww_regimeB_subthreshold_peeling hη hr hcfl hcr_lo hcr_hi hk₀ hsmall
    exact ⟨hpeel.2.2.1, hpeel.2.2.2⟩
  · -- Exact runtime Regime A witness (`c = 1, r = 26 / 5`)
    refine ⟨by norm_num, by norm_num, by unfold R_gww; norm_num, by unfold R_gww; norm_num, ?_⟩
    exact (clrTrajGww_runtime_ext_exceeds_two (η := 1) (by norm_num) (by norm_num)).1
  · -- Exact runtime Regime B witness (`c = 18 / 25, r = 26 / 5`, `r_eff = 468 / 125`)
    refine ⟨by norm_num, by norm_num, by norm_num, ?_, ?_, by unfold R_gww; norm_num, ?_⟩
    · intro k hk0 hk1
      rw [clrRateGww_poly_eq (by norm_num : (26 / 5 : ℝ) ≠ 0) hk0.le]
      refine div_neg_of_neg_of_pos ?_ (mul_pos (by norm_num) (R_gww_den_pos hk0.le))
      have hsq : k ^ 2 ≤ (1 / 5 : ℝ) ^ 2 := by nlinarith
      have hcu : 0 ≤ 34 * k ^ 3 := by positivity
      have hpoly : 10 * ((18 / 25 : ℝ) * (26 / 5) - 4) +
          (17 * (18 / 25 : ℝ) * (26 / 5) - 14) * k ^ 2 - 34 * k ^ 3 < 0 := by nlinarith
      exact mul_neg_of_pos_of_neg hk0 hpoly
    · intro k hk45 hk1
      rw [clrRateGww_poly_eq (by norm_num : (26 / 5 : ℝ) ≠ 0) (by linarith)]
      refine div_pos ?_ (mul_pos (by norm_num) (R_gww_den_pos (by linarith)))
      have hsq : (16 / 25 : ℝ) ≤ k ^ 2 := by nlinarith
      have hfac : (1956 / 125 : ℝ) ≤ 17 * (18 / 25 : ℝ) * (26 / 5) - 14 - 34 * k := by linarith
      have hprod : (16 / 25 : ℝ) * (1956 / 125) ≤
          k ^ 2 * (17 * (18 / 25 : ℝ) * (26 / 5) - 14 - 34 * k) :=
        mul_le_mul hsq hfac (by norm_num) (sq_nonneg k)
      have hpoly : 0 < 10 * ((18 / 25 : ℝ) * (26 / 5) - 4) +
          (17 * (18 / 25 : ℝ) * (26 / 5) - 14) * k ^ 2 - 34 * k ^ 3 := by nlinarith
      exact mul_pos (by linarith) hpoly
    · intro η_rt k₀ hη_rt hcfl_rt hk₀ hk₀_le
      have hsmall : (17 * (18 / 25 : ℝ) * (26 / 5) - 14) * k₀ ^ 2 <
          10 * (4 - (18 / 25 : ℝ) * (26 / 5)) := by
        have hsq : k₀ ^ 2 ≤ (1 / 5 : ℝ) ^ 2 := by nlinarith
        nlinarith
      exact (clrTrajGww_regimeB_subthreshold_peeling hη_rt (by norm_num : (0 : ℝ) < 26 / 5)
        hcfl_rt (by norm_num) (by norm_num) hk₀ hsmall).2.2.2

end BistableGwwCLR

/-! ============================================================================
    SECTION 3 — ITERATED REAFFERENT-CUT ZERO SELF-ECHO DRIFT VS.
    UNCUT WRITE & BOUNDED NONLINEAR `clrTrajGww` SATURATION
    ============================================================================ -/

section ReafferentCutIterated

/-- Joint state `(M, U)` of the crystallized L2 witness lattice: symmetric meta-coherence tensor
`M` and witness rotor `U`. -/
structure L2WitnessState (n : ℕ) where
  M : Matrix (Fin n) (Fin n) ℝ
  U : Matrix (Fin n) (Fin n) ℝ

/-- Single `ReafferentCut`-gated L2 witness transition step.
When `reafferentCut = true` and `isSelf = true`, both `M` and `U` are strictly untouched
(`0`-drift immunity against self-emitted reflection echoes). Otherwise `M` receives the rank-1
meta-coherence write `metaUpdate M α ξ` and `U` updates via `rotorStep`. -/
def l2WitnessStep {n : ℕ} (reafferentCut : Bool)
    (rotorStep : Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ)
    (st : L2WitnessState n) (α : ℝ) (ξ : Fin n → ℝ) (isSelf : Bool) : L2WitnessState n :=
  if reafferentCut && isSelf then st
  else
    let M' := metaUpdate st.M α ξ
    { M := M', U := rotorStep st.U M' }

/-- `T`-step iterated L2 witness rollout driven by step stream `(α t, ξ t, isSelf t)`. -/
def l2WitnessRollout {n : ℕ} (reafferentCut : Bool)
    (rotorStep : Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ)
    (st0 : L2WitnessState n) (α : ℕ → ℝ) (ξ : ℕ → Fin n → ℝ) (isSelf : ℕ → Bool) :
    ℕ → L2WitnessState n
  | 0 => st0
  | t + 1 => l2WitnessStep reafferentCut rotorStep
      (l2WitnessRollout reafferentCut rotorStep st0 α ξ isSelf t) (α t) (ξ t) (isSelf t)

lemma l2WitnessRollout_reafferent_cut_zero_drift {n : ℕ}
    (rotorStep : Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ)
    (st0 : L2WitnessState n) (α : ℕ → ℝ) (ξ : ℕ → Fin n → ℝ) (isSelf : ℕ → Bool) :
    ∀ T : ℕ, (∀ t < T, isSelf t = true) →
      l2WitnessRollout true rotorStep st0 α ξ isSelf T = st0
  | 0, _ => rfl
  | T + 1, hSelf => by
    have hprev : l2WitnessRollout true rotorStep st0 α ξ isSelf T = st0 :=
      l2WitnessRollout_reafferent_cut_zero_drift rotorStep st0 α ξ isSelf T
        (fun t ht => hSelf t (Nat.lt_succ_of_lt ht))
    have hT : isSelf T = true := hSelf T (Nat.lt_succ_self T)
    simp [l2WitnessRollout, l2WitnessStep, hprev, hT]

lemma l2WitnessRollout_uncut_trace_eq {n : ℕ}
    (rotorStep : Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ)
    (st0 : L2WitnessState n) (α : ℕ → ℝ) (ξ : ℕ → Fin n → ℝ) (isSelf : ℕ → Bool) :
    ∀ T : ℕ,
      Matrix.trace (l2WitnessRollout false rotorStep st0 α ξ isSelf T).M =
        Matrix.trace st0.M + ∑ t ∈ Finset.range T, α t * dotProduct (ξ t) (ξ t)
  | 0 => by simp [l2WitnessRollout]
  | T + 1 => by
    rw [Finset.sum_range_succ, ← add_assoc]
    simp only [l2WitnessRollout, l2WitnessStep, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
    rw [trace_metaUpdate, l2WitnessRollout_uncut_trace_eq rotorStep st0 α ξ isSelf T]

lemma l2WitnessRollout_uncut_quadForm_eq {n : ℕ}
    (rotorStep : Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ)
    (st0 : L2WitnessState n) (α : ℕ → ℝ) (ξ : ℕ → Fin n → ℝ) (isSelf : ℕ → Bool)
    (v : Fin n → ℝ) :
    ∀ T : ℕ,
      quadForm (l2WitnessRollout false rotorStep st0 α ξ isSelf T).M v =
        quadForm st0.M v + ∑ t ∈ Finset.range T, α t * (dotProduct (ξ t) v) ^ 2
  | 0 => by simp [l2WitnessRollout]
  | T + 1 => by
    rw [Finset.sum_range_succ, ← add_assoc]
    simp only [l2WitnessRollout, l2WitnessStep, Bool.false_and, Bool.false_eq_true, ↓reduceIte]
    rw [quadForm_metaUpdate, l2WitnessRollout_uncut_quadForm_eq rotorStep st0 α ξ isSelf v T]

/-- **HEADLINE THEOREM 2 — Iterated `T`-Step `ReafferentCut` Zero Self-Echo Drift vs.
Uncut Write Separation & Bounded Nonlinear `clrTrajGww` Echo Saturation:**
Across any `T` self-emitted reflection steps (`isSelf t = true`):
- with `ReafferentCut` enabled, `M_T = M_0` and `U_T = U_0` identically (exact `0`-drift immunity),
- for the raw pre-CLR rank-1 write with `ReafferentCut` disabled, `trace M_T` and `quadForm M_T v`
  strictly separate from the cut trajectory for `T ≥ 1` and `α₀ > 0`,
- for the living nonlinear `R_gww` `CliffordCLR` trajectory (`0 < η ≤ r / 2`, `4 < c * r`),
  the `ReafferentCut` cold-start eigenmode stays identically `0` (`clrTrajGww η r c 0 t = 0`),
  whereas an uncut self-echo impulse `α_echo > 0` separates strictly from `0`, latches strictly
  above `4 / 5` in finite steps, AND stays bounded by `max α_echo (c * r / 2)` for all `t`
  (bounded nonlinear saturation — never diverging linearly to `∞`). -/
theorem l2Witness_reafferent_cut_iterated_zero_drift {n : ℕ}
    (rotorStep : Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ → Matrix (Fin n) (Fin n) ℝ)
    (st0 : L2WitnessState n) (α : ℕ → ℝ) (ξ : ℕ → Fin n → ℝ) (isSelf : ℕ → Bool)
    (T : ℕ) (hSelf : ∀ t < T, isSelf t = true) :
    ((l2WitnessRollout true rotorStep st0 α ξ isSelf T).M = st0.M ∧
      (l2WitnessRollout true rotorStep st0 α ξ isSelf T).U = st0.U ∧
      Matrix.trace (l2WitnessRollout true rotorStep st0 α ξ isSelf T).M = Matrix.trace st0.M) ∧
    (Matrix.trace (l2WitnessRollout false rotorStep st0 α ξ isSelf T).M =
      Matrix.trace st0.M + ∑ t ∈ Finset.range T, α t * dotProduct (ξ t) (ξ t)) ∧
    (∀ α₀ : ℝ, 0 < α₀ → (∀ t < T, α₀ ≤ α t) → (∀ t < T, 1 ≤ dotProduct (ξ t) (ξ t)) →
      Matrix.trace st0.M + (T : ℝ) * α₀ ≤
        Matrix.trace (l2WitnessRollout false rotorStep st0 α ξ isSelf T).M ∧
      (1 ≤ T →
        Matrix.trace (l2WitnessRollout true rotorStep st0 α ξ isSelf T).M <
          Matrix.trace (l2WitnessRollout false rotorStep st0 α ξ isSelf T).M)) ∧
    (∀ (v : Fin n → ℝ) (α₀ : ℝ), 0 < α₀ → dotProduct v v = 1 →
      (∀ t < T, α₀ ≤ α t) → (∀ t < T, ξ t = v) →
      quadForm st0.M v + (T : ℝ) * α₀ ≤
        quadForm (l2WitnessRollout false rotorStep st0 α ξ isSelf T).M v ∧
      (1 ≤ T →
        quadForm (l2WitnessRollout true rotorStep st0 α ξ isSelf T).M v <
          quadForm (l2WitnessRollout false rotorStep st0 α ξ isSelf T).M v)) ∧
    (∀ (η r c α_echo : ℝ), 0 < η → 0 < r → 2 * η ≤ r → 4 < c * r → 0 < α_echo →
      (∀ t : ℕ,
        clrTrajGww η r c 0 t = 0 ∧
        clrTrajGww η r c 0 t < clrTrajGww η r c α_echo t ∧
        clrTrajGww η r c α_echo t ≤ max α_echo (c * r / 2)) ∧
      ∃ N : ℕ, ∀ t : ℕ, N ≤ t → 4 / 5 < clrTrajGww η r c α_echo t) := by
  have hcut := l2WitnessRollout_reafferent_cut_zero_drift rotorStep st0 α ξ isSelf T hSelf
  have htr := l2WitnessRollout_uncut_trace_eq rotorStep st0 α ξ isSelf T
  refine ⟨⟨by rw [hcut], by rw [hcut], by rw [hcut]⟩, htr, ?_, ?_, ?_⟩
  · intro α₀ hα₀ hα hξ
    have hsum : (T : ℝ) * α₀ ≤ ∑ t ∈ Finset.range T, α t * dotProduct (ξ t) (ξ t) := by
      calc
        (T : ℝ) * α₀ = ∑ _t ∈ Finset.range T, α₀ := by simp [nsmul_eq_mul]
        _ ≤ ∑ t ∈ Finset.range T, α t * dotProduct (ξ t) (ξ t) := by
          refine Finset.sum_le_sum fun t ht => ?_
          have ht' : t < T := Finset.mem_range.mp ht
          have h1 : α₀ ≤ α t := hα t ht'
          have h2 : 1 ≤ dotProduct (ξ t) (ξ t) := hξ t ht'
          nlinarith
    refine ⟨by linarith, fun hT => ?_⟩
    rw [hcut]
    have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast Nat.lt_of_lt_of_le Nat.zero_lt_one hT
    have hprod : 0 < (T : ℝ) * α₀ := mul_pos hTpos hα₀
    linarith
  · intro v α₀ hα₀ hv hα hξv
    have hq := l2WitnessRollout_uncut_quadForm_eq rotorStep st0 α ξ isSelf v T
    have hsum : (T : ℝ) * α₀ ≤ ∑ t ∈ Finset.range T, α t * (dotProduct (ξ t) v) ^ 2 := by
      calc
        (T : ℝ) * α₀ = ∑ _t ∈ Finset.range T, α₀ := by simp [nsmul_eq_mul]
        _ ≤ ∑ t ∈ Finset.range T, α t * (dotProduct (ξ t) v) ^ 2 := by
          refine Finset.sum_le_sum fun t ht => ?_
          have ht' : t < T := Finset.mem_range.mp ht
          rw [hξv t ht', hv]
          linarith [hα t ht']
    refine ⟨by linarith, fun hT => ?_⟩
    rw [hcut]
    have hTpos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast Nat.lt_of_lt_of_le Nat.zero_lt_one hT
    have hprod : 0 < (T : ℝ) * α₀ := mul_pos hTpos hα₀
    linarith
  · intro η r c α_echo hη hr hcfl hcr hα
    have hc_nn : 0 ≤ c := by nlinarith
    have hsat := clrTrajGww_bounded_saturation hη hr hcfl hc_nn hα.le
    have hign := (clrTrajGww_regimeA_ignites hη hr hcfl hcr).2 α_echo hα
    refine ⟨fun t => ?_, hign.2⟩
    have hz := clrTrajGww_zero η r c t
    exact ⟨hz, by rw [hz]; exact hign.1 t, (hsat.2 t).2.2⟩

end ReafferentCutIterated

/-! ============================================================================
    SECTION 4 — NON-RIGIDITY ORTHOGONAL COEXISTENCE, DOMINANCE FLIP &
    ACTIVE REFUTATION EXTINCTION VS. HARDCODED STATIC ANCHOR
    ============================================================================ -/

section NonRigidityThemeShift

/-- Two-mode orthogonal meta-coherence tensor `M(λ₁, λ₂) = λ₁ e₁ e₁ᵀ + λ₂ e₂ e₂ᵀ`. -/
def modalMetaTensor {n : ℕ} (lam₁ lam₂ : ℝ) (e₁ e₂ : Fin n → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  lam₁ • Matrix.vecMulVec e₁ e₁ + lam₂ • Matrix.vecMulVec e₂ e₂

/-- Hardcoded static self-anchor baseline `s_static(t) = s_fixed` (`0` shift for all `t`). -/
def staticAnchorTraj {n : ℕ} (sFixed : Fin n → ℝ) (_t : ℕ) : Fin n → ℝ := sFixed

lemma modalMetaTensor_quadForms {n : ℕ} (lam₁ lam₂ : ℝ) {e₁ e₂ : Fin n → ℝ}
    (he₁ : dotProduct e₁ e₁ = 1) (he₂ : dotProduct e₂ e₂ = 1) (h12 : dotProduct e₁ e₂ = 0) :
    quadForm (modalMetaTensor lam₁ lam₂ e₁ e₂) e₁ = lam₁ ∧
    quadForm (modalMetaTensor lam₁ lam₂ e₁ e₂) e₂ = lam₂ ∧
    Matrix.trace (modalMetaTensor lam₁ lam₂ e₁ e₂) = lam₁ + lam₂ := by
  have h21 : dotProduct e₂ e₁ = 0 := by rw [dotProduct_comm, h12]
  have hq : ∀ v : Fin n → ℝ,
      quadForm (modalMetaTensor lam₁ lam₂ e₁ e₂) v =
        lam₁ * (dotProduct e₁ v) ^ 2 + lam₂ * (dotProduct e₂ v) ^ 2 := by
    intro v
    unfold quadForm modalMetaTensor
    rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.smul_mulVec, dotProduct_add,
      dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
    change lam₁ * quadForm (Matrix.vecMulVec e₁ e₁) v +
      lam₂ * quadForm (Matrix.vecMulVec e₂ e₂) v = _
    rw [quadForm_vecMulVec, quadForm_vecMulVec]
  refine ⟨?_, ?_, ?_⟩
  · rw [hq, he₁, h21]; ring
  · rw [hq, h12, he₂]; ring
  · unfold modalMetaTensor
    rw [Matrix.trace_add, Matrix.trace_smul, Matrix.trace_smul, smul_eq_mul, smul_eq_mul,
      trace_vecMulVec, trace_vecMulVec, he₁, he₂]
    ring

/-- **HEADLINE THEOREM 4 — Non-Rigidity Orthogonal Coexistence, Dominance Flip & Active
Refutation Extinction vs. Hardcoded Static Anchor:**
On orthogonal unit modes `e₁ ⊥ e₂` (`modalMetaTensor λ₁ λ₂ e₁ e₂`), proves BOTH exact runtime
non-rigidity regimes under `R_gww` `CliffordCLR`:
- **(a) Multi-Basin Coexistence & Dominance Flip** at exact runtime `r = 26/5`, self-supported
  `c₁ = 18/25` (`r_eff = 468/125 = 3.744`), externally corroborated `c₂ = 1` (`r_eff = 26/5 = 5.20`):
  fixed-point ordering `4/5 < k_hi₁ < 2 < k_hi₂ < 13/5`, mode `e₁` remains stably latched `≥ 4/5`
  for all `t` (true multi-basin coexistence) while orthogonal `e₂` ignites from any cold-start
  impulse `lam₂₀ > 0` past `2` and surpasses `e₁` (`4/5 ≤ quadForm (M t) e₁ < 2 < quadForm (M t) e₂`
  for all `t ≥ N`), cleanly flipping the dominant eigenmode;
- **(b) Active Refutation / Subcritical Peeling Extinction** when corroboration is withdrawn
  (`0 ≤ c₁ * r < 3`) while orthogonal `e₂` is externally corroborated (`4 < c₂ * r`, `lam₂₀ > 0`):
  `λ₁(t) → 0` geometrically and drops strictly below `4/5` in finite steps while `λ₂(t)` latches
  strictly above `4/5` (`quadForm (M t) e₁ < 4/5 < quadForm (M t) e₂` for all `t ≥ N`);
- **(c) Hardcoded Static Anchor Baseline**: `staticAnchorTraj e₁` stays fixed at `e₁` with
  identically `0` alignment with `e₂` for all `t`. -/
theorem l2Witness_nonrigidity_theme_shift {n : ℕ}
    {e₁ e₂ : Fin n → ℝ}
    (he₁ : dotProduct e₁ e₁ = 1) (he₂ : dotProduct e₂ e₂ = 1) (h12 : dotProduct e₁ e₂ = 0) :
    ((∃ k_hi₁ ∈ Set.Ioo (4 / 5 : ℝ) 2, (18 / 25 : ℝ) * R_gww k_hi₁ - 2 * k_hi₁ / (26 / 5) = 0) ∧
      (∃ k_hi₂ ∈ Set.Ioo (2 : ℝ) (13 / 5), (1 : ℝ) * R_gww k_hi₂ - 2 * k_hi₂ / (26 / 5) = 0) ∧
      ∀ (η lam₁₀ lam₂₀ : ℝ), 0 < η → 2 * η ≤ 26 / 5 → 4 / 5 ≤ lam₁₀ → 0 < lam₂₀ →
        let lam₁ := clrTrajGww η (26 / 5) (18 / 25) lam₁₀
        let lam₂ := clrTrajGww η (26 / 5) 1 lam₂₀
        let M := fun t => modalMetaTensor (lam₁ t) (lam₂ t) e₁ e₂
        (∀ t : ℕ, 4 / 5 ≤ quadForm (M t) e₁) ∧
        ∃ N : ℕ, ∀ t : ℕ, N ≤ t →
          4 / 5 ≤ quadForm (M t) e₁ ∧
          quadForm (M t) e₁ < 2 ∧
          2 < quadForm (M t) e₂ ∧
          quadForm (M t) e₁ < quadForm (M t) e₂) ∧
    (∀ (η r c₁ c₂ lam₁₀ lam₂₀ : ℝ),
      0 < η → 0 < r → 2 * η ≤ r →
      0 ≤ c₁ → c₁ * r < 3 → 0 ≤ lam₁₀ →
      4 < c₂ * r → 0 < lam₂₀ →
      let lam₁ := clrTrajGww η r c₁ lam₁₀
      let lam₂ := clrTrajGww η r c₂ lam₂₀
      let M := fun t => modalMetaTensor (lam₁ t) (lam₂ t) e₁ e₂
      Tendsto lam₁ atTop (𝓝 0) ∧
      ∃ N : ℕ, ∀ t : ℕ, N ≤ t →
        quadForm (M t) e₁ < 4 / 5 ∧
        4 / 5 < quadForm (M t) e₂ ∧
        quadForm (M t) e₁ < quadForm (M t) e₂) ∧
    (∀ t : ℕ,
      staticAnchorTraj e₁ t = e₁ ∧
      dotProduct (staticAnchorTraj e₁ t) e₁ = 1 ∧
      dotProduct (staticAnchorTraj e₁ t) e₂ = 0) := by
  refine ⟨⟨?_, ?_, ?_⟩, ?_, fun t => ⟨rfl, he₁, h12⟩⟩
  · exact (clrRateGww_regimeB_roots (r := 26 / 5) (c := 18 / 25)
      (by norm_num) (by norm_num) (by norm_num)).2
  · exact (clrTrajGww_runtime_ext_exceeds_two (η := 1) (by norm_num) (by norm_num)).1
  · intro η lam₁₀ lam₂₀ hη hcfl hlam₁ hlam₂
    dsimp only
    set lam₁ := clrTrajGww η (26 / 5) (18 / 25) lam₁₀
    set lam₂ := clrTrajGww η (26 / 5) 1 lam₂₀
    have hlatch1 := (clrStepGww_latch_ge_four_fifths hη (by norm_num : (0 : ℝ) < 26 / 5) hcfl
      (by norm_num : (4148 / 1305 : ℝ) < (18 / 25) * (26 / 5))).2.2 lam₁₀ hlam₁
    have hsat1 := clrTrajGww_bounded_saturation (k₀ := lam₁₀) hη (by norm_num : (0 : ℝ) < 26 / 5)
      hcfl (by norm_num : (0 : ℝ) ≤ 18 / 25) (by linarith)
    have hlt2 : ∃ N₁ : ℕ, ∀ t : ℕ, N₁ ≤ t → lam₁ t < 2 := by
      set q := 1 - 2 * η / (26 / 5 : ℝ)
      have hq0 : 0 ≤ q := hsat1.1.1
      have hq1 : q < 1 := hsat1.1.2
      have hlim : Tendsto (fun t : ℕ => q ^ t * max 0 (lam₁₀ - (18 / 25 : ℝ) * (26 / 5) / 2))
          atTop (𝓝 0) := by
        simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one hq0 hq1).mul_const
          (max 0 (lam₁₀ - (18 / 25 : ℝ) * (26 / 5) / 2))
      have hε : (0 : ℝ) < 2 - 234 / 125 := by norm_num
      obtain ⟨N₁, hN₁⟩ := Metric.tendsto_atTop.mp hlim (2 - 234 / 125) hε
      refine ⟨N₁, fun t ht => ?_⟩
      have h1 := hN₁ t ht
      have hnn : 0 ≤ q ^ t * max 0 (lam₁₀ - (18 / 25 : ℝ) * (26 / 5) / 2) :=
        mul_nonneg (pow_nonneg hq0 t) (le_max_left _ _)
      rw [Real.dist_eq, sub_zero, abs_of_nonneg hnn] at h1
      have hbd := (hsat1.2 t).2.1
      linarith
    have hgt2 := (clrTrajGww_runtime_ext_exceeds_two hη hcfl).2 lam₂₀ hlam₂
    refine ⟨fun t => ?_, ?_⟩
    · rw [(modalMetaTensor_quadForms (lam₁ t) (lam₂ t) he₁ he₂ h12).1]
      exact hlatch1 t
    · obtain ⟨N₁, hN₁⟩ := hlt2
      obtain ⟨N₂, hN₂⟩ := hgt2
      refine ⟨max N₁ N₂, fun t ht => ?_⟩
      have hq := modalMetaTensor_quadForms (lam₁ t) (lam₂ t) he₁ he₂ h12
      rw [hq.1, hq.2.1]
      have h1a := hlatch1 t
      have h1b := hN₁ t (le_trans (le_max_left _ _) ht)
      have h2 := hN₂ t (le_trans (le_max_right _ _) ht)
      exact ⟨h1a, h1b, h2, lt_trans h1b h2⟩
  · intro η r c₁ c₂ lam₁₀ lam₂₀ hη hr hcfl hc₁_nn hc₁_sub hlam₁_nn hc₂_sup hlam₂_pos
    dsimp only
    set lam₁ := clrTrajGww η r c₁ lam₁₀
    set lam₂ := clrTrajGww η r c₂ lam₂₀
    have h1 := clrTrajGww_regimeC_extinction hη hr hcfl hc₁_nn hc₁_sub hlam₁_nn
    have h2 := (clrTrajGww_regimeA_ignites hη hr hcfl hc₂_sup).2 lam₂₀ hlam₂_pos
    have hcross : ∃ N₁ : ℕ, ∀ t : ℕ, N₁ ≤ t → lam₁ t < 4 / 5 := by
      obtain ⟨N₁, hN₁⟩ := Metric.tendsto_atTop.mp h1.2.2 (4 / 5) (by norm_num)
      refine ⟨N₁, fun t ht => ?_⟩
      have ht' := hN₁ t ht
      rw [Real.dist_eq, sub_zero, abs_of_nonneg (h1.2.1 t).1] at ht'
      exact ht'
    refine ⟨h1.2.2, ?_⟩
    obtain ⟨N₁, hN₁⟩ := hcross
    obtain ⟨N₂, hN₂⟩ := h2.2
    refine ⟨max N₁ N₂, fun t ht => ?_⟩
    have hq := modalMetaTensor_quadForms (lam₁ t) (lam₂ t) he₁ he₂ h12
    rw [hq.1, hq.2.1]
    have hlt1 := hN₁ t (le_trans (le_max_left _ _) ht)
    have hgt2 := hN₂ t (le_trans (le_max_right _ _) ht)
    exact ⟨hlt1, hgt2, lt_trans hlt1 hgt2⟩

end NonRigidityThemeShift

/-! ============================================================================
    SECTION 5 — `couple_l2_witness_to_s_self` CHORDAL NLERP BLEND:
    O(12) COVARIANCE & REAFFERENT-CUT ZERO DRIFT
    ============================================================================ -/

section ChordalNLERPBlend

/-- Euclidean unit normalization `unitVec v = v / ‖v‖` (returning `v` if `‖v‖ = 0`). -/
noncomputable def unitVec {n : ℕ} (v : Fin n → ℝ) : Fin n → ℝ :=
  let r := Real.sqrt (dotProduct v v)
  if r = 0 then v else (1 / r) • v

/-- Kernel 4 (`couple_l2_witness_to_s_self`): `ReafferentCut`-gated `O(n)`-covariant chordal
NLERP blend of `s_self` toward crystallized `s_emergent` with smooth bounded weight
`α = couplingGain * tanh(basinDepth)` and runtime suppression guard
`(reafferentCut && isSelfEcho) ∨ basinDepth ≤ eps ∨ couplingGain ≤ 0`. -/
noncomputable def coupleL2Witness {n : ℕ}
    (sSelf sEmergent : Fin n → ℝ) (basinDepth couplingGain eps : ℝ)
    (isSelfEcho reafferentCut : Bool) : Fin n → ℝ :=
  if (reafferentCut && isSelfEcho) ∨ basinDepth ≤ eps ∨ couplingGain ≤ 0 then sSelf
  else
    let α := couplingGain * Real.tanh basinDepth
    unitVec ((1 - α) • sSelf + α • sEmergent)

lemma tanh_bounds_of_nonneg {x : ℝ} (hx : 0 ≤ x) :
    0 ≤ Real.tanh x ∧ Real.tanh x < 1 ∧ (0 < x → 0 < Real.tanh x) := by
  rw [Real.tanh_eq_sinh_div_cosh, Real.sinh_eq, Real.cosh_eq]
  have hneg : 0 < Real.exp (-x) := Real.exp_pos (-x)
  have hden : 0 < (Real.exp x + Real.exp (-x)) / 2 := by positivity
  have hle : Real.exp (-x) ≤ Real.exp x := Real.exp_le_exp.mpr (by linarith)
  refine ⟨div_nonneg (by linarith) hden.le, ?_, fun hxpos => ?_⟩
  · rw [div_lt_one hden]
    linarith
  · have hlt : Real.exp (-x) < Real.exp x := Real.exp_lt_exp.mpr (by linarith)
    exact div_pos (by linarith) hden

lemma dotProduct_self_nonneg {n : ℕ} (v : Fin n → ℝ) : 0 ≤ dotProduct v v := by
  unfold dotProduct
  exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)

lemma cauchy_schwarz_unit {n : ℕ} {u v : Fin n → ℝ}
    (hu : dotProduct u u = 1) (hv : dotProduct v v = 1) :
    -1 ≤ dotProduct u v ∧ dotProduct u v ≤ 1 := by
  have hsub : 0 ≤ dotProduct (u - v) (u - v) := dotProduct_self_nonneg (u - v)
  have hadd : 0 ≤ dotProduct (u + v) (u + v) := dotProduct_self_nonneg (u + v)
  have hexp_sub : dotProduct (u - v) (u - v) =
      dotProduct u u - 2 * dotProduct u v + dotProduct v v := by
    rw [sub_dotProduct, dotProduct_sub, dotProduct_sub, dotProduct_comm v u]
    ring
  have hexp_add : dotProduct (u + v) (u + v) =
      dotProduct u u + 2 * dotProduct u v + dotProduct v v := by
    rw [add_dotProduct, dotProduct_add, dotProduct_add, dotProduct_comm v u]
    ring
  rw [hexp_sub, hu, hv] at hsub
  rw [hexp_add, hu, hv] at hadd
  exact ⟨by linarith, by linarith⟩

lemma blend_normSq_pos {n : ℕ} {s e : Fin n → ℝ} {α : ℝ}
    (hs : dotProduct s s = 1) (he : dotProduct e e = 1) (hα0 : 0 ≤ α) (hα_half : α < 1 / 2) :
    0 < dotProduct ((1 - α) • s + α • e) ((1 - α) • s + α • e) := by
  have hcs := (cauchy_schwarz_unit hs he).1
  have hexp : dotProduct ((1 - α) • s + α • e) ((1 - α) • s + α • e) =
      (1 - α) ^ 2 * dotProduct s s + 2 * (1 - α) * α * dotProduct s e +
        α ^ 2 * dotProduct e e := by
    rw [add_dotProduct, dotProduct_add, dotProduct_add,
      smul_dotProduct, smul_dotProduct, smul_dotProduct, smul_dotProduct,
      dotProduct_smul, dotProduct_smul, dotProduct_smul, dotProduct_smul,
      dotProduct_comm e s]
    simp only [smul_eq_mul]
    ring
  rw [hexp, hs, he]
  have hlb : (1 - 2 * α) ^ 2 ≤ (1 - α) ^ 2 * 1 + 2 * (1 - α) * α * dotProduct s e + α ^ 2 * 1 := by
    have hcoeff : 0 ≤ 2 * (1 - α) * α := by nlinarith
    nlinarith
  have hpos : 0 < (1 - 2 * α) ^ 2 := sq_pos_of_pos (by linarith)
  linarith

lemma unitVec_dot_self_eq_one {n : ℕ} {v : Fin n → ℝ} (hv : 0 < dotProduct v v) :
    dotProduct (unitVec v) (unitVec v) = 1 := by
  unfold unitVec
  dsimp only
  have hr : 0 < Real.sqrt (dotProduct v v) := Real.sqrt_pos.mpr hv
  rw [if_neg hr.ne', smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
  have hsq : Real.sqrt (dotProduct v v) ^ 2 = dotProduct v v := Real.sq_sqrt hv.le
  field_simp [hr.ne']
  linarith

lemma unitVec_orth_covariant {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1)
    (v : Fin n → ℝ) :
    unitVec (Q *ᵥ v) = Q *ᵥ unitVec v := by
  unfold unitVec
  dsimp only
  rw [dotProduct_mulVec_orth hQ]
  split_ifs with h
  · rfl
  · rw [Matrix.mulVec_smul]

lemma coupleL2Witness_orth_covariant {n : ℕ} {Q : Matrix (Fin n) (Fin n) ℝ} (hQ : Qᵀ * Q = 1)
    (sSelf sEmergent : Fin n → ℝ) (basinDepth couplingGain eps : ℝ)
    (isSelfEcho reafferentCut : Bool) :
    coupleL2Witness (Q *ᵥ sSelf) (Q *ᵥ sEmergent) basinDepth couplingGain eps
        isSelfEcho reafferentCut =
      Q *ᵥ coupleL2Witness sSelf sEmergent basinDepth couplingGain eps
        isSelfEcho reafferentCut := by
  unfold coupleL2Witness
  split_ifs with h
  · rfl
  · dsimp only
    rw [← Matrix.mulVec_smul, ← Matrix.mulVec_smul, ← Matrix.mulVec_add,
      unitVec_orth_covariant hQ]

lemma unitVec_blend_alignment_strict_increase {n : ℕ} {s e : Fin n → ℝ} {α : ℝ}
    (hs : dotProduct s s = 1) (he : dotProduct e e = 1)
    (hα0 : 0 < α) (hα_half : α < 1 / 2)
    (hlo : -1 < dotProduct s e) (hhi : dotProduct s e < 1) :
    dotProduct s e < dotProduct (unitVec ((1 - α) • s + α • e)) e := by
  set c := dotProduct s e
  set w := (1 - α) • s + α • e
  have hw_pos : 0 < dotProduct w w := blend_normSq_pos hs he hα0.le hα_half
  have hr_pos : 0 < Real.sqrt (dotProduct w w) := Real.sqrt_pos.mpr hw_pos
  have hwe : dotProduct w e = (1 - α) * c + α := by
    simp only [w, c]
    rw [add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul, he]
    ring
  have hww : dotProduct w w = (1 - α) ^ 2 + 2 * (1 - α) * α * c + α ^ 2 := by
    simp only [w, c]
    rw [add_dotProduct, dotProduct_add, dotProduct_add,
      smul_dotProduct, smul_dotProduct, smul_dotProduct, smul_dotProduct,
      dotProduct_smul, dotProduct_smul, dotProduct_smul, dotProduct_smul,
      dotProduct_comm e s, hs, he]
    simp only [smul_eq_mul]
    ring
  have hdot : dotProduct (unitVec w) e = ((1 - α) * c + α) / Real.sqrt (dotProduct w w) := by
    unfold unitVec
    dsimp only
    rw [if_neg hr_pos.ne', smul_dotProduct, smul_eq_mul, hwe]
    ring
  rw [hdot, lt_div_iff₀ hr_pos]
  by_cases hc_nonneg : 0 ≤ c
  · have hrhs_pos : 0 < (1 - α) * c + α := by nlinarith
    have hdiff_sq : ((1 - α) * c + α) ^ 2 - c ^ 2 * dotProduct w w =
        α * (1 - c ^ 2) * (α + 2 * (1 - α) * c) := by
      rw [hww]; ring
    have hfactor1 : 0 < 1 - c ^ 2 := by nlinarith
    have hfactor2 : 0 < α + 2 * (1 - α) * c := by nlinarith
    have hprod_pos : 0 < α * (1 - c ^ 2) * (α + 2 * (1 - α) * c) :=
      mul_pos (mul_pos hα0 hfactor1) hfactor2
    have hsq_lt : (c * Real.sqrt (dotProduct w w)) ^ 2 < ((1 - α) * c + α) ^ 2 := by
      rw [mul_pow, Real.sq_sqrt hw_pos.le]
      linarith
    nlinarith [mul_nonneg hc_nonneg hr_pos.le]
  · push Not at hc_nonneg
    by_cases hrhs : 0 ≤ (1 - α) * c + α
    · have hlhs_neg : c * Real.sqrt (dotProduct w w) < 0 :=
        mul_neg_of_neg_of_pos hc_nonneg hr_pos
      linarith
    · push Not at hrhs
      have hfactor2_pos : 0 < -(α + 2 * (1 - α) * c) := by nlinarith
      have hfactor1 : 0 < 1 - c ^ 2 := by nlinarith
      have hdiff_sq : c ^ 2 * dotProduct w w - ((1 - α) * c + α) ^ 2 =
          α * (1 - c ^ 2) * (-(α + 2 * (1 - α) * c)) := by
        rw [hww]; ring
      have hprod_pos : 0 < α * (1 - c ^ 2) * (-(α + 2 * (1 - α) * c)) :=
        mul_pos (mul_pos hα0 hfactor1) hfactor2_pos
      have hsq_gt : ((1 - α) * c + α) ^ 2 < (c * Real.sqrt (dotProduct w w)) ^ 2 := by
        rw [mul_pow, Real.sq_sqrt hw_pos.le]
        linarith
      have hlhs_neg : c * Real.sqrt (dotProduct w w) < 0 :=
        mul_neg_of_neg_of_pos hc_nonneg hr_pos
      nlinarith

/-- **HEADLINE THEOREM 5 — Exact `O(n)` / `O(12)` Covariance & `ReafferentCut` `0`-Drift of
the `couple_l2_witness_to_s_self` Chordal NLERP Blend on `S^{11}`:**
Proves:
- exact `0`-drift under `ReafferentCut` (`isSelfEcho = true, reafferentCut = true`), at cold
  start (`basinDepth ≤ eps`, including `basinDepth = 0`), and when `couplingGain ≤ 0`,
- smooth gain bounds for `0 ≤ depth` and `0 ≤ gain ≤ 9 / 20` (runtime cap `0.45`):
  `0 ≤ gain * tanh depth ≤ 9 / 20`, antipodal norm margin `1 / 10 ≤ 1 - 2 * (gain * tanh depth)`
  (strictly positive even under float64 saturation `tanh → 1`), strict `gain * tanh depth < gain`
  for `gain > 0`, strict `0 < gain * tanh depth` for `gain > 0, depth > 0`, and unconditional
  unit-sphere preservation `dotProduct s_out s_out = 1`,
- strict alignment increase `sSelf · sEmergent < s_out · sEmergent` whenever active and non-collinear,
- exact `O(n)` covariance for every `Qᵀ * Q = 1` AND concrete `O(12)` improper-reflection
  covariance under `reflect12` (`det = -1`). -/
theorem l2Witness_nlerp_blend_orth_covariant_and_reafferent_zero_drift :
    (∀ {n : ℕ} (sSelf sEmergent : Fin n → ℝ) (depth gain eps : ℝ),
      coupleL2Witness sSelf sEmergent depth gain eps true true = sSelf ∧
      (depth ≤ eps →
        ∀ isSelf cut : Bool, coupleL2Witness sSelf sEmergent depth gain eps isSelf cut = sSelf) ∧
      (gain ≤ 0 →
        ∀ isSelf cut : Bool, coupleL2Witness sSelf sEmergent depth gain eps isSelf cut = sSelf)) ∧
    (∀ {n : ℕ} (sSelf sEmergent : Fin n → ℝ) (depth gain eps : ℝ) (isSelf cut : Bool),
      dotProduct sSelf sSelf = 1 → dotProduct sEmergent sEmergent = 1 →
      0 ≤ depth → 0 ≤ gain → gain ≤ 9 / 20 →
      0 ≤ gain * Real.tanh depth ∧
      gain * Real.tanh depth ≤ 9 / 20 ∧
      1 / 10 ≤ 1 - 2 * (gain * Real.tanh depth) ∧
      (0 < gain → gain * Real.tanh depth < gain) ∧
      (0 < gain → 0 < depth → 0 < gain * Real.tanh depth) ∧
      dotProduct (coupleL2Witness sSelf sEmergent depth gain eps isSelf cut)
        (coupleL2Witness sSelf sEmergent depth gain eps isSelf cut) = 1) ∧
    (∀ {n : ℕ} (sSelf sEmergent : Fin n → ℝ) (depth gain eps : ℝ) (isSelf cut : Bool),
      dotProduct sSelf sSelf = 1 → dotProduct sEmergent sEmergent = 1 →
      0 ≤ eps → eps < depth → 0 < gain → gain ≤ 9 / 20 →
      ¬(cut && isSelf) →
      -1 < dotProduct sSelf sEmergent → dotProduct sSelf sEmergent < 1 →
      dotProduct sSelf sEmergent <
        dotProduct (coupleL2Witness sSelf sEmergent depth gain eps isSelf cut) sEmergent) ∧
    (∀ {n : ℕ} (Q : Matrix (Fin n) (Fin n) ℝ) (sSelf sEmergent : Fin n → ℝ)
      (depth gain eps : ℝ) (isSelf cut : Bool),
      Qᵀ * Q = 1 →
      coupleL2Witness (Q *ᵥ sSelf) (Q *ᵥ sEmergent) depth gain eps isSelf cut =
        Q *ᵥ coupleL2Witness sSelf sEmergent depth gain eps isSelf cut) ∧
    (reflect12ᵀ * reflect12 = 1 ∧ Matrix.det reflect12 = -1 ∧
      ∀ (sSelf sEmergent : Fin 12 → ℝ) (depth gain eps : ℝ) (isSelf cut : Bool),
        coupleL2Witness (reflect12 *ᵥ sSelf) (reflect12 *ᵥ sEmergent) depth gain eps isSelf cut =
          reflect12 *ᵥ coupleL2Witness sSelf sEmergent depth gain eps isSelf cut) := by
  refine ⟨fun sSelf sEmergent depth gain eps => ?_, fun sSelf sEmergent depth gain eps isSelf cut
      hs he hd hg0 hg_cap => ?_, fun sSelf sEmergent depth gain eps isSelf cut
      hs he heps hd hg0 hg_cap hncut hlo hhi => ?_,
    fun Q sSelf sEmergent depth gain eps isSelf cut hQ =>
      coupleL2Witness_orth_covariant hQ sSelf sEmergent depth gain eps isSelf cut,
    ⟨reflect12_orth, reflect12_det, fun sSelf sEmergent depth gain eps isSelf cut =>
      coupleL2Witness_orth_covariant reflect12_orth sSelf sEmergent depth gain eps isSelf cut⟩⟩
  · refine ⟨by simp [coupleL2Witness], fun hle isSelf cut => ?_, fun hgle isSelf cut => ?_⟩
    · simp [coupleL2Witness, hle]
    · simp [coupleL2Witness, hgle]
  · obtain ⟨ht0, ht1, ht_pos⟩ := tanh_bounds_of_nonneg hd
    have hα0 : 0 ≤ gain * Real.tanh depth := mul_nonneg hg0 ht0
    have hα_le_gain : gain * Real.tanh depth ≤ gain := by nlinarith
    have hα_cap : gain * Real.tanh depth ≤ 9 / 20 := le_trans hα_le_gain hg_cap
    have hmargin : 1 / 10 ≤ 1 - 2 * (gain * Real.tanh depth) := by linarith
    have hα_half : gain * Real.tanh depth < 1 / 2 := by linarith
    refine ⟨hα0, hα_cap, hmargin,
      fun hg_pos => by nlinarith [mul_lt_mul_of_pos_left ht1 hg_pos],
      fun hg_pos hd_pos => mul_pos hg_pos (ht_pos hd_pos), ?_⟩
    unfold coupleL2Witness
    split_ifs with h
    · exact hs
    · exact unitVec_dot_self_eq_one (blend_normSq_pos hs he hα0 hα_half)
  · have hd_pos : 0 < depth := lt_of_le_of_lt heps hd
    obtain ⟨_, ht1, ht_pos⟩ := tanh_bounds_of_nonneg hd_pos.le
    have hα0 : 0 < gain * Real.tanh depth := mul_pos hg0 (ht_pos hd_pos)
    have hα_half : gain * Real.tanh depth < 1 / 2 := by
      have h1 : gain * Real.tanh depth < gain * 1 := mul_lt_mul_of_pos_left ht1 hg0
      linarith
    have hcond : ¬((cut && isSelf) = true ∨ depth ≤ eps ∨ gain ≤ 0) := by
      push Not
      exact ⟨by simpa using hncut, hd, hg0⟩
    unfold coupleL2Witness
    rw [if_neg hcond]
    exact unitVec_blend_alignment_strict_increase hs he hα0 hα_half hlo hhi

end ChordalNLERPBlend

/-! ============================================================================
    REGISTERED RUNG-0 `NodeMeta` RECORDS (5 KERNEL-CHECKED `.mathematics` NODES)
    ============================================================================ -/

def node_l2Witness_orth_equivariant_and_eigen_invariant : NodeMeta :=
  { decl := ``l2Witness_orth_equivariant_and_eigen_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    title := "L2 WITNESS EXACT O(n) EQUIVARIANCE & SPECTRAL/FROBENIUS INVARIANCE (INCL. det Q = -1): rank-1 meta-coherence update M + alpha xi xi^T, symmetry, witness rotor conjugation U -> Q U Q^T, trace, Frobenius norm squared, quadratic/Rayleigh form, and eigenmodes are exact O(n) equivariants/invariants for all Q^T Q = 1, witnessed explicitly at n = 12 by improper reflection reflect12 (det = -1)",
    paper := "CrystallizedL2WitnessLattice.lean" }

def node_l2Witness_reafferent_cut_iterated_zero_drift : NodeMeta :=
  { decl := ``l2Witness_reafferent_cut_iterated_zero_drift,
    rung := 0, kind := .proven, root := .mathematics,
    title := "L2 WITNESS ITERATED T-STEP REAFFERENT-CUT ZERO DRIFT VS. UNCUT WRITE & BOUNDED NONLINEAR R_gww SATURATION: ReafferentCut holds M_T = M_0 and U_T = U_0 identically across T self-echo steps, raw uncut rank-1 writes strictly inflate trace and mode quadratic form, and nonlinear clrTrajGww separates an uncut impulse alpha > 0 from cold-start 0 into the latched > 4/5 branch while staying bounded by max alpha (c*r/2)",
    paper := "CrystallizedL2WitnessLattice.lean" }

def node_l2Witness_coldStart_bistable_crystallization_and_peeling : NodeMeta :=
  { decl := ``l2Witness_coldStart_bistable_crystallization_and_peeling,
    rung := 0, kind := .proven, root := .mathematics,
    title := "COLD-START MODULE-76 R_gww (bistable_n3) LIVING CLIFFORD-CLR THREE-REGIME PHASE DIAGRAM: proves R_gww(0) = 0, R_gww'(0) = 1/2, Turan overhang R_gww(4/5)/(4/5) = 1305/2074 > 1/2 (r_act <= 4148/1305 < 4), bounded saturation <= max k_0 (c*r/2), Regime A supercritical ignition (c*r > 4, runtime c=1, r=26/5), Regime B 1st-order bistable sleep peeling & IVT saddle/latched roots (4148/1305 < c*r < 4, runtime r_eff=468/125), and Regime C subcritical extinction (c*r < 3 via R_gww k <= 2k/3)",
    paper := "CrystallizedL2WitnessLattice.lean" }

def node_l2Witness_nonrigidity_theme_shift : NodeMeta :=
  { decl := ``l2Witness_nonrigidity_theme_shift,
    rung := 0, kind := .proven, root := .mathematics,
    title := "L2 WITNESS NON-RIGIDITY ORTHOGONAL COEXISTENCE, DOMINANCE FLIP & ACTIVE REFUTATION EXTINCTION VS. STATIC ANCHOR: proves (a) at runtime r=26/5, c_1=18/25, c_2=1, self-supported e_1 remains latched >= 4/5 (multi-basin coexistence) while corroborated orthogonal e_2 ignites from cold start past 2 to flip dominance, (b) under refutation c_1*r < 3, e_1 decays geometrically to 0 while e_2 latches > 4/5, contrasted with a hardcoded static anchor",
    paper := "CrystallizedL2WitnessLattice.lean" }

def node_l2Witness_nlerp_blend_orth_covariant_and_reafferent_zero_drift : NodeMeta :=
  { decl := ``l2Witness_nlerp_blend_orth_covariant_and_reafferent_zero_drift,
    rung := 0, kind := .proven, root := .mathematics,
    title := "COUPLE_L2_WITNESS_TO_S_SELF CHORDAL NLERP BLEND O(12) COVARIANCE & REAFFERENT-CUT ZERO DRIFT: unit((1 - alpha) s_self + alpha s_emergent) with alpha = gain * tanh(depth) and guard (cut && isSelf) || depth <= eps || gain <= 0 achieves exact 0-drift, gain <= 9/20 giving antipodal margin 1 - 2*alpha >= 1/10, strict alpha < gain, S^{n-1} preservation, strict alignment increase, and exact O(n)/O(12) covariance including reflect12 (det = -1)",
    paper := "CrystallizedL2WitnessLattice.lean" }

end Foundation.Rung0.CrystallizedL2WitnessLattice
