/-
Rung 0 (substrate) — CAUSAL BURG / SHERMAN–MORRISON PRECISION RECURSION,
HUBER–NEMATIC SPHERICAL TANGENT DUALITY, ADIABATIC FROZEN-CHART STABILITY,
AND SPINE-ROOTED SU(2) FLOW BRIDGE.

This module formalizes four interconnected Rung-0 theorem families governing exact rank-1
positive-definite precision updates (Sherman–Morrison and the matrix determinant lemma),
log-determinant predictive information-gain telescoping, spherical tangent equivalence between
resolvent repulsion and Huber-saturating nematic repulsion, non-anticipating causal prefix
invariance and Sherman–Morrison recursion, sphere-retraction chord bounds, column sign-flip
instability vs. adiabatic frozen-chart stability, and a spine-rooted quaternion `SU(2)`
constrained-gradient flow bridge connected directly to `SpineSU2.su2Flow` and `BridgeLohe.loheRHS`.

WHAT IS PROVEN (19 registered headline theorems; kernel-checked; standard Lean foundations only):
1. **Family 1 — Exact Sherman–Morrison Rank-1 Precision Update & Information-Gain Telescoping Law
   (7 nodes; all `.mathematics`):**
   - `rankOneUpdate_posDef`: for `S.PosDef` and any `z : Fin D → ℝ`, `S + vecMulVec z z` is
     `PosDef`.
   - `shermanMorrison_denom_ge_one`: for `S.PosDef` and any `z`, `1 ≤ 1 + z ⬝ᵥ S⁻¹ *ᵥ z`
     (hence `0 < 1 + z ⬝ᵥ S⁻¹ *ᵥ z`), with strict inequality `1 < 1 + z ⬝ᵥ S⁻¹ *ᵥ z` whenever
     `z ≠ 0`.
   - `shermanMorrison_rankOne_inv`: for `S.PosDef` and `P := S⁻¹`, `smUpdate P z` is the exact
     two-sided inverse of `S + vecMulVec z z`, equals `(S + vecMulVec z z)⁻¹`, and is `PosDef`.
   - `shermanMorrison_apply_vec`: for `S.PosDef`,
     `(smUpdate S⁻¹ z) *ᵥ z = (1 / (1 + z ⬝ᵥ S⁻¹ *ᵥ z)) • (S⁻¹ *ᵥ z)`.
   - `shermanMorrison_loewner_contraction`: for `S.PosDef`, exact quadratic-form drop
     `v ⬝ᵥ (smUpdate S⁻¹ z *ᵥ v) = v ⬝ᵥ (S⁻¹ *ᵥ v) - (v ⬝ᵥ (S⁻¹ *ᵥ z))² / (1 + z ⬝ᵥ (S⁻¹ *ᵥ z))`
     and two-sided Loewner sandwich `0 ≤ v ⬝ᵥ (smUpdate S⁻¹ z *ᵥ v) ≤ v ⬝ᵥ (S⁻¹ *ᵥ v)`.
   - `matrix_determinant_lemma_rankOne`: for `S.PosDef`, exact rank-1 determinant identity
     `det (S + vecMulVec z z) = det S * (1 + z ⬝ᵥ S⁻¹ *ᵥ z)`.
   - `causal_burg_logDet_telescoping_info_gain`: for `0 < ε₀`, `z : ℕ → Fin D → ℝ`, and `T : ℕ`,
     letting `S_t := causalGramSum ε₀ z t` (strictly prior sum over `τ < t`), `S_T` is `PosDef`
     with positive determinant, satisfies
     `log (det S_T) - D * log ε₀ = ∑ t ∈ range T, log (1 + z t ⬝ᵥ S_t⁻¹ *ᵥ z t)`,
     and every per-step summand is nonnegative.
2. **Family 2 — Resolvent-to-Huber-Nematic Spherical Tangent Duality, Causal Prefix Invariance &
   Retraction Chord Bounds (4 nodes; all `.mathematics`):**
   - `sphere_tangentProj_resolvent_eq_neg_huberNematic`: for `G.PosSemidef`, `0 < ε`, and unit
     `z` (`normSq z = 1`), `G + ε • 1` is `PosDef`,
     `(G * (G + ε • 1)⁻¹) *ᵥ z + ε • ((G + ε • 1)⁻¹ *ᵥ z) = z`,
     and `tangProj z (ε • ((G + ε • 1)⁻¹ *ᵥ z)) = - tangProj z ((G * (G + ε • 1)⁻¹) *ᵥ z)`.
   - `huberNematic_spectral_filter_properties`: for `0 < ε`, `huberFilter ε lam = lam / (lam + ε)`
     vanishes at `0`, maps `[0, ∞)` into `[0, 1)`, is strictly increasing on `[0, ∞)`, satisfies
     `ε * huberFilter ε lam ≤ lam` for `0 ≤ lam`, and satisfies `r * huberFilter r lam → lam` as
     `r → +∞`.
   - `causal_shermanMorrison_strict_causality`: if `z₁, z₂ : ℕ → Fin D → ℝ` agree for all
     `τ ≤ t` (0-indexed; zero dependence on future `τ > t`), then for `0 < ε₀`,
     `causalGramSum ε₀ z₁ (t + 1)` is `PosDef` and equals `causalGramSum ε₀ z₂ (t + 1)`, their
     inverses coincide, the strictly-prior inverses at `t` coincide,
     `causalBurgTangentForce ε₀ z₁ t = causalBurgTangentForce ε₀ z₂ t`, and the exact recursion
     `(causalGramSum ε₀ z₁ (t + 1))⁻¹ = smUpdate (causalGramSum ε₀ z₁ t)⁻¹ (z₁ t)` holds.
   - `sphere_retraction_chord_bound_and_unit`: for unit `z`, tangent `v` (`z ⬝ᵥ v = 0`), and
     `η : ℝ`, `normSq (z + η • v) = 1 + η² * normSq v ≥ 1`, `tangentRetract z v η` has unit norm,
     and `normSq (tangentRetract z v η - z) = 2 * (1 - 1 / √(1 + η² * normSq v)) ≤ η² * normSq v`.
3. **Family 3 — Column Sign-Flip Instability vs. Adiabatic Frozen-Chart Stability & Spine Bridge
   (5 nodes: 4 `.mathematics`, 1 `.rooted`):**
   - `gram_invariant_under_column_sign_flip`: `gramMatrix` is identically invariant under any
     coordinate sign flip `s : Fin D → ℝ` with `∀ m, (s m)² = 1`.
   - `frozen_chart_alignment_flip_identity`: for any matrix `R₀`, vectors `z, h`, and sign vector
     `s` (`∀ m, s m = 1 ∨ s m = -1`),
     `(R₀ *ᵥ columnSignFlip s z) ⬝ᵥ h` equals
     `(R₀ *ᵥ z) ⬝ᵥ h - 2 * ∑ m, if s m = -1 then z m * (R₀ᵀ *ᵥ h) m else 0`,
     and global flip `s = fun _ => -1` negates the alignment exactly.
   - `adiabatic_frozen_chart_stability`: for orthogonal `R₀` (`R₀ᵀ * R₀ = 1`), `R₀` preserves
     displacement `normSq`, bounds squared alignment drift by `normSq (z' - z) * normSq h`, and
     for any unit `z` and tangent `v` bounds single-step retracted alignment drift squared by
     `η² * normSq v * normSq h`.
   - `adiabatic_multistep_frozen_chart_drift`: for orthogonal `R₀` and `K` steps with
     `√(normSq (z (k + 1) - z k)) ≤ δ k` (`k < K`),
     `√(normSq (R₀ *ᵥ z K - R₀ *ᵥ z 0)) ≤ ∑ k ∈ range K, δ k`.
   - **Spine-Rooted Bridge (`root := .rooted`):**
     - `causal_burg_quat_flow_eq_loheRHS_add_burg`: for row-`i₀`-symmetric `K : Coupling (Fin N)`,
       unit quaternions `q : Fin N → ℍ`, `α, ε : ℝ`, and `P : Matrix (Fin 4) (Fin 4) ℝ` with
       `P.PosDef`, proves ambient `HasGradientAt`, non-vacuous existence of
       `IsConstrainedGradientFor` on `S³ ⊂ ℍ`, exact tangent decomposition of `-t` into
       `coupledLoheDescentField` plus `projTangent (q i₀) ((α * ε) • quatMatApply P (q i₀))`
       (and `-coupledLoheGradRHS` minus `loheRHS`), exact `M₂(ℂ)` matrix mapping via
       `Quaternion.toMatrixℂ (2 • (-t))` to `SpineSU2.su2Flow` plus projected Burg force, and
       when `P = (G + ε • 1)⁻¹` (`G.PosSemidef`, `0 < ε`), exact identification of that Burg
       summand with `toMatrixℂ (2 • loheRHS (q i₀) (α • quatMatApply (G * P) (q i₀)))`.
4. **Family 4 — Concrete Finite-Matrix Non-Vacuity Witnesses (3 nodes; all `.mathematics`):**
   - `witness_shermanMorrison_and_detLemma_fin2`: explicit `D = 2` sequence (`ε₀ = 1/2`, unit
     initial vectors `z 0 = ![1, 0]`, `z 1 = ![3/5, 4/5]`, and zero tail `z (k + 2) = 0`), with
     `S_k := causalGramSum ε₀ z k`, proving exact rational `S₁, S₁⁻¹, det S₁ = 3/4 = det S₀ * 3`,
     `S₂, S₂⁻¹, det S₂ = 189/100 = det S₁ * (63/25)`, Sherman–Morrison inverse & vector-application
     identities, rank-1 determinant factorizations, and log-det telescoping sum
     `log 3 + log (63 / 25)` with strictly positive summands.
   - `witness_huberNematic_signal_noise_separation`: explicit evaluation of `huberFilter` at
     `lam ∈ {0, 2, 30}` for `ε = 1/2` (`h(0) = 0`, `h(2) = 4/5 > 3/4`, `h(30) = 60/61`) vs.
     `ε = 20` (`h(0) = 0`, `h(2) = 1/11 < 1/10`, `h(30) = 3/5 > 1/2`), with exact ratio
     comparison `h(1/2, 30) / h(1/2, 2) = 75/61 < 2` vs. `h(20, 30) / h(20, 2) = 33/5 > 6`.
   - `witness_gauge_flip_vs_adiabatic_fin2`: explicit `D = 2` witness (`R₀ = 1`, `z = ![1, 0]`,
     `h = ![1, 0]`, `v = ![0, 1]`, `η = 1/10`) contrasting mode-0 sign flip (identical `gramMatrix`,
     alignment `+1 → -1`) against adiabatic sphere retraction (unit norm, exact alignment
     `10 / √101 > 9/10`, and `normSq (z' - z) ≤ 1/100`).

HARD BOUNDARY (do not round up):
- All indexing of sequences `z : ℕ → Fin D → ℝ` and coordinate modes `m : Fin D` is 0-indexed:
  `causalGramSum ε₀ z T` sums `vecMulVec (z τ) (z τ)` over `τ ∈ Finset.range T = {0, ..., T - 1}`.
  In particular, `causalGramSum ε₀ z (t + 1)` is the inclusive causal sum over `τ ≤ t`, while
  `causalGramSum ε₀ z t` is the strictly-prior causal sum over `τ < t`.
- `smUpdate P z` is the symmetric Sherman–Morrison rank-1 update formula; Theorem 1.3 certifies
  its exact inverse property for `P = S⁻¹` with `S.PosDef` (so `S` and `P` are symmetric). No
  general non-symmetric rank-1 inverse formula is claimed here.
- `causal_burg_logDet_telescoping_info_gain` proves the exact algebraic log-determinant
  telescoping identity and nonnegativity of each summand; no probabilistic Gaussian-process,
  Kalman-filter posterior, or Shannon mutual-information model is formalized here. (Informal
  remark, not formalized here: in Gaussian linear models with prior precision `ε₀ I` and unit
  observation noise, `(1/2) log (1 + z_tᵀ S_t⁻¹ z_t)` with `S_t := causalGramSum ε₀ z t` (`τ < t`)
  is the exact predictive information gain.)
- `huberNematic_spectral_filter_properties` and `witness_huberNematic_signal_noise_separation`
  analyze the scalar rational filter `huberFilter ε lam = lam / (lam + ε)` directly on `ℝ`; no
  matrix spectral diagonalization identifying `huberFilter` with eigenvalues of `G * (G + ε • 1)⁻¹`
  and no empirical MQAR accuracy or benchmark bound are formalized here. (Informal remarks, not
  formalized here: for `G.PosSemidef` and `0 < ε`, on an eigenmode `G v = λ v` one has
  `G (G + ε I)⁻¹ v = huberFilter ε λ • v`, and the `lam ∈ {0, 2, 30}` witness reflects the
  separation between noise, key, and dominant cone modes observed in associative-recall
  diagnostics.)
- `causal_burg_quat_flow_eq_loheRHS_add_burg` certifies exact STATIC single-site ambient and
  constrained spherical gradients at `q i₀` for the frozen-precision quadratic surrogate
  `-((α * ε) / 2) inner ℝ x (quatMatApply P x)` with an arbitrary fixed `P.PosDef` (NOT the
  log-determinant barrier `-log det(causalGramSum ...)`, and `P` is not specialized inside
  Theorem 3.5 to `(causalGramSum ε₀ z t)⁻¹`, though for `0 < ε₀` and `D = 4`, any inverse
  `(causalGramSum ε₀ z t)⁻¹` satisfies `PosDef` by Theorem 1.7 and `Matrix.PosDef.inv`). Tangency
  of `Quaternion.toMatrixℂ (2 • (-t))` to `SU(2)` at `SpineSU2.ofQuat q hq 1 i₀` is not restated
  as a separate conjunct here, and no coupled multi-site ODE existence, continuous-time stability,
  or convergence to global equilibria is formalized here.
- Every internal helper lemma is `private`; all 19 public `theorem` declarations are registered
  1-to-1 with `NodeMeta` (`rung := 0, kind := .proven, imports := []`), with `root := .rooted`
  used strictly on `causal_burg_quat_flow_eq_loheRHS_add_burg`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.CouplingLaplacianPlatonic
import Foundation.Rung0_Substrate.UniversalCouplingManifold
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems
import Foundation.Rung0_Substrate.SpectralLoheNystromDuality

namespace Foundation.Rung0.CausalBurgSM

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.CouplingLaplacianPlatonic
open Foundation.Rung0.UniversalCouplingManifold
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Finset Matrix
open scoped BigOperators RealInnerProductSpace Quaternion

/-! ## 0. Core Definitions & Private Helper Infrastructure -/

section CoreDefinitions

/-- Symmetric Sherman–Morrison rank-1 precision update
  `smUpdate P z := P - (1 / (1 + z ⬝ᵥ P *ᵥ z)) • (P *ᵥ z) (P *ᵥ z)ᵀ`.
Exact inverse of `S + z zᵀ` when `S.PosDef` and `P = S⁻¹` (Theorem 1.3). -/
noncomputable def smUpdate {D : ℕ}
    (P : Matrix (Fin D) (Fin D) ℝ) (z : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  P - (1 / (1 + dotProduct z (P.mulVec z))) •
    Matrix.vecMulVec (P.mulVec z) (P.mulVec z)

/-- Causal cumulative ridge-regularized outer-product sum over `0 ≤ τ < T` (0-indexed):
  `causalGramSum ε₀ z T := ε₀ • 1 + ∑ τ ∈ Finset.range T, z τ (z τ)ᵀ`. -/
def causalGramSum {D : ℕ} (ε₀ : ℝ) (z : ℕ → Fin D → ℝ) (T : ℕ) :
    Matrix (Fin D) (Fin D) ℝ :=
  ε₀ • (1 : Matrix (Fin D) (Fin D) ℝ) +
    ∑ τ ∈ Finset.range T, Matrix.vecMulVec (z τ) (z τ)

/-- Scalar Huber-nematic spectral filter `huberFilter ε lam := lam / (lam + ε)`. -/
noncomputable def huberFilter (ε lam : ℝ) : ℝ :=
  lam / (lam + ε)

/-- Inclusive causal Burg / Huber-resolvent spherical tangent force at 0-indexed step `t`:
  `tangProj (z t) (ε₀ • ((causalGramSum ε₀ z (t + 1))⁻¹ *ᵥ z t))`. -/
noncomputable def causalBurgTangentForce {D : ℕ}
    (ε₀ : ℝ) (z : ℕ → Fin D → ℝ) (t : ℕ) : Fin D → ℝ :=
  tangProj (z t) (ε₀ • ((causalGramSum ε₀ z (t + 1))⁻¹.mulVec (z t)))

/-- Unit-sphere retraction along a tangent vector `v` with step size `η`:
  `tangentRetract z v η := (1 / √(normSq (z + η • v))) • (z + η • v)`.
Coincides definitionally with `ZeroNNFrontier.sphereRetract z g η` when `v = tangProj z g`
(certified by the `example` immediately below). -/
noncomputable def tangentRetract {D : ℕ} (z v : Fin D → ℝ) (η : ℝ) : Fin D → ℝ :=
  (1 / Real.sqrt (normSq (z + η • v))) • (z + η • v)

example {D : ℕ} (z g : Fin D → ℝ) (η : ℝ) :
    tangentRetract z (tangProj z g) η = sphereRetract z g η :=
  rfl

/-- Coordinatewise sign flip `columnSignFlip s z m := s m * z m`. -/
def columnSignFlip {D : ℕ} (s : Fin D → ℝ) (z : Fin D → ℝ) : Fin D → ℝ :=
  fun m => s m * z m

/-- Linear lift of a `4 × 4` real matrix `P` to `ℍ` via `Quaternion.linearIsometryEquivTuple`. -/
noncomputable def quatMatApply (P : Matrix (Fin 4) (Fin 4) ℝ) (x : ℍ) : ℍ :=
  Quaternion.linearIsometryEquivTuple.symm (WithLp.toLp 2 (P.mulVec (quatCoords x)))

end CoreDefinitions

section PrivateHelpers

private lemma vecMulVec_posSemidef {D : ℕ} (z : Fin D → ℝ) :
    (Matrix.vecMulVec z z).PosSemidef := by
  have hHerm : (Matrix.vecMulVec z z).IsHermitian := by
    ext i j
    simp [Matrix.conjTranspose_apply, Matrix.vecMulVec_apply, mul_comm]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm ?_
  intro x
  have hquad : star x ⬝ᵥ ((Matrix.vecMulVec z z).mulVec x) = (dotProduct z x) ^ 2 := by
    simp only [star_trivial, dotProduct, Matrix.mulVec, Matrix.vecMulVec_apply]
    have hpt : ∀ i : Fin D, x i * ∑ j : Fin D, z i * z j * x j =
        (z i * x i) * ∑ j : Fin D, z j * x j := by
      intro i
      rw [Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    simp_rw [hpt, ← Finset.sum_mul, sq]
  rw [hquad]
  exact sq_nonneg _

private lemma posDef_transpose_eq {D : ℕ} {M : Matrix (Fin D) (Fin D) ℝ} (hM : M.PosDef) :
    Mᵀ = M := by
  have hH := hM.isHermitian
  simpa [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial] using hH

private lemma mul_vecMulVec {D : ℕ} (M : Matrix (Fin D) (Fin D) ℝ) (u v : Fin D → ℝ) :
    M * Matrix.vecMulVec u v = Matrix.vecMulVec (M.mulVec u) v := by
  ext i j
  simp only [Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.mulVec, dotProduct, Finset.sum_mul]
  refine Finset.sum_congr rfl fun k _ => by ring

private lemma vecMulVec_mul {D : ℕ} (u v : Fin D → ℝ) (M : Matrix (Fin D) (Fin D) ℝ) :
    Matrix.vecMulVec u v * M = Matrix.vecMulVec u (Mᵀ.mulVec v) := by
  ext i j
  simp only [Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.mulVec, dotProduct,
    Matrix.transpose_apply, Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => by ring

private lemma vecMulVec_mul_vecMulVec {D : ℕ} (a b c d : Fin D → ℝ) :
    Matrix.vecMulVec a b * Matrix.vecMulVec c d =
      (dotProduct b c) • Matrix.vecMulVec a d := by
  ext i j
  simp only [Matrix.mul_apply, Matrix.vecMulVec_apply, Matrix.smul_apply, smul_eq_mul, dotProduct]
  have hpt : ∀ k : Fin D, a i * b k * (c k * d j) = (b k * c k) * (a i * d j) := by
    intro k; ring
  simp_rw [hpt, ← Finset.sum_mul]

private lemma vecMulVec_mulVec_real {D : ℕ} (u v w : Fin D → ℝ) :
    (Matrix.vecMulVec u v).mulVec w = (dotProduct v w) • u := by
  funext i
  simp only [Matrix.mulVec, Matrix.vecMulVec_apply, dotProduct, Pi.smul_apply, smul_eq_mul]
  have hpt : ∀ j : Fin D, u i * v j * w j = (v j * w j) * u i := by intro j; ring
  simp_rw [hpt, ← Finset.sum_mul]

private lemma det_one_add_vecMulVec {D : ℕ} (u v : Fin D → ℝ) :
    Matrix.det (1 + Matrix.vecMulVec u v) = 1 + dotProduct v u := by
  let A : Matrix (Fin D) (Fin 1) ℝ := Matrix.of fun i _ => u i
  let B : Matrix (Fin 1) (Fin D) ℝ := Matrix.of fun _ j => v j
  have hAB : A * B = Matrix.vecMulVec u v := by
    ext i j
    simp [A, B, Matrix.mul_apply, Matrix.vecMulVec_apply]
  have hBA : B * A = Matrix.of fun _ _ => dotProduct v u := by
    ext i j
    simp [A, B, Matrix.mul_apply, dotProduct]
  rw [← hAB, Matrix.det_one_add_mul_comm A B, hBA, Matrix.det_fin_one]
  simp

private lemma causalGramSum_zero {D : ℕ} (ε₀ : ℝ) (z : ℕ → Fin D → ℝ) :
    causalGramSum ε₀ z 0 = ε₀ • (1 : Matrix (Fin D) (Fin D) ℝ) := by
  simp [causalGramSum]

private lemma causalGramSum_succ {D : ℕ} (ε₀ : ℝ) (z : ℕ → Fin D → ℝ) (t : ℕ) :
    causalGramSum ε₀ z (t + 1) = causalGramSum ε₀ z t + Matrix.vecMulVec (z t) (z t) := by
  simp only [causalGramSum, Finset.sum_range_succ]
  abel

private lemma tangProj_add {D : ℕ} (z a b : Fin D → ℝ) :
    tangProj z (a + b) = tangProj z a + tangProj z b := by
  funext k
  simp only [tangProj, Pi.add_apply, dot_add_left]
  ring

private lemma tangProj_self_of_unit {D : ℕ} {z : Fin D → ℝ} (hz : normSq z = 1) :
    tangProj z z = 0 := by
  funext k
  simp only [tangProj, Pi.zero_apply]
  change z k - normSq z * z k = 0
  rw [hz]
  ring

private lemma dotProduct_mulVec_eq {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) (u v : Fin D → ℝ) :
    dotProduct (A.mulVec u) v = dotProduct u (Aᵀ.mulVec v) := by
  simp only [dotProduct, Matrix.mulVec, Matrix.transpose_apply, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by ring

private lemma sqrt_normSq_add_le {D : ℕ} (u v : Fin D → ℝ) :
    Real.sqrt (normSq (u + v)) ≤ Real.sqrt (normSq u) + Real.sqrt (normSq v) := by
  have hnu : 0 ≤ normSq u := normSq_nonneg u
  have hnv : 0 ≤ normSq v := normSq_nonneg v
  have hcs : dot u v ≤ Real.sqrt (normSq u) * Real.sqrt (normSq v) := by
    have hsq : (dot u v) ^ 2 ≤ (Real.sqrt (normSq u) * Real.sqrt (normSq v)) ^ 2 := by
      rw [mul_pow, Real.sq_sqrt hnu, Real.sq_sqrt hnv]
      exact dot_sq_le_normSq_mul_normSq u v
    nlinarith [mul_nonneg (Real.sqrt_nonneg (normSq u)) (Real.sqrt_nonneg (normSq v))]
  have hrhs_nn : 0 ≤ Real.sqrt (normSq u) + Real.sqrt (normSq v) :=
    add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
  rw [Real.sqrt_le_iff]
  refine ⟨hrhs_nn, ?_⟩
  rw [normSq_add]
  have hsq_rhs : (Real.sqrt (normSq u) + Real.sqrt (normSq v)) ^ 2 =
      normSq u + 2 * (Real.sqrt (normSq u) * Real.sqrt (normSq v)) + normSq v := by
    ring_nf
    rw [Real.sq_sqrt hnu, Real.sq_sqrt hnv]
  linarith

private lemma quatCoords_apply_toLp (v : Fin 4 → ℝ) :
    quatCoords (Quaternion.linearIsometryEquivTuple.symm (WithLp.toLp 2 v)) = v := by
  funext k
  fin_cases k <;> simp [quatCoords]

private lemma quatCoords_quatMatApply (P : Matrix (Fin 4) (Fin 4) ℝ) (x : ℍ) :
    quatCoords (quatMatApply P x) = P.mulVec (quatCoords x) := by
  unfold quatMatApply
  exact quatCoords_apply_toLp _

private lemma inner_quatMatApply (P : Matrix (Fin 4) (Fin 4) ℝ) (x y : ℍ) :
    inner ℝ (quatMatApply P x) y = dotProduct (P.mulVec (quatCoords x)) (quatCoords y) := by
  have h1 := Quaternion.linearIsometryEquivTuple.inner_map_map (quatMatApply P x) y
  rw [← h1, PiLp.inner_apply]
  have hq := quatCoords_quatMatApply P x
  simp only [dotProduct]
  refine Finset.sum_congr rfl fun k _ => ?_
  have hkx : (Quaternion.linearIsometryEquivTuple (quatMatApply P x)) k =
      (P.mulVec (quatCoords x)) k := by
    have := congrFun hq k
    simpa [quatCoords] using this
  simp only [RCLike.inner_apply, conj_trivial, hkx, quatCoords]
  ring

private lemma quatMatApply_isSymmetric {P : Matrix (Fin 4) (Fin 4) ℝ} (hPT : Pᵀ = P) (x y : ℍ) :
    inner ℝ x (quatMatApply P y) = inner ℝ (quatMatApply P x) y := by
  rw [real_inner_comm (quatMatApply P y) x, inner_quatMatApply, inner_quatMatApply,
    dotProduct_mulVec_eq, hPT, dotProduct_comm]

private lemma quatMatApply_linearMap (P : Matrix (Fin 4) (Fin 4) ℝ) :
    ∃ L : ℍ →L[ℝ] ℍ, ∀ x : ℍ, L x = quatMatApply P x := by
  let fLin : ℍ →ₗ[ℝ] ℍ :=
    { toFun := quatMatApply P
      map_add' := fun x y => by
        unfold quatMatApply
        have hadd : quatCoords (x + y) = quatCoords x + quatCoords y := by
          funext k
          fin_cases k <;> simp [quatCoords]
        rw [hadd, Matrix.mulVec_add, WithLp.toLp_add, map_add]
      map_smul' := fun c x => by
        unfold quatMatApply
        have hsmul : quatCoords (c • x) = c • quatCoords x := by
          funext k
          fin_cases k <;> simp [quatCoords]
        rw [hsmul, Matrix.mulVec_smul, WithLp.toLp_smul, map_smul, RingHom.id_apply] }
  exact ⟨fLin.toContinuousLinearMap, fun _ => rfl⟩

private lemma quatMatApply_smul (c : ℝ) (P : Matrix (Fin 4) (Fin 4) ℝ) (x : ℍ) :
    quatMatApply (c • P) x = c • quatMatApply P x := by
  unfold quatMatApply
  rw [Matrix.smul_mulVec, WithLp.toLp_smul, map_smul]

private lemma quatMatApply_add (A B : Matrix (Fin 4) (Fin 4) ℝ) (x : ℍ) :
    quatMatApply (A + B) x = quatMatApply A x + quatMatApply B x := by
  unfold quatMatApply
  rw [Matrix.add_mulVec, WithLp.toLp_add, map_add]

private lemma quatMatApply_one (x : ℍ) :
    quatMatApply (1 : Matrix (Fin 4) (Fin 4) ℝ) x = x := by
  unfold quatMatApply
  rw [Matrix.one_mulVec]
  have hEq : WithLp.toLp 2 (quatCoords x) = Quaternion.linearIsometryEquivTuple x := by
    ext k
    rfl
  rw [hEq, LinearIsometryEquiv.symm_apply_apply]

end PrivateHelpers

/-! ## 1. Family 1 — Sherman–Morrison Rank-1 Precision Update & Information-Gain Telescoping -/

section Family1

/-- **Theorem 1.1 — Rank-1 Outer-Product Update Preserves Positive Definiteness.**
For any positive-definite real matrix `S : Matrix (Fin D) (Fin D) ℝ` and any vector
`z : Fin D → ℝ`, the rank-1 updated matrix `S + Matrix.vecMulVec z z` is `PosDef`. -/
theorem rankOneUpdate_posDef
    {D : ℕ} {S : Matrix (Fin D) (Fin D) ℝ} (hS : S.PosDef) (z : Fin D → ℝ) :
    (S + Matrix.vecMulVec z z).PosDef :=
  hS.add_posSemidef (vecMulVec_posSemidef z)

/-- **Theorem 1.2 — Sherman–Morrison Denominator Lower Bound.**
For any `S.PosDef` and any `z : Fin D → ℝ`, the rank-1 innovation denominator satisfies:
1. `1 ≤ 1 + z ⬝ᵥ S⁻¹ *ᵥ z`;
2. `0 < 1 + z ⬝ᵥ S⁻¹ *ᵥ z`;
3. `z ≠ 0 → 1 < 1 + z ⬝ᵥ S⁻¹ *ᵥ z`. -/
theorem shermanMorrison_denom_ge_one
    {D : ℕ} {S : Matrix (Fin D) (Fin D) ℝ} (hS : S.PosDef) (z : Fin D → ℝ) :
    1 ≤ 1 + dotProduct z (S⁻¹.mulVec z) ∧
    0 < 1 + dotProduct z (S⁻¹.mulVec z) ∧
    (z ≠ 0 → 1 < 1 + dotProduct z (S⁻¹.mulVec z)) := by
  have hP : S⁻¹.PosDef := hS.inv
  have hnn : 0 ≤ dotProduct z (S⁻¹.mulVec z) := by
    simpa [star_trivial] using hP.posSemidef.dotProduct_mulVec_nonneg z
  refine ⟨by linarith, by linarith, fun hz => ?_⟩
  have hpos : 0 < dotProduct z (S⁻¹.mulVec z) := by
    simpa [star_trivial] using hP.dotProduct_mulVec_pos hz
  linarith

/-- **Theorem 1.3 — Exact Symmetric Sherman–Morrison Rank-1 Matrix Inverse.**
For `S.PosDef` and `P := S⁻¹`, the symmetric rank-1 update
`smUpdate P z = P - (1 / (1 + z ⬝ᵥ P *ᵥ z)) • vecMulVec (P *ᵥ z) (P *ᵥ z)` satisfies:
1. `(S + vecMulVec z z) * smUpdate P z = 1`;
2. `smUpdate P z * (S + vecMulVec z z) = 1`;
3. `(S + vecMulVec z z)⁻¹ = smUpdate P z`;
4. `(smUpdate P z).PosDef`. -/
theorem shermanMorrison_rankOne_inv
    {D : ℕ} {S : Matrix (Fin D) (Fin D) ℝ} (hS : S.PosDef) (z : Fin D → ℝ) :
    let P := S⁻¹
    (S + Matrix.vecMulVec z z) * smUpdate P z = 1 ∧
    smUpdate P z * (S + Matrix.vecMulVec z z) = 1 ∧
    (S + Matrix.vecMulVec z z)⁻¹ = smUpdate P z ∧
    (smUpdate P z).PosDef := by
  intro P
  have hP_pd : P.PosDef := hS.inv
  have hST : Sᵀ = S := posDef_transpose_eq hS
  have hPT : Pᵀ = P := posDef_transpose_eq hP_pd
  have hSdet : IsUnit S.det := isUnit_iff_ne_zero.mpr (ne_of_gt hS.det_pos)
  have hSP : S * P = 1 := Matrix.mul_nonsing_inv S hSdet
  have hPS : P * S = 1 := Matrix.nonsing_inv_mul S hSdet
  set u : Fin D → ℝ := P.mulVec z
  set α : ℝ := dotProduct z u
  set d : ℝ := 1 + α
  have hd_pos : 0 < d := (shermanMorrison_denom_ge_one hS z).2.1
  have hd_ne : d ≠ 0 := ne_of_gt hd_pos
  have hSu : S.mulVec u = z := by
    dsimp only [u]
    rw [Matrix.mulVec_mulVec, hSP, Matrix.one_mulVec]
  have hRight : (S + Matrix.vecMulVec z z) * smUpdate P z = 1 := by
    unfold smUpdate
    dsimp only [P]
    rw [Matrix.add_mul, Matrix.mul_sub, Matrix.mul_sub, hSP, Matrix.mul_smul, Matrix.mul_smul]
    change 1 - (1 / d) • (S * Matrix.vecMulVec u u) +
      (Matrix.vecMulVec z z * P - (1 / d) • (Matrix.vecMulVec z z * Matrix.vecMulVec u u)) = 1
    rw [mul_vecMulVec S u u, hSu, vecMulVec_mul z z P, hPT, vecMulVec_mul_vecMulVec z z u u]
    change 1 - (1 / d) • Matrix.vecMulVec z u +
      (Matrix.vecMulVec z u - (1 / d) • (α • Matrix.vecMulVec z u)) = 1
    ext i j
    simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul,
      Matrix.one_apply]
    have hcoeff : 1 - (1 / d) - (1 / d) * α = 0 := by
      have h1a : 1 + α ≠ 0 := hd_ne
      dsimp only [d]
      field_simp [h1a]
      ring
    calc
      (if i = j then (1 : ℝ) else 0) - 1 / d * Matrix.vecMulVec z u i j +
          (Matrix.vecMulVec z u i j - 1 / d * (α * Matrix.vecMulVec z u i j))
          = (if i = j then (1 : ℝ) else 0) +
              (1 - 1 / d - 1 / d * α) * Matrix.vecMulVec z u i j := by ring
      _ = (if i = j then (1 : ℝ) else 0) := by rw [hcoeff, zero_mul, add_zero]
  have hLeft : smUpdate P z * (S + Matrix.vecMulVec z z) = 1 := by
    unfold smUpdate
    dsimp only [P]
    rw [Matrix.sub_mul, Matrix.mul_add, Matrix.mul_add, hPS, Matrix.smul_mul, Matrix.smul_mul]
    change 1 + P * Matrix.vecMulVec z z -
      ((1 / d) • (Matrix.vecMulVec u u * S) +
       (1 / d) • (Matrix.vecMulVec u u * Matrix.vecMulVec z z)) = 1
    rw [mul_vecMulVec P z z, vecMulVec_mul u u S, hST, hSu, vecMulVec_mul_vecMulVec u u z z,
      dotProduct_comm u z]
    change 1 + Matrix.vecMulVec u z -
      ((1 / d) • Matrix.vecMulVec u z + (1 / d) • (α • Matrix.vecMulVec u z)) = 1
    ext i j
    simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul,
      Matrix.one_apply]
    have hcoeff : 1 - (1 / d) - (1 / d) * α = 0 := by
      have h1a : 1 + α ≠ 0 := hd_ne
      dsimp only [d]
      field_simp [h1a]
      ring
    calc
      (if i = j then (1 : ℝ) else 0) + Matrix.vecMulVec u z i j -
          (1 / d * Matrix.vecMulVec u z i j + 1 / d * (α * Matrix.vecMulVec u z i j))
          = (if i = j then (1 : ℝ) else 0) +
              (1 - 1 / d - 1 / d * α) * Matrix.vecMulVec u z i j := by ring
      _ = (if i = j then (1 : ℝ) else 0) := by rw [hcoeff, zero_mul, add_zero]
  have hA_pd : (S + Matrix.vecMulVec z z).PosDef := rankOneUpdate_posDef hS z
  have hA_det : IsUnit (S + Matrix.vecMulVec z z).det :=
    isUnit_iff_ne_zero.mpr (ne_of_gt hA_pd.det_pos)
  have hInv : (S + Matrix.vecMulVec z z)⁻¹ = smUpdate P z := by
    calc
      (S + Matrix.vecMulVec z z)⁻¹
          = (S + Matrix.vecMulVec z z)⁻¹ * 1 := (Matrix.mul_one _).symm
      _ = (S + Matrix.vecMulVec z z)⁻¹ * ((S + Matrix.vecMulVec z z) * smUpdate P z) := by
            rw [hRight]
      _ = ((S + Matrix.vecMulVec z z)⁻¹ * (S + Matrix.vecMulVec z z)) * smUpdate P z := by
            rw [Matrix.mul_assoc]
      _ = smUpdate P z := by rw [Matrix.nonsing_inv_mul _ hA_det, Matrix.one_mul]
  have hSM_pd : (smUpdate P z).PosDef := by
    rw [← hInv]
    exact hA_pd.inv
  exact ⟨hRight, hLeft, hInv, hSM_pd⟩

/-- **Theorem 1.4 — Sherman–Morrison Action on the Inserted Vector.**
For `S.PosDef` and any `z : Fin D → ℝ`, applying the updated precision `smUpdate S⁻¹ z` to `z`
scales `S⁻¹ *ᵥ z` by the exact damping factor `1 / (1 + z ⬝ᵥ S⁻¹ *ᵥ z)`. -/
theorem shermanMorrison_apply_vec
    {D : ℕ} {S : Matrix (Fin D) (Fin D) ℝ} (hS : S.PosDef) (z : Fin D → ℝ) :
    (smUpdate S⁻¹ z).mulVec z =
      (1 / (1 + dotProduct z (S⁻¹.mulVec z))) • (S⁻¹.mulVec z) := by
  set u : Fin D → ℝ := S⁻¹.mulVec z
  set α : ℝ := dotProduct z u
  have hd_ne : 1 + α ≠ 0 := ne_of_gt (shermanMorrison_denom_ge_one hS z).2.1
  unfold smUpdate
  rw [Matrix.sub_mulVec, Matrix.smul_mulVec, vecMulVec_mulVec_real, dotProduct_comm u z]
  funext i
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  change u i - 1 / (1 + α) * (α * u i) = 1 / (1 + α) * u i
  field_simp [hd_ne]
  ring

/-- **Theorem 1.5 — Exact Loewner Contraction of Sherman–Morrison Precision.**
For `S.PosDef` and every probe vector `v : Fin D → ℝ`:
1. `v ⬝ᵥ (smUpdate S⁻¹ z *ᵥ v) = v ⬝ᵥ (S⁻¹ *ᵥ v) - (v ⬝ᵥ (S⁻¹ *ᵥ z))² / (1 + z ⬝ᵥ (S⁻¹ *ᵥ z))`;
2. `0 ≤ v ⬝ᵥ (smUpdate S⁻¹ z *ᵥ v)`;
3. `v ⬝ᵥ (smUpdate S⁻¹ z *ᵥ v) ≤ v ⬝ᵥ (S⁻¹ *ᵥ v)`. -/
theorem shermanMorrison_loewner_contraction
    {D : ℕ} {S : Matrix (Fin D) (Fin D) ℝ} (hS : S.PosDef) (z v : Fin D → ℝ) :
    dotProduct v ((smUpdate S⁻¹ z).mulVec v) =
      dotProduct v (S⁻¹.mulVec v) -
        (dotProduct v (S⁻¹.mulVec z)) ^ 2 / (1 + dotProduct z (S⁻¹.mulVec z)) ∧
    0 ≤ dotProduct v ((smUpdate S⁻¹ z).mulVec v) ∧
    dotProduct v ((smUpdate S⁻¹ z).mulVec v) ≤ dotProduct v (S⁻¹.mulVec v) := by
  set u : Fin D → ℝ := S⁻¹.mulVec z
  have hd_pos : 0 < 1 + dotProduct z u := (shermanMorrison_denom_ge_one hS z).2.1
  have hExact :
      dotProduct v ((smUpdate S⁻¹ z).mulVec v) =
        dotProduct v (S⁻¹.mulVec v) - (dotProduct v u) ^ 2 / (1 + dotProduct z u) := by
    unfold smUpdate
    rw [Matrix.sub_mulVec, Matrix.smul_mulVec, vecMulVec_mulVec_real,
      dotProduct_sub, dotProduct_smul, dotProduct_smul, dotProduct_comm u v]
    simp only [smul_eq_mul]
    ring
  have hSM_pd : (smUpdate S⁻¹ z).PosDef := (shermanMorrison_rankOne_inv hS z).2.2.2
  have hNonneg : 0 ≤ dotProduct v ((smUpdate S⁻¹ z).mulVec v) := by
    simpa [star_trivial] using hSM_pd.posSemidef.dotProduct_mulVec_nonneg v
  have hDrop : 0 ≤ (dotProduct v u) ^ 2 / (1 + dotProduct z u) :=
    div_nonneg (sq_nonneg _) (le_of_lt hd_pos)
  exact ⟨hExact, hNonneg, by linarith⟩

/-- **Theorem 1.6 — Matrix Determinant Lemma (Rank-1 Symmetric Update).**
For `S.PosDef` and any `z : Fin D → ℝ`:
  `Matrix.det (S + Matrix.vecMulVec z z) = Matrix.det S * (1 + z ⬝ᵥ S⁻¹ *ᵥ z)`. -/
theorem matrix_determinant_lemma_rankOne
    {D : ℕ} {S : Matrix (Fin D) (Fin D) ℝ} (hS : S.PosDef) (z : Fin D → ℝ) :
    Matrix.det (S + Matrix.vecMulVec z z) =
      Matrix.det S * (1 + dotProduct z (S⁻¹.mulVec z)) := by
  have hSdet : IsUnit S.det := isUnit_iff_ne_zero.mpr (ne_of_gt hS.det_pos)
  have hSP : S * S⁻¹ = 1 := Matrix.mul_nonsing_inv S hSdet
  have hfac : S + Matrix.vecMulVec z z =
      S * (1 + Matrix.vecMulVec (S⁻¹.mulVec z) z) := by
    rw [Matrix.mul_add, Matrix.mul_one, mul_vecMulVec, Matrix.mulVec_mulVec, hSP,
      Matrix.one_mulVec]
  rw [hfac, Matrix.det_mul, det_one_add_vecMulVec]

/-- **Theorem 1.7 — Causal Log-Determinant Information-Gain Telescoping Law.**
For `0 < ε₀`, any sequence `z : ℕ → Fin D → ℝ`, and any horizon `T : ℕ`:
1. `(causalGramSum ε₀ z T).PosDef`;
2. `0 < Matrix.det (causalGramSum ε₀ z T)`;
3. `Real.log (Matrix.det (causalGramSum ε₀ z T)) - (D : ℝ) * Real.log ε₀ =`
   `∑ t ∈ Finset.range T, Real.log (1 + z t ⬝ᵥ (causalGramSum ε₀ z t)⁻¹ *ᵥ z t)`;
4. Every per-step log-innovation summand is nonnegative (`∀ t : ℕ, 0 ≤ Real.log (...)`). -/
theorem causal_burg_logDet_telescoping_info_gain
    {D : ℕ} {ε₀ : ℝ} (hε : 0 < ε₀) (z : ℕ → Fin D → ℝ) (T : ℕ) :
    (causalGramSum ε₀ z T).PosDef ∧
    0 < Matrix.det (causalGramSum ε₀ z T) ∧
    Real.log (Matrix.det (causalGramSum ε₀ z T)) - (D : ℝ) * Real.log ε₀ =
      ∑ t ∈ Finset.range T,
        Real.log (1 + dotProduct (z t) ((causalGramSum ε₀ z t)⁻¹.mulVec (z t))) ∧
    (∀ t : ℕ,
      0 ≤ Real.log (1 + dotProduct (z t) ((causalGramSum ε₀ z t)⁻¹.mulVec (z t)))) := by
  have hPD_all : ∀ n : ℕ, (causalGramSum ε₀ z n).PosDef := by
    intro n
    induction n with
    | zero =>
      rw [causalGramSum_zero]
      exact Matrix.PosDef.one.smul hε
    | succ k ih =>
      rw [causalGramSum_succ]
      exact rankOneUpdate_posDef ih (z k)
  have hTele : ∀ n : ℕ,
      Real.log (Matrix.det (causalGramSum ε₀ z n)) - (D : ℝ) * Real.log ε₀ =
        ∑ t ∈ Finset.range n,
          Real.log (1 + dotProduct (z t) ((causalGramSum ε₀ z t)⁻¹.mulVec (z t))) := by
    intro n
    induction n with
    | zero =>
      rw [causalGramSum_zero, Matrix.det_smul, Fintype.card_fin, Matrix.det_one, mul_one,
        Real.log_pow, Finset.sum_range_zero, sub_self]
    | succ k ih =>
      rw [causalGramSum_succ, matrix_determinant_lemma_rankOne (hPD_all k) (z k)]
      have hdet_pos : 0 < Matrix.det (causalGramSum ε₀ z k) := (hPD_all k).det_pos
      have hden_pos : 0 < 1 + dotProduct (z k) ((causalGramSum ε₀ z k)⁻¹.mulVec (z k)) :=
        (shermanMorrison_denom_ge_one (hPD_all k) (z k)).2.1
      rw [Real.log_mul (ne_of_gt hdet_pos) (ne_of_gt hden_pos), Finset.sum_range_succ]
      linarith
  have hSummand : ∀ t : ℕ,
      0 ≤ Real.log (1 + dotProduct (z t) ((causalGramSum ε₀ z t)⁻¹.mulVec (z t))) := by
    intro t
    exact Real.log_nonneg (shermanMorrison_denom_ge_one (hPD_all t) (z t)).1
  exact ⟨hPD_all T, (hPD_all T).det_pos, hTele T, hSummand⟩

end Family1

/-! ## 2. Family 2 — Resolvent-to-Huber-Nematic Duality, Causal Prefix Invariance & Retraction -/

section Family2

/-- **Theorem 2.1 — Exact Resolvent-to-Huber-Nematic Spherical Tangent Equivalence.**
For any `G : Matrix (Fin D) (Fin D) ℝ` with `G.PosSemidef`, any `0 < ε`, and any unit vector
`z : Fin D → ℝ` (`normSq z = 1`):
1. `(G + ε • 1).PosDef`;
2. `(G * (G + ε • 1)⁻¹) *ᵥ z + ε • ((G + ε • 1)⁻¹ *ᵥ z) = z`;
3. `tangProj z (ε • ((G + ε • 1)⁻¹ *ᵥ z)) = - tangProj z ((G * (G + ε • 1)⁻¹) *ᵥ z)`
   (using `ZeroNNFrontier.tangProj` on `Fin D → ℝ`). -/
theorem sphere_tangentProj_resolvent_eq_neg_huberNematic
    {D : ℕ} {G : Matrix (Fin D) (Fin D) ℝ} (hG : G.PosSemidef)
    {ε : ℝ} (hε : 0 < ε) (z : Fin D → ℝ) (hz : normSq z = 1) :
    (G + ε • (1 : Matrix (Fin D) (Fin D) ℝ)).PosDef ∧
    (G * (G + ε • 1)⁻¹).mulVec z + ε • ((G + ε • 1)⁻¹.mulVec z) = z ∧
    tangProj z (ε • ((G + ε • 1)⁻¹.mulVec z)) =
      - tangProj z ((G * (G + ε • 1)⁻¹).mulVec z) := by
  have hPD : (G + ε • (1 : Matrix (Fin D) (Fin D) ℝ)).PosDef := by
    rw [add_comm]
    exact (Matrix.PosDef.one.smul hε).add_posSemidef hG
  have hDet : IsUnit (G + ε • (1 : Matrix (Fin D) (Fin D) ℝ)).det :=
    isUnit_iff_ne_zero.mpr (ne_of_gt hPD.det_pos)
  set R : Matrix (Fin D) (Fin D) ℝ := (G + ε • 1)⁻¹
  have hMul : (G + ε • (1 : Matrix (Fin D) (Fin D) ℝ)) * R = 1 :=
    Matrix.mul_nonsing_inv _ hDet
  have hSplit : (G * R).mulVec z + ε • (R.mulVec z) = z := by
    have hMat : G * R + ε • R = 1 := by
      calc
        G * R + ε • R = G * R + (ε • (1 : Matrix (Fin D) (Fin D) ℝ)) * R := by
          rw [Matrix.smul_mul, Matrix.one_mul]
        _ = (G + ε • (1 : Matrix (Fin D) (Fin D) ℝ)) * R := (Matrix.add_mul _ _ _).symm
        _ = 1 := hMul
    calc
      (G * R).mulVec z + ε • (R.mulVec z)
          = (G * R).mulVec z + (ε • R).mulVec z := by rw [Matrix.smul_mulVec]
      _ = (G * R + ε • R).mulVec z := (Matrix.add_mulVec _ _ _).symm
      _ = (1 : Matrix (Fin D) (Fin D) ℝ).mulVec z := by rw [hMat]
      _ = z := Matrix.one_mulVec z
  have hTang : tangProj z (ε • (R.mulVec z)) = - tangProj z ((G * R).mulVec z) := by
    have hSum : tangProj z ((G * R).mulVec z) + tangProj z (ε • (R.mulVec z)) = 0 := by
      rw [← tangProj_add, hSplit, tangProj_self_of_unit hz]
    exact eq_neg_of_add_eq_zero_right hSum
  exact ⟨hPD, hSplit, hTang⟩

/-- **Theorem 2.2 — Spectral Properties of the Huber-Nematic Filter `lam / (lam + ε)`.**
For every `0 < ε`:
1. `huberFilter ε 0 = 0`;
2. `∀ lam ≥ 0, 0 ≤ huberFilter ε lam ∧ huberFilter ε lam < 1`;
3. `∀ 0 ≤ lam₁ < lam₂, huberFilter ε lam₁ < huberFilter ε lam₂`;
4. `∀ lam ≥ 0, ε * huberFilter ε lam ≤ lam`;
5. `∀ lam : ℝ, Filter.Tendsto (fun r => r * huberFilter r lam) Filter.atTop (nhds lam)`. -/
theorem huberNematic_spectral_filter_properties {ε : ℝ} (hε : 0 < ε) :
    huberFilter ε 0 = 0 ∧
    (∀ lam : ℝ, 0 ≤ lam → 0 ≤ huberFilter ε lam ∧ huberFilter ε lam < 1) ∧
    (∀ lam₁ lam₂ : ℝ, 0 ≤ lam₁ → lam₁ < lam₂ →
      huberFilter ε lam₁ < huberFilter ε lam₂) ∧
    (∀ lam : ℝ, 0 ≤ lam → ε * huberFilter ε lam ≤ lam) ∧
    (∀ lam : ℝ,
      Filter.Tendsto (fun r : ℝ => r * huberFilter r lam) Filter.atTop (nhds lam)) := by
  have hZero : huberFilter ε 0 = 0 := by
    unfold huberFilter; simp
  have hBounds : ∀ lam : ℝ, 0 ≤ lam → 0 ≤ huberFilter ε lam ∧ huberFilter ε lam < 1 := by
    intro lam hlam
    have hden : 0 < lam + ε := by linarith
    unfold huberFilter
    refine ⟨div_nonneg hlam (le_of_lt hden), ?_⟩
    rw [div_lt_one hden]
    linarith
  have hMono : ∀ lam₁ lam₂ : ℝ, 0 ≤ lam₁ → lam₁ < lam₂ →
      huberFilter ε lam₁ < huberFilter ε lam₂ := by
    intro lam₁ lam₂ h1 hlt
    have hd1 : 0 < lam₁ + ε := by linarith
    have hd2 : 0 < lam₂ + ε := by linarith
    unfold huberFilter
    rw [div_lt_div_iff₀ hd1 hd2]
    nlinarith
  have hDom : ∀ lam : ℝ, 0 ≤ lam → ε * huberFilter ε lam ≤ lam := by
    intro lam hlam
    have hden : 0 < lam + ε := by linarith
    unfold huberFilter
    rw [mul_div_assoc', div_le_iff₀ hden]
    nlinarith
  have hLim : ∀ lam : ℝ,
      Filter.Tendsto (fun r : ℝ => r * huberFilter r lam) Filter.atTop (nhds lam) := by
    intro lam
    have hDivZero : Filter.Tendsto (fun r : ℝ => lam / r) Filter.atTop (nhds 0) :=
      tendsto_const_nhds.div_atTop Filter.tendsto_id
    have hDenOne : Filter.Tendsto (fun r : ℝ => lam / r + 1) Filter.atTop (nhds 1) := by
      simpa using hDivZero.add tendsto_const_nhds
    have hQuot : Filter.Tendsto (fun r : ℝ => lam / (lam / r + 1)) Filter.atTop (nhds lam) := by
      convert (tendsto_const_nhds (x := lam)).div hDenOne one_ne_zero using 1
      simp
    refine hQuot.congr' ?_
    filter_upwards [Filter.eventually_gt_atTop (max 0 (-lam))] with r hr
    have hr_pos : 0 < r := lt_of_le_of_lt (le_max_left _ _) hr
    have hsum_pos : 0 < lam + r := by
      have h2 : -lam < r := lt_of_le_of_lt (le_max_right _ _) hr
      linarith
    have hr_ne : r ≠ 0 := ne_of_gt hr_pos
    have hsum_ne : lam + r ≠ 0 := ne_of_gt hsum_pos
    unfold huberFilter
    field_simp [hr_ne, hsum_ne]
  exact ⟨hZero, hBounds, hMono, hDom, hLim⟩

/-- **Theorem 2.3 — Non-Anticipating Prefix Causality & Sherman–Morrison Precision Recursion.**
For `0 < ε₀`, any 0-indexed time `t : ℕ`, and any two sequences `z₁, z₂ : ℕ → Fin D → ℝ`
agreeing on all past-and-present steps `∀ τ ≤ t, z₁ τ = z₂ τ` (zero dependence on future `τ > t`):
1. `(causalGramSum ε₀ z₁ (t + 1)).PosDef`;
2. `causalGramSum ε₀ z₁ (t + 1) = causalGramSum ε₀ z₂ (t + 1)`;
3. `(causalGramSum ε₀ z₁ (t + 1))⁻¹ = (causalGramSum ε₀ z₂ (t + 1))⁻¹`;
4. `causalBurgTangentForce ε₀ z₁ t = causalBurgTangentForce ε₀ z₂ t`;
5. `(causalGramSum ε₀ z₁ t)⁻¹ = (causalGramSum ε₀ z₂ t)⁻¹` (strictly-prior precision; uses `τ < t`);
6. `(causalGramSum ε₀ z₁ (t + 1))⁻¹ = smUpdate (causalGramSum ε₀ z₁ t)⁻¹ (z₁ t)`
   (exact online Sherman–Morrison recursion at every step `t`). -/
theorem causal_shermanMorrison_strict_causality
    {D : ℕ} {ε₀ : ℝ} (hε : 0 < ε₀) (z₁ z₂ : ℕ → Fin D → ℝ) (t : ℕ)
    (hprefix : ∀ τ : ℕ, τ ≤ t → z₁ τ = z₂ τ) :
    (causalGramSum ε₀ z₁ (t + 1)).PosDef ∧
    causalGramSum ε₀ z₁ (t + 1) = causalGramSum ε₀ z₂ (t + 1) ∧
    (causalGramSum ε₀ z₁ (t + 1))⁻¹ = (causalGramSum ε₀ z₂ (t + 1))⁻¹ ∧
    causalBurgTangentForce ε₀ z₁ t = causalBurgTangentForce ε₀ z₂ t ∧
    (causalGramSum ε₀ z₁ t)⁻¹ = (causalGramSum ε₀ z₂ t)⁻¹ ∧
    (causalGramSum ε₀ z₁ (t + 1))⁻¹ = smUpdate (causalGramSum ε₀ z₁ t)⁻¹ (z₁ t) := by
  have hPD_prior : (causalGramSum ε₀ z₁ t).PosDef :=
    (causal_burg_logDet_telescoping_info_gain hε z₁ t).1
  have hPD : (causalGramSum ε₀ z₁ (t + 1)).PosDef :=
    (causal_burg_logDet_telescoping_info_gain hε z₁ (t + 1)).1
  have hSumSucc : causalGramSum ε₀ z₁ (t + 1) = causalGramSum ε₀ z₂ (t + 1) := by
    unfold causalGramSum
    congr 1
    refine Finset.sum_congr rfl fun τ hτ => ?_
    have hle : τ ≤ t := Nat.lt_succ_iff.mp (Finset.mem_range.mp hτ)
    rw [hprefix τ hle]
  have hSumPrior : causalGramSum ε₀ z₁ t = causalGramSum ε₀ z₂ t := by
    unfold causalGramSum
    congr 1
    refine Finset.sum_congr rfl fun τ hτ => ?_
    have hle : τ ≤ t := le_of_lt (Finset.mem_range.mp hτ)
    rw [hprefix τ hle]
  have hInvSucc : (causalGramSum ε₀ z₁ (t + 1))⁻¹ = (causalGramSum ε₀ z₂ (t + 1))⁻¹ := by
    rw [hSumSucc]
  have hInvPrior : (causalGramSum ε₀ z₁ t)⁻¹ = (causalGramSum ε₀ z₂ t)⁻¹ := by
    rw [hSumPrior]
  have hForce : causalBurgTangentForce ε₀ z₁ t = causalBurgTangentForce ε₀ z₂ t := by
    unfold causalBurgTangentForce
    rw [hprefix t le_rfl, hInvSucc]
  have hRec : (causalGramSum ε₀ z₁ (t + 1))⁻¹ = smUpdate (causalGramSum ε₀ z₁ t)⁻¹ (z₁ t) := by
    rw [causalGramSum_succ]
    exact (shermanMorrison_rankOne_inv hPD_prior (z₁ t)).2.2.1
  exact ⟨hPD, hSumSucc, hInvSucc, hForce, hInvPrior, hRec⟩

/-- **Theorem 2.4 — Unit-Sphere Tangential Retraction Chord Identity & Adiabatic Lipschitz Bound.**
For any unit vector `z` (`normSq z = 1`), any tangent vector `v` (`z ⬝ᵥ v = 0`), and any `η : ℝ`,
letting `z' := tangentRetract z v η = (1 / √(normSq (z + η • v))) • (z + η • v)`:
1. `normSq (z + η • v) = 1 + η² * normSq v` and `1 ≤ normSq (z + η • v)`;
2. `normSq z' = 1`;
3. `normSq (z' - z) = 2 * (1 - 1 / √(1 + η² * normSq v))`;
4. `normSq (z' - z) ≤ η² * normSq v`. -/
theorem sphere_retraction_chord_bound_and_unit
    {D : ℕ} (z v : Fin D → ℝ) (η : ℝ)
    (hz : normSq z = 1) (horth : dotProduct z v = 0) :
    let z' := tangentRetract z v η
    normSq (z + η • v) = 1 + η ^ 2 * normSq v ∧
    1 ≤ normSq (z + η • v) ∧
    normSq z' = 1 ∧
    normSq (z' - z) = 2 * (1 - 1 / Real.sqrt (1 + η ^ 2 * normSq v)) ∧
    normSq (z' - z) ≤ η ^ 2 * normSq v := by
  intro z'
  have hdot : dot z v = 0 := horth
  have hnorm : normSq (z + η • v) = 1 + η ^ 2 * normSq v := by
    rw [normSq_add, hz, dot_smul_right, hdot, normSq_smul]
    ring
  have hs_nn : 0 ≤ η ^ 2 * normSq v := mul_nonneg (sq_nonneg η) (normSq_nonneg v)
  have hge1 : 1 ≤ normSq (z + η • v) := by linarith
  have hpos : 0 < 1 + η ^ 2 * normSq v := by linarith
  set r : ℝ := Real.sqrt (1 + η ^ 2 * normSq v)
  have hr_ge1 : 1 ≤ r := by
    dsimp only [r]
    rw [Real.le_sqrt (by norm_num) (le_of_lt hpos)]
    linarith
  have hr_pos : 0 < r := by linarith
  have hr_ne : r ≠ 0 := ne_of_gt hr_pos
  have hr_sq : r ^ 2 = 1 + η ^ 2 * normSq v := Real.sq_sqrt (le_of_lt hpos)
  have hz'_eq : z' = (1 / r) • (z + η • v) := by
    dsimp only [z', tangentRetract, r]
    rw [hnorm]
  have hz'_unit : normSq z' = 1 := by
    rw [hz'_eq, normSq_smul, hnorm, ← hr_sq]
    field_simp [hr_ne]
  have hdot_z'z : dot z' z = 1 / r := by
    rw [hz'_eq, dot_smul_left, dot_add_left, dot_smul_left, dot_comm v z, hdot]
    change (1 / r) * (normSq z + η * 0) = 1 / r
    rw [hz]
    ring
  have hchord : normSq (z' - z) = 2 * (1 - 1 / r) := by
    rw [normSq_sub, hz'_unit, hz, hdot_z'z]
    ring
  have hbound : normSq (z' - z) ≤ η ^ 2 * normSq v := by
    rw [hchord]
    have hpoly : 0 ≤ (r - 1) ^ 2 * (r + 2) := mul_nonneg (sq_nonneg _) (by linarith)
    have hmul : 2 * (r - 1) ≤ r * (η ^ 2 * normSq v) := by
      have hs_eq : η ^ 2 * normSq v = r ^ 2 - 1 := by linarith
      rw [hs_eq]
      nlinarith
    have hdiv : 2 * (1 - 1 / r) = 2 * (r - 1) / r := by
      field_simp [hr_ne]
    rw [hdiv, div_le_iff₀ hr_pos]
    linarith
  exact ⟨hnorm, hge1, hz'_unit, hchord, hbound⟩

end Family2

/-! ## 3. Family 3 — Column Sign-Flip Instability, Adiabatic Stability & SU(2) Spine Bridge -/

section Family3

/-- **Theorem 3.1 — Exact Gram-Matrix Invariance Under Coordinate Column Sign Flips.**
For any ensemble `Z : Fin N → Fin D → ℝ` and any sign vector `s : Fin D → ℝ` with
`∀ m, (s m)² = 1`, flipping columns by `s` leaves `gramMatrix` identically unchanged. -/
theorem gram_invariant_under_column_sign_flip
    {N D : ℕ} (Z : Fin N → Fin D → ℝ) (s : Fin D → ℝ)
    (hs : ∀ m : Fin D, (s m) ^ 2 = 1) :
    gramMatrix (fun i => columnSignFlip s (Z i)) = gramMatrix Z := by
  ext i j
  simp only [gramMatrix, Matrix.of_apply, dot, columnSignFlip]
  refine Finset.sum_congr rfl fun m _ => ?_
  calc
    s m * Z i m * (s m * Z j m) = (s m) ^ 2 * (Z i m * Z j m) := by ring
    _ = Z i m * Z j m := by rw [hs m, one_mul]

/-- **Theorem 3.2 — Exact Frozen-Chart Alignment Flip Identity.**
For any readout/chart matrix `R₀ : Matrix (Fin D) (Fin D) ℝ` (in particular any orthogonal
Procrustes chart `R₀ᵀ * R₀ = 1`), any vectors `z, h : Fin D → ℝ`, and any sign vector `s`
(`∀ m, s m = 1 ∨ s m = -1`):
1. `(R₀ *ᵥ columnSignFlip s z) ⬝ᵥ h =`
   `(R₀ *ᵥ z) ⬝ᵥ h - 2 * ∑ m : Fin D, if s m = -1 then z m * (R₀ᵀ *ᵥ h) m else 0`;
2. For the global flip `s = fun _ => -1`, `(R₀ *ᵥ columnSignFlip s z) ⬝ᵥ h = - ((R₀ *ᵥ z) ⬝ᵥ h)`. -/
theorem frozen_chart_alignment_flip_identity
    {D : ℕ} (R₀ : Matrix (Fin D) (Fin D) ℝ) (z h : Fin D → ℝ) (s : Fin D → ℝ)
    (hs : ∀ m : Fin D, s m = 1 ∨ s m = -1) :
    (dotProduct (R₀.mulVec (columnSignFlip s z)) h =
      dotProduct (R₀.mulVec z) h -
        2 * ∑ m : Fin D, if s m = -1 then z m * (R₀ᵀ.mulVec h) m else 0) ∧
    (s = (fun _ => (-1 : ℝ)) →
      dotProduct (R₀.mulVec (columnSignFlip s z)) h = - dotProduct (R₀.mulVec z) h) := by
  have hMain :
      dotProduct (R₀.mulVec (columnSignFlip s z)) h =
        dotProduct (R₀.mulVec z) h -
          2 * ∑ m : Fin D, if s m = -1 then z m * (R₀ᵀ.mulVec h) m else 0 := by
    rw [dotProduct_mulVec_eq, dotProduct_mulVec_eq]
    simp only [dotProduct, columnSignFlip, Finset.mul_sum]
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun m _ => ?_
    rcases hs m with h1 | hm1
    · rw [h1]
      have hne : (1 : ℝ) ≠ -1 := by norm_num
      simp [hne]
    · rw [hm1]
      simp
      ring
  have hGlob : s = (fun _ => (-1 : ℝ)) →
      dotProduct (R₀.mulVec (columnSignFlip s z)) h = - dotProduct (R₀.mulVec z) h := by
    intro hglob
    have hflip : columnSignFlip s z = -z := by
      funext m
      simp [columnSignFlip, hglob]
    rw [hflip, Matrix.mulVec_neg, neg_dotProduct]
  exact ⟨hMain, hGlob⟩

/-- **Theorem 3.3 — Single-Step Adiabatic Frozen-Chart Stability.**
For any orthogonal frozen chart `R₀ : Matrix (Fin D) (Fin D) ℝ` (`R₀ᵀ * R₀ = 1`) and any
vectors `z, z', h : Fin D → ℝ`:
1. `normSq (R₀ *ᵥ z' - R₀ *ᵥ z) = normSq (z' - z)`;
2. `|(R₀ *ᵥ z') ⬝ᵥ h - (R₀ *ᵥ z) ⬝ᵥ h|² ≤ normSq (z' - z) * normSq h`;
3. For any unit `z` (`normSq z = 1`), tangent `v` (`z ⬝ᵥ v = 0`), and step size `η : ℝ`,
   `|(R₀ *ᵥ tangentRetract z v η) ⬝ᵥ h - (R₀ *ᵥ z) ⬝ᵥ h|² ≤ η² * normSq v * normSq h`. -/
theorem adiabatic_frozen_chart_stability
    {D : ℕ} {R₀ : Matrix (Fin D) (Fin D) ℝ} (hR₀ : R₀ᵀ * R₀ = 1)
    (z z' h : Fin D → ℝ) :
    normSq (R₀.mulVec z' - R₀.mulVec z) = normSq (z' - z) ∧
    (|dotProduct (R₀.mulVec z') h - dotProduct (R₀.mulVec z) h|) ^ 2 ≤
      normSq (z' - z) * normSq h ∧
    (∀ (v : Fin D → ℝ) (η : ℝ),
      normSq z = 1 → dotProduct z v = 0 →
      (|dotProduct (R₀.mulVec (tangentRetract z v η)) h -
        dotProduct (R₀.mulVec z) h|) ^ 2 ≤
        η ^ 2 * normSq v * normSq h) := by
  have hIso : ∀ u : Fin D → ℝ, normSq (R₀.mulVec u) = normSq u := by
    intro u
    change dotProduct (R₀.mulVec u) (R₀.mulVec u) = dotProduct u u
    rw [dotProduct_mulVec_eq, Matrix.mulVec_mulVec, hR₀, Matrix.one_mulVec]
  have hDisp : ∀ a b : Fin D → ℝ, normSq (R₀.mulVec b - R₀.mulVec a) = normSq (b - a) := by
    intro a b
    rw [← Matrix.mulVec_sub, hIso]
  have hDrift : ∀ a b : Fin D → ℝ,
      (|dotProduct (R₀.mulVec b) h - dotProduct (R₀.mulVec a) h|) ^ 2 ≤
        normSq (b - a) * normSq h := by
    intro a b
    rw [sq_abs, ← sub_dotProduct]
    change (dot (R₀.mulVec b - R₀.mulVec a) h) ^ 2 ≤ normSq (b - a) * normSq h
    have hcs : (dot (R₀.mulVec b - R₀.mulVec a) h) ^ 2 ≤
        normSq (R₀.mulVec b - R₀.mulVec a) * normSq h :=
      dot_sq_le_normSq_mul_normSq _ _
    rw [hDisp a b] at hcs
    exact hcs
  refine ⟨hDisp z z', hDrift z z', fun v η hz horth => ?_⟩
  have hstep := (sphere_retraction_chord_bound_and_unit z v η hz horth).2.2.2.2
  have hd := hDrift z (tangentRetract z v η)
  exact le_trans hd (mul_le_mul_of_nonneg_right hstep (normSq_nonneg h))

/-- **Theorem 3.4 — Multi-Step Adiabatic Frozen-Chart Drift Bound.**
For any orthogonal frozen chart `R₀` (`R₀ᵀ * R₀ = 1`), any trajectory `z : ℕ → Fin D → ℝ`,
and step-length bounds `∀ k < K, √(normSq (z (k + 1) - z k)) ≤ δ k`:
  `√(normSq (R₀ *ᵥ z K - R₀ *ᵥ z 0)) ≤ ∑ k ∈ Finset.range K, δ k`. -/
theorem adiabatic_multistep_frozen_chart_drift
    {D : ℕ} {R₀ : Matrix (Fin D) (Fin D) ℝ} (hR₀ : R₀ᵀ * R₀ = 1)
    (z : ℕ → Fin D → ℝ) (δ : ℕ → ℝ) (K : ℕ)
    (hstep : ∀ k : ℕ, k < K → Real.sqrt (normSq (z (k + 1) - z k)) ≤ δ k) :
    Real.sqrt (normSq (R₀.mulVec (z K) - R₀.mulVec (z 0))) ≤
      ∑ k ∈ Finset.range K, δ k := by
  have hDisp : normSq (R₀.mulVec (z K) - R₀.mulVec (z 0)) = normSq (z K - z 0) :=
    (adiabatic_frozen_chart_stability hR₀ (z 0) (z K) 0).1
  rw [hDisp]
  clear hDisp
  induction K with
  | zero =>
    simp [(normSq_eq_zero_iff (0 : Fin D → ℝ)).mpr rfl]
  | succ m ih =>
    have hih : Real.sqrt (normSq (z m - z 0)) ≤ ∑ k ∈ Finset.range m, δ k :=
      ih (fun k hk => hstep k (Nat.lt_succ_of_lt hk))
    have hsplit : z (m + 1) - z 0 = (z (m + 1) - z m) + (z m - z 0) := by abel
    have htri := sqrt_normSq_add_le (z (m + 1) - z m) (z m - z 0)
    rw [← hsplit] at htri
    have hm : Real.sqrt (normSq (z (m + 1) - z m)) ≤ δ m := hstep m (Nat.lt_succ_self m)
    rw [Finset.sum_range_succ]
    linarith

/-- **Theorem 3.5 — Spine-Rooted `SU(2)` Causal Burg / Huber-Resolvent Constrained Gradient &
`SpineSU2.su2Flow` Bridge (`root := .rooted`).**
For row-`i₀`-symmetric `K : Coupling (Fin N)`, unit quaternions `q : Fin N → ℍ` (`∀ i, ‖q i‖ = 1`),
scalars `α, ε : ℝ`, and a fixed positive-definite precision matrix
`P : Matrix (Fin 4) (Fin 4) ℝ` (`hP : P.PosDef`), define the sitewise frozen-precision quadratic
Burg surrogate energy on `ℍ`:
  `f x := -(1/2) frobInner (Matrix.of (Spine.Kr K)) (innerGram (Function.update q i₀ x))`
        `- ((α * ε) / 2) inner ℝ x (quatMatApply P x)`.
Then:
1. `HasGradientAt f g (q i₀)` with ambient gradient
   `g := -(∑ j, Spine.Kr K i₀ j • q j) - (α * ε) • quatMatApply P (q i₀)`;
2. Non-vacuous existence of the constrained spherical gradient on `S³ ⊂ ℍ`:
   `InnerProductSpace.IsConstrainedGradientFor f (q i₀) (InnerProductSpace.projTangent (q i₀) g)`;
3. For every `t : ℍ` satisfying `IsConstrainedGradientFor f (q i₀) t`:
   - `-t = coupledLoheDescentField (Spine.Kr K) q i₀`
     `+ InnerProductSpace.projTangent (q i₀) ((α * ε) • quatMatApply P (q i₀))`;
   - `-t = -coupledLoheGradRHS (Spine.Kr K) q i₀`
     `- loheRHS (q i₀) ((α * ε) • quatMatApply P (q i₀))`;
   - Mapped via `Quaternion.toMatrixℂ (2 • (-t))` into `M₂(ℂ)` (matching `SpineSU2.su2Flow`):
     `Quaternion.toMatrixℂ (2 • (-t)) = SpineSU2.su2Flow K (SpineSU2.ofQuat q hq 1) i₀`
     `+ Quaternion.toMatrixℂ (2 • InnerProductSpace.projTangent (q i₀)`
       `((α * ε) • quatMatApply P (q i₀)))`;
   - When `P = (G + ε • 1)⁻¹` for `G.PosSemidef` and `0 < ε`, the same matrix equals
     `SpineSU2.su2Flow K (SpineSU2.ofQuat q hq 1) i₀`
     `+ Quaternion.toMatrixℂ (2 • loheRHS (q i₀) (α • quatMatApply (G * P) (q i₀)))`. -/
theorem causal_burg_quat_flow_eq_loheRHS_add_burg
    {N : ℕ} (K : Coupling (Fin N)) (α ε : ℝ)
    {P : Matrix (Fin 4) (Fin 4) ℝ} (hP : P.PosDef)
    (q : Fin N → ℍ) (hq : ∀ i : Fin N, ‖q i‖ = 1)
    (i₀ : Fin N) (hK : ∀ j : Fin N, K i₀ j = K j i₀) :
    let f : ℍ → ℝ :=
      fun x =>
        -(1 / 2 : ℝ) *
            frobInner (Matrix.of (Spine.Kr K)) (innerGram (Function.update q i₀ x)) -
          ((α * ε) / 2) * inner ℝ x (quatMatApply P x)
    let g : ℍ :=
      -(∑ j : Fin N, Spine.Kr K i₀ j • q j) - (α * ε) • quatMatApply P (q i₀)
    HasGradientAt f g (q i₀) ∧
    InnerProductSpace.IsConstrainedGradientFor f (q i₀)
      (InnerProductSpace.projTangent (q i₀) g) ∧
    (∀ t : ℍ, InnerProductSpace.IsConstrainedGradientFor f (q i₀) t →
      -t = coupledLoheDescentField (Spine.Kr K) q i₀ +
            InnerProductSpace.projTangent (q i₀) ((α * ε) • quatMatApply P (q i₀)) ∧
      -t = -coupledLoheGradRHS (Spine.Kr K) q i₀ -
            loheRHS (q i₀) ((α * ε) • quatMatApply P (q i₀)) ∧
      Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
        SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) i₀ +
          Quaternion.toMatrixℂ ((2 : ℝ) •
            InnerProductSpace.projTangent (q i₀) ((α * ε) • quatMatApply P (q i₀))) ∧
      (∀ G : Matrix (Fin 4) (Fin 4) ℝ, G.PosSemidef → 0 < ε → P = (G + ε • 1)⁻¹ →
        Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
          SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) i₀ +
            Quaternion.toMatrixℂ ((2 : ℝ) •
              loheRHS (q i₀) (α • quatMatApply (G * P) (q i₀))))) := by
  intro f g
  have hPT : Pᵀ = P := posDef_transpose_eq hP
  -- Part 1: coupling gradient reused from `nematicLohe_quat_descent_eq_loheRHS_sub_nematic` (γ = 0)
  have hCouplingGrad :
      HasGradientAt
        (fun x : ℍ => -(1 / 2 : ℝ) *
          frobInner (Matrix.of (Spine.Kr K)) (innerGram (Function.update q i₀ x)))
        (-(∑ j : Fin N, Spine.Kr K i₀ j • q j)) (q i₀) := by
    have h0 := (nematicLohe_quat_descent_eq_loheRHS_sub_nematic K 0 q hq i₀ hK).1
    have hfun :
        (fun x : ℍ => innerNematicLoheEnergy (Matrix.of (Spine.Kr K)) 0 (Function.update q i₀ x)) =
        (fun x : ℍ => -(1 / 2 : ℝ) *
          frobInner (Matrix.of (Spine.Kr K)) (innerGram (Function.update q i₀ x))) := by
      funext x
      simp [innerNematicLoheEnergy, matrixNematicLoheEnergy]
    rw [hfun, zero_smul, add_zero] at h0
    exact h0
  -- Part 2: quadratic causal Burg potential gradient using symmetry of `P`
  have hBurgGrad :
      HasGradientAt
        (fun x : ℍ => ((α * ε) / 2) * inner ℝ x (quatMatApply P x))
        ((α * ε) • quatMatApply P (q i₀)) (q i₀) := by
    rw [hasGradientAt_iff_hasFDerivAt]
    obtain ⟨L, hL⟩ := quatMatApply_linearMap P
    have hfunL : (fun x : ℍ => inner ℝ x (quatMatApply P x)) = fun x => inner ℝ x (L x) := by
      funext x; rw [hL x]
    have hd_quad :
        HasFDerivAt (fun x : ℍ => inner ℝ x (quatMatApply P x))
          (InnerProductSpace.toDual ℝ ℍ ((2 : ℝ) • quatMatApply P (q i₀))) (q i₀) := by
      rw [hfunL]
      have h1 := (hasFDerivAt_id (q i₀)).inner ℝ (L.hasFDerivAt (x := q i₀))
      refine h1.congr_fderiv ?_
      ext v
      simp only [ContinuousLinearMap.comp_apply, InnerProductSpace.toDual_apply_apply,
        real_inner_smul_left, fderivInnerCLM_apply, ContinuousLinearMap.prod_apply,
        ContinuousLinearMap.id_apply, id_eq]
      rw [hL v, hL (q i₀), quatMatApply_isSymmetric hPT (q i₀) v,
        real_inner_comm v (quatMatApply P (q i₀))]
      ring
    convert hd_quad.const_mul ((α * ε) / 2) using 1
    ext v
    simp only [ContinuousLinearMap.smul_apply, InnerProductSpace.toDual_apply_apply,
      real_inner_smul_left, smul_eq_mul]
    ring
  -- Combine gradients
  have hGrad : HasGradientAt f g (q i₀) := by
    rw [hasGradientAt_iff_hasFDerivAt]
    have h1 := (hasGradientAt_iff_hasFDerivAt.mp hCouplingGrad).sub
      (hasGradientAt_iff_hasFDerivAt.mp hBurgGrad)
    convert h1 using 1
    ext v
    simp [g]
  have hProjGrad :=
    InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere (hq i₀) hGrad
  refine ⟨hGrad, hProjGrad, fun t ht => ?_⟩
  have ht_eq : t = InnerProductSpace.projTangent (q i₀) g :=
    isConstrainedGradientFor_unique ht hProjGrad
  have hzz : inner ℝ (q i₀) (q i₀) = 1 := by
    rw [real_inner_self_eq_norm_sq, hq i₀]; norm_num
  have h1 :
      -t = coupledLoheDescentField (Spine.Kr K) q i₀ +
            InnerProductSpace.projTangent (q i₀) ((α * ε) • quatMatApply P (q i₀)) := by
    rw [ht_eq]
    have hexpand :
        -InnerProductSpace.projTangent (q i₀) g =
          tangentProj (q i₀) (∑ j : Fin N, Spine.Kr K i₀ j • q j) +
            InnerProductSpace.projTangent (q i₀) ((α * ε) • quatMatApply P (q i₀)) := by
      rw [tangentProj_eq_projTangent]
      unfold InnerProductSpace.projTangent
      simp only [g, inner_sub_right, inner_neg_right, neg_smul, sub_smul]
      abel
    rw [hexpand]
    unfold coupledLoheDescentField coupledLoheGradField loheVelocity
    simp
  have h2 :
      -t = -coupledLoheGradRHS (Spine.Kr K) q i₀ -
            loheRHS (q i₀) ((α * ε) • quatMatApply P (q i₀)) := by
    rw [h1, coupledLoheGradRHS_eq_coupledLoheGradField (Spine.Kr K) q i₀ hzz,
      loheRHS_eq_neg_tangentProj hzz, tangentProj_eq_projTangent]
    unfold coupledLoheDescentField
    abel
  have h3 :
      Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
        SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) i₀ +
          Quaternion.toMatrixℂ ((2 : ℝ) •
            InnerProductSpace.projTangent (q i₀) ((α * ε) • quatMatApply P (q i₀))) := by
    have hsplit : -t = -coupledLoheGradRHS (Spine.Kr K) q i₀ +
        InnerProductSpace.projTangent (q i₀) ((α * ε) • quatMatApply P (q i₀)) := by
      rw [h1, coupledLoheGradRHS_eq_coupledLoheGradField (Spine.Kr K) q i₀ hzz]
      rfl
    rw [hsplit, smul_add, map_add, su2Flow_ofQuat_unit_eq_coupledLoheRHS K i₀ hK q hq]
    congr 2
    rw [smul_neg, neg_smul]
  have h4 :
      ∀ G : Matrix (Fin 4) (Fin 4) ℝ, G.PosSemidef → 0 < ε → P = (G + ε • 1)⁻¹ →
        Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
          SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) i₀ +
            Quaternion.toMatrixℂ ((2 : ℝ) •
              loheRHS (q i₀) (α • quatMatApply (G * P) (q i₀))) := by
    intro G hG hε hPG
    rw [h3]
    congr 3
    have hDet : IsUnit (G + ε • (1 : Matrix (Fin 4) (Fin 4) ℝ)).det := by
      have hPD : (G + ε • (1 : Matrix (Fin 4) (Fin 4) ℝ)).PosDef := by
        rw [add_comm]
        exact (Matrix.PosDef.one.smul hε).add_posSemidef hG
      exact isUnit_iff_ne_zero.mpr (ne_of_gt hPD.det_pos)
    have hGP : G * P + ε • P = 1 := by
      have hMul : (G + ε • (1 : Matrix (Fin 4) (Fin 4) ℝ)) * P = 1 := by
        rw [hPG]
        exact Matrix.mul_nonsing_inv _ hDet
      calc
        G * P + ε • P = G * P + (ε • (1 : Matrix (Fin 4) (Fin 4) ℝ)) * P := by
          rw [Matrix.smul_mul, Matrix.one_mul]
        _ = (G + ε • (1 : Matrix (Fin 4) (Fin 4) ℝ)) * P := (Matrix.add_mul _ _ _).symm
        _ = 1 := hMul
    have hSumQuat : quatMatApply (G * P) (q i₀) + ε • quatMatApply P (q i₀) = q i₀ := by
      rw [← quatMatApply_smul, ← quatMatApply_add, hGP, quatMatApply_one]
    have hEqVec : (α * ε) • quatMatApply P (q i₀) =
        α • q i₀ - α • quatMatApply (G * P) (q i₀) := by
      have hmul := congrArg (fun u : ℍ => α • u) hSumQuat
      simp only [smul_add, smul_smul] at hmul
      exact eq_sub_of_add_eq' hmul
    rw [loheRHS_eq_neg_tangentProj hzz, tangentProj_eq_projTangent, hEqVec]
    unfold InnerProductSpace.projTangent
    simp only [inner_sub_right, real_inner_smul_right, hzz, mul_one, sub_smul]
    abel
  exact ⟨h1, h2, h3, h4⟩

end Family3

/-! ## 4. Family 4 — Concrete Finite-Matrix Non-Vacuity Witnesses -/

section Family4

/-- **Theorem 4.1 — Concrete `D = 2` Sherman–Morrison, Determinant Lemma & Log-Det Witness.**
For `ε₀ = 1/2` and the sequence with unit initial vectors `z 0 = ![1, 0]`, `z 1 = ![3/5, 4/5]`
and zero tail `z (k + 2) = 0`:
1. `S₁ = causalGramSum (1/2) z 1 = !![3/2, 0; 0, 1/2]`, `det S₁ = 3/4 = det S₀ * 3`,
   `S₁⁻¹ = smUpdate (causalGramSum (1/2) z 0)⁻¹ (z 0) = !![2/3, 0; 0, 2]`;
2. `S₂ = causalGramSum (1/2) z 2 = !![93/50, 12/25; 12/25, 57/50]`,
   `det S₂ = 189/100 = det S₁ * (63/25)`,
   `S₂⁻¹ = smUpdate S₁⁻¹ (z 1) = !![38/63, -16/63; -16/63, 62/63]`;
3. Exact innovation factors `1 + z 0 ⬝ᵥ S₀⁻¹ *ᵥ z 0 = 3`,
   `1 + z 1 ⬝ᵥ S₁⁻¹ *ᵥ z 1 = 63/25`, explicit `matrix_determinant_lemma_rankOne` factorizations,
   `shermanMorrison_apply_vec` scaling `25/63`, and `causal_burg_logDet_telescoping_info_gain`:
   `Real.log (189 / 100) - 2 * Real.log (1 / 2) = Real.log 3 + Real.log (63 / 25)` with
   `0 < Real.log 3` and `0 < Real.log (63 / 25)`. -/
theorem witness_shermanMorrison_and_detLemma_fin2 :
    let ε₀ : ℝ := 1 / 2
    let z : ℕ → Fin 2 → ℝ := fun
      | 0 => ![1, 0]
      | 1 => ![3 / 5, 4 / 5]
      | _ + 2 => 0
    let S₀ := causalGramSum ε₀ z 0
    let S₁ := causalGramSum ε₀ z 1
    let S₂ := causalGramSum ε₀ z 2
    S₁ = !![(3 : ℝ) / 2, 0; 0, 1 / 2] ∧
    Matrix.det S₁ = 3 / 4 ∧
    Matrix.det S₁ = Matrix.det S₀ * 3 ∧
    S₁⁻¹ = !![(2 : ℝ) / 3, 0; 0, 2] ∧
    S₁⁻¹ = smUpdate S₀⁻¹ (z 0) ∧
    S₂ = !![(93 : ℝ) / 50, 12 / 25; 12 / 25, 57 / 50] ∧
    Matrix.det S₂ = 189 / 100 ∧
    Matrix.det S₂ = Matrix.det S₁ * (63 / 25) ∧
    S₂⁻¹ = !![(38 : ℝ) / 63, -(16 : ℝ) / 63; -(16 : ℝ) / 63, 62 / 63] ∧
    S₂⁻¹ = smUpdate S₁⁻¹ (z 1) ∧
    1 + dotProduct (z 0) (S₀⁻¹.mulVec (z 0)) = 3 ∧
    1 + dotProduct (z 1) (S₁⁻¹.mulVec (z 1)) = 63 / 25 ∧
    S₂⁻¹.mulVec (z 1) = (25 / 63 : ℝ) • (S₁⁻¹.mulVec (z 1)) ∧
    Real.log (Matrix.det S₂) - (2 : ℝ) * Real.log ε₀ =
      Real.log 3 + Real.log (63 / 25) ∧
    0 < Real.log 3 ∧
    0 < Real.log (63 / 25) := by
  intro ε₀ z S₀ S₁ S₂
  have hε : 0 < ε₀ := by norm_num [ε₀]
  have hS₀_pd : S₀.PosDef := (causal_burg_logDet_telescoping_info_gain hε z 0).1
  have hS₁_pd : S₁.PosDef := (causal_burg_logDet_telescoping_info_gain hε z 1).1
  have hS₂_pd : S₂.PosDef := (causal_burg_logDet_telescoping_info_gain hε z 2).1
  have hS₀_eq : S₀ = !![(1 : ℝ) / 2, 0; 0, 1 / 2] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [S₀, causalGramSum, ε₀]
  have hS₁_eq : S₁ = !![(3 : ℝ) / 2, 0; 0, 1 / 2] := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [S₁, causalGramSum, z, ε₀]
    norm_num
  have hS₂_eq : S₂ = !![(93 : ℝ) / 50, 12 / 25; 12 / 25, 57 / 50] := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      (simp [S₂, causalGramSum, Finset.sum_range_succ, z, ε₀]; norm_num)
  have hdet₁ : Matrix.det S₁ = 3 / 4 := by
    rw [hS₁_eq, Matrix.det_fin_two]; norm_num
  have hdet₂ : Matrix.det S₂ = 189 / 100 := by
    rw [hS₂_eq, Matrix.det_fin_two]; norm_num
  have hP₀ : S₀⁻¹ = !![(2 : ℝ), 0; 0, 2] := by
    have hmul : S₀ * !![(2 : ℝ), 0; 0, 2] = 1 := by
      rw [hS₀_eq]; ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply]
    have hdet0 : IsUnit S₀.det := isUnit_iff_ne_zero.mpr (ne_of_gt hS₀_pd.det_pos)
    calc
      S₀⁻¹ = S₀⁻¹ * (S₀ * !![(2 : ℝ), 0; 0, 2]) := by rw [hmul, Matrix.mul_one]
      _ = (S₀⁻¹ * S₀) * !![(2 : ℝ), 0; 0, 2] := by rw [Matrix.mul_assoc]
      _ = !![(2 : ℝ), 0; 0, 2] := by rw [Matrix.nonsing_inv_mul _ hdet0, Matrix.one_mul]
  have hP₁ : S₁⁻¹ = !![(2 : ℝ) / 3, 0; 0, 2] := by
    have hmul : S₁ * !![(2 : ℝ) / 3, 0; 0, 2] = 1 := by
      rw [hS₁_eq]; ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply]
    have hdet1 : IsUnit S₁.det := isUnit_iff_ne_zero.mpr (ne_of_gt hS₁_pd.det_pos)
    calc
      S₁⁻¹ = S₁⁻¹ * (S₁ * !![(2 : ℝ) / 3, 0; 0, 2]) := by rw [hmul, Matrix.mul_one]
      _ = (S₁⁻¹ * S₁) * !![(2 : ℝ) / 3, 0; 0, 2] := by rw [Matrix.mul_assoc]
      _ = !![(2 : ℝ) / 3, 0; 0, 2] := by rw [Matrix.nonsing_inv_mul _ hdet1, Matrix.one_mul]
  have hP₂ : S₂⁻¹ = !![(38 : ℝ) / 63, -(16 : ℝ) / 63; -(16 : ℝ) / 63, 62 / 63] := by
    have hmul : S₂ * !![(38 : ℝ) / 63, -(16 : ℝ) / 63; -(16 : ℝ) / 63, 62 / 63] = 1 := by
      rw [hS₂_eq]; ext i j; fin_cases i <;> fin_cases j <;>
        simp [Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num
    have hdet2 : IsUnit S₂.det := isUnit_iff_ne_zero.mpr (ne_of_gt hS₂_pd.det_pos)
    calc
      S₂⁻¹ = S₂⁻¹ * (S₂ * !![(38 : ℝ) / 63, -(16 : ℝ) / 63; -(16 : ℝ) / 63, 62 / 63]) := by
        rw [hmul, Matrix.mul_one]
      _ = (S₂⁻¹ * S₂) * !![(38 : ℝ) / 63, -(16 : ℝ) / 63; -(16 : ℝ) / 63, 62 / 63] := by
        rw [Matrix.mul_assoc]
      _ = !![(38 : ℝ) / 63, -(16 : ℝ) / 63; -(16 : ℝ) / 63, 62 / 63] := by
        rw [Matrix.nonsing_inv_mul _ hdet2, Matrix.one_mul]
  have hSM₁ : S₁⁻¹ = smUpdate S₀⁻¹ (z 0) := by
    have hrec : S₁ = S₀ + Matrix.vecMulVec (z 0) (z 0) := causalGramSum_succ ε₀ z 0
    rw [hrec]
    exact (shermanMorrison_rankOne_inv hS₀_pd (z 0)).2.2.1
  have hSM₂ : S₂⁻¹ = smUpdate S₁⁻¹ (z 1) := by
    have hrec : S₂ = S₁ + Matrix.vecMulVec (z 1) (z 1) := causalGramSum_succ ε₀ z 1
    rw [hrec]
    exact (shermanMorrison_rankOne_inv hS₁_pd (z 1)).2.2.1
  have hd₀ : 1 + dotProduct (z 0) (S₀⁻¹.mulVec (z 0)) = 3 := by
    rw [hP₀]
    simp [dotProduct, Matrix.mulVec, Fin.sum_univ_two, z]
    norm_num
  have hd₁ : 1 + dotProduct (z 1) (S₁⁻¹.mulVec (z 1)) = 63 / 25 := by
    rw [hP₁]
    simp [dotProduct, Matrix.mulVec, Fin.sum_univ_two, z]
    norm_num
  have hApply₁ : S₂⁻¹.mulVec (z 1) = (25 / 63 : ℝ) • (S₁⁻¹.mulVec (z 1)) := by
    rw [hSM₂, shermanMorrison_apply_vec hS₁_pd (z 1), hd₁]
    norm_num
  have hTele : Real.log (Matrix.det S₂) - (2 : ℝ) * Real.log ε₀ =
      Real.log 3 + Real.log (63 / 25) := by
    have ht := (causal_burg_logDet_telescoping_info_gain hε z 2).2.2.1
    simp only [Nat.cast_ofNat, Finset.sum_range_succ, Finset.sum_range_zero, zero_add] at ht
    change Real.log (Matrix.det S₂) - 2 * Real.log ε₀ =
      Real.log (1 + dotProduct (z 0) (S₀⁻¹.mulVec (z 0))) +
        Real.log (1 + dotProduct (z 1) (S₁⁻¹.mulVec (z 1))) at ht
    rw [ht, hd₀, hd₁]
  have hdet₁_fac : Matrix.det S₁ = Matrix.det S₀ * 3 := by
    have hrec : S₁ = S₀ + Matrix.vecMulVec (z 0) (z 0) := causalGramSum_succ ε₀ z 0
    rw [hrec, matrix_determinant_lemma_rankOne hS₀_pd (z 0), hd₀]
  have hdet₂_fac : Matrix.det S₂ = Matrix.det S₁ * (63 / 25) := by
    have hrec : S₂ = S₁ + Matrix.vecMulVec (z 1) (z 1) := causalGramSum_succ ε₀ z 1
    rw [hrec, matrix_determinant_lemma_rankOne hS₁_pd (z 1), hd₁]
  have hlog3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hlog63 : 0 < Real.log (63 / 25) := Real.log_pos (by norm_num)
  exact ⟨hS₁_eq, hdet₁, hdet₁_fac, hP₁, hSM₁, hS₂_eq, hdet₂, hdet₂_fac, hP₂, hSM₂, hd₀, hd₁,
    hApply₁, hTele, hlog3, hlog63⟩

/-- **Theorem 4.2 — Concrete Huber-Nematic Spectral Signal/Noise Separation Witness.**
Evaluates `huberFilter ε lam = lam / (lam + ε)` at `lam ∈ {0, 2, 30}` for small ridge
`ε = 1/2` vs. large ridge `ε = 20`:
- At `ε = 1/2`: `h(0) = 0`, `h(2) = 4/5 > 3/4`, `h(30) = 60/61`,
  and ratio `h(30) / h(2) = 75/61 < 2`;
- At `ε = 20`: `h(0) = 0`, `h(2) = 1/11 < 1/10`, `h(30) = 3/5 > 1/2`,
  and ratio `h(30) / h(2) = 33/5 > 6`.
(Informal remark, not formalized here: illustrates why a larger ridge `ε` selectively damps a
dominant `lam = 30` cone mode while protecting a `lam = 2` key mode.) -/
theorem witness_huberNematic_signal_noise_separation :
    huberFilter (1 / 2) 0 = 0 ∧
    huberFilter (1 / 2) 2 = 4 / 5 ∧
    (3 : ℝ) / 4 < huberFilter (1 / 2) 2 ∧
    huberFilter (1 / 2) 30 = 60 / 61 ∧
    huberFilter (1 / 2) 30 / huberFilter (1 / 2) 2 = 75 / 61 ∧
    huberFilter (1 / 2) 30 / huberFilter (1 / 2) 2 < 2 ∧
    huberFilter 20 0 = 0 ∧
    huberFilter 20 2 = 1 / 11 ∧
    huberFilter 20 2 < 1 / 10 ∧
    huberFilter 20 30 = 3 / 5 ∧
    (1 : ℝ) / 2 < huberFilter 20 30 ∧
    huberFilter 20 30 / huberFilter 20 2 = 33 / 5 ∧
    6 < huberFilter 20 30 / huberFilter 20 2 := by
  unfold huberFilter
  norm_num

/-- **Theorem 4.3 — Concrete `D = 2` Witness: Column Sign-Flip Inversion vs. Adiabatic Stability.**
With frozen orthogonal chart `R₀ = 1`, `z = ![1, 0]`, `h = ![1, 0]`, tangent `v = ![0, 1]`,
ensemble `Z = ![z, v]`, mode-0 sign flip `s = ![-1, 1]`, and step size `η = 1/10`:
1. `gramMatrix (fun i => columnSignFlip s (Z i)) = gramMatrix Z` (intrinsic Gram unchanged);
2. Baseline alignment `(R₀ *ᵥ z) ⬝ᵥ h = 1`, while mode-0 flip inverts it to `-1`;
3. Adiabatic retracted step `z' := tangentRetract z v (1/10)` preserves `normSq z' = 1`, keeps
   exact alignment `(R₀ *ᵥ z') ⬝ᵥ h = 10 / √101 > 9/10`, and satisfies `normSq (z' - z) ≤ 1/100`. -/
theorem witness_gauge_flip_vs_adiabatic_fin2 :
    let R₀ : Matrix (Fin 2) (Fin 2) ℝ := 1
    let z : Fin 2 → ℝ := ![1, 0]
    let h : Fin 2 → ℝ := ![1, 0]
    let v : Fin 2 → ℝ := ![0, 1]
    let Z : Fin 2 → Fin 2 → ℝ := ![z, v]
    let s : Fin 2 → ℝ := ![-1, 1]
    let z' : Fin 2 → ℝ := tangentRetract z v (1 / 10)
    gramMatrix (fun i => columnSignFlip s (Z i)) = gramMatrix Z ∧
    dotProduct (R₀.mulVec z) h = 1 ∧
    dotProduct (R₀.mulVec (columnSignFlip s z)) h = -1 ∧
    normSq z' = 1 ∧
    dotProduct (R₀.mulVec z') h = 10 / Real.sqrt 101 ∧
    (9 : ℝ) / 10 < dotProduct (R₀.mulVec z') h ∧
    normSq (z' - z) ≤ 1 / 100 := by
  intro R₀ z h v Z s z'
  have hs_sq : ∀ m : Fin 2, (s m) ^ 2 = 1 := by
    intro m; fin_cases m <;> simp [s]
  have hGram : gramMatrix (fun i => columnSignFlip s (Z i)) = gramMatrix Z :=
    gram_invariant_under_column_sign_flip Z s hs_sq
  have hBase : dotProduct (R₀.mulVec z) h = 1 := by
    simp [R₀, dotProduct, Fin.sum_univ_two, z, h]
  have hFlip : dotProduct (R₀.mulVec (columnSignFlip s z)) h = -1 := by
    simp [R₀, dotProduct, columnSignFlip, Fin.sum_univ_two, s, z, h]
  have hz : normSq z = 1 := by
    simp [normSq, dot, Fin.sum_univ_two, z]
  have horth : dotProduct z v = 0 := by
    simp [dotProduct, Fin.sum_univ_two, z, v]
  have hv : normSq v = 1 := by
    simp [normSq, dot, Fin.sum_univ_two, v]
  have hRet := sphere_retraction_chord_bound_and_unit z v (1 / 10) hz horth
  have hUnit : normSq z' = 1 := hRet.2.2.1
  have hChord : normSq (z' - z) ≤ 1 / 100 := by
    have hb := hRet.2.2.2.2
    rw [hv] at hb
    linarith
  have hNormStep : normSq (z + (1 / 10 : ℝ) • v) = 101 / 100 := by
    rw [hRet.1, hv]
    norm_num
  have hAlign : dotProduct (R₀.mulVec z') h = 10 / Real.sqrt 101 := by
    have hsqrt : Real.sqrt (101 / 100 : ℝ) = Real.sqrt 101 / 10 := by
      rw [Real.sqrt_div (by norm_num : (0 : ℝ) ≤ 101)]
      have h100 : Real.sqrt 100 = 10 := by
        rw [show (100 : ℝ) = 10 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
      rw [h100]
    simp only [R₀, Matrix.one_mulVec, dotProduct, Fin.sum_univ_two, h,
      Matrix.cons_val_zero, Matrix.cons_val_one]
    dsimp only [z', tangentRetract]
    rw [hNormStep, hsqrt]
    simp only [Pi.smul_apply, Pi.add_apply, smul_eq_mul, z, v, Matrix.cons_val_zero,
      Matrix.cons_val_one]
    have h101_ne : Real.sqrt 101 ≠ 0 := ne_of_gt (Real.sqrt_pos.mpr (by norm_num))
    field_simp [h101_ne]
    ring
  have hGt : (9 : ℝ) / 10 < dotProduct (R₀.mulVec z') h := by
    rw [hAlign]
    have hpos : 0 < Real.sqrt 101 := Real.sqrt_pos.mpr (by norm_num)
    rw [div_lt_div_iff₀ (by norm_num : (0 : ℝ) < 10) hpos]
    have hlt : Real.sqrt 101 < 100 / 9 := by
      rw [Real.sqrt_lt' (by norm_num)]
      norm_num
    linarith
  exact ⟨hGram, hBase, hFlip, hUnit, hAlign, hGt, hChord⟩

end Family4

/-! ## Registered Foundation Nodes (19 Headline Theorems — 1-to-1 `NodeMeta`) -/

section RegisteredNodes

-- Family 1 (7 nodes: all `.mathematics`)
def node_rankOneUpdate_posDef : NodeMeta :=
  { decl := ``rankOneUpdate_posDef, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "RANK-1 UPDATE POSDEF: S.PosDef implies (S + vecMulVec z z).PosDef for every z",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 1)" }

def node_shermanMorrison_denom_ge_one : NodeMeta :=
  { decl := ``shermanMorrison_denom_ge_one, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SHERMAN–MORRISON DENOMINATOR LOWER BOUND: for S.PosDef, " ++
      "1 ≤ 1 + z ⬝ᵥ S⁻¹ *ᵥ z (strictly > 1 when z ≠ 0)",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 1)" }

def node_shermanMorrison_rankOne_inv : NodeMeta :=
  { decl := ``shermanMorrison_rankOne_inv, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT SYMMETRIC SHERMAN–MORRISON INVERSE: for S.PosDef and P = S⁻¹, " ++
      "smUpdate P z is the exact two-sided inverse (S + vecMulVec z z)⁻¹ and is PosDef",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 1)" }

def node_shermanMorrison_apply_vec : NodeMeta :=
  { decl := ``shermanMorrison_apply_vec, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SHERMAN–MORRISON ACTION ON INSERTED VECTOR: for S.PosDef, " ++
      "(smUpdate S⁻¹ z) *ᵥ z = (1 / (1 + z ⬝ᵥ S⁻¹ *ᵥ z)) • (S⁻¹ *ᵥ z)",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 1)" }

def node_shermanMorrison_loewner_contraction : NodeMeta :=
  { decl := ``shermanMorrison_loewner_contraction, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SHERMAN–MORRISON LOEWNER CONTRACTION: for S.PosDef, exact quadratic drop " ++
      "v ⬝ᵥ (smUpdate S⁻¹ z *ᵥ v) = v ⬝ᵥ (S⁻¹ *ᵥ v) - " ++
      "(v ⬝ᵥ S⁻¹ *ᵥ z)² / (1 + z ⬝ᵥ S⁻¹ *ᵥ z) in [0, v ⬝ᵥ S⁻¹ *ᵥ v]",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 1)" }

def node_matrix_determinant_lemma_rankOne : NodeMeta :=
  { decl := ``matrix_determinant_lemma_rankOne, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "RANK-1 MATRIX DETERMINANT LEMMA: for S.PosDef, " ++
      "det (S + vecMulVec z z) = det S * (1 + z ⬝ᵥ S⁻¹ *ᵥ z)",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 1)" }

def node_causal_burg_logDet_telescoping_info_gain : NodeMeta :=
  { decl := ``causal_burg_logDet_telescoping_info_gain, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CAUSAL LOG-DET TELESCOPING LAW: for 0 < ε₀ and S_t := causalGramSum ε₀ z t " ++
      "(strictly prior, τ < t), S_T is PosDef with " ++
      "log det(S_T) - D log ε₀ = ∑_{t < T} log(1 + z_t ⬝ᵥ S_t⁻¹ *ᵥ z_t) and summands ≥ 0",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 1)" }

-- Family 2 (4 nodes: all `.mathematics`)
def node_sphere_tangentProj_resolvent_eq_neg_huberNematic : NodeMeta :=
  { decl := ``sphere_tangentProj_resolvent_eq_neg_huberNematic, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "RESOLVENT ≡ NEGATIVE HUBER–NEMATIC TANGENT EQUIVALENCE: for G.PosSemidef, " ++
      "0 < ε, and unit z, tangProj z (ε (G + ε I)⁻¹ z) = - tangProj z (G (G + ε I)⁻¹ z)",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 2)" }

def node_huberNematic_spectral_filter_properties : NodeMeta :=
  { decl := ``huberNematic_spectral_filter_properties, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "HUBER–NEMATIC SPECTRAL FILTER PROPERTIES: for 0 < ε, h(ε, lam) := lam / (lam + ε) " ++
      "vanishes at 0, maps [0, ∞) strictly increasingly into [0, 1), satisfies " ++
      "ε * h(ε, lam) ≤ lam on [0, ∞), and r * h(r, lam) → lam as r → ∞ for all lam : ℝ",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 2)" }

def node_causal_shermanMorrison_strict_causality : NodeMeta :=
  { decl := ``causal_shermanMorrison_strict_causality, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CAUSAL PREFIX INVARIANCE & SHERMAN–MORRISON RECURSION: for 0 < ε₀ and " ++
      "S_k := causalGramSum ε₀ z₁ k, prefix agreement z₁ = z₂ on τ ≤ t implies PosDef " ++
      "S_{t+1}, identical inclusive/prior inverses and causalBurgTangentForce at t, and " ++
      "S_{t+1}⁻¹ = smUpdate S_t⁻¹ (z₁ t)",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 2)" }

def node_sphere_retraction_chord_bound_and_unit : NodeMeta :=
  { decl := ``sphere_retraction_chord_bound_and_unit, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "UNIT-SPHERE RETRACTION CHORD IDENTITY & ADIABATIC BOUND: for unit z and tangent " ++
      "v (z ⬝ᵥ v = 0), z' := tangentRetract z v η stays unit-norm with " ++
      "normSq (z' - z) = 2 (1 - 1 / √(1 + η² normSq v)) ≤ η² normSq v",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 2)" }

-- Family 3 (5 nodes: 4 `.mathematics`, 1 `.rooted`)
def node_gram_invariant_under_column_sign_flip : NodeMeta :=
  { decl := ``gram_invariant_under_column_sign_flip, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "GRAM INVARIANCE UNDER COLUMN SIGN FLIPS: any sign vector s with (s m)² = 1 " ++
      "leaves gramMatrix identically invariant",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 3)" }

def node_frozen_chart_alignment_flip_identity : NodeMeta :=
  { decl := ``frozen_chart_alignment_flip_identity, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "FROZEN-CHART ALIGNMENT FLIP IDENTITY: for ∀ m, s m = 1 ∨ s m = -1, exact " ++
      "modewise jump -2 ∑_{s m = -1} z m (R₀ᵀ *ᵥ h) m under columnSignFlip s z, " ++
      "negating alignment under global flip s ≡ -1",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 3)" }

def node_adiabatic_frozen_chart_stability : NodeMeta :=
  { decl := ``adiabatic_frozen_chart_stability, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "ADIABATIC FROZEN-CHART STABILITY: orthogonal R₀ preserves displacement normSq, " ++
      "bounds squared alignment drift by normSq (z' - z) * normSq h, and for unit z and " ++
      "tangent v (z ⬝ᵥ v = 0) bounds single retraction drift² by η² normSq v normSq h",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 3)" }

def node_adiabatic_multistep_frozen_chart_drift : NodeMeta :=
  { decl := ``adiabatic_multistep_frozen_chart_drift, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "MULTI-STEP ADIABATIC FROZEN-CHART DRIFT BOUND: for orthogonal R₀ and step " ++
      "bounds ∀ k < K, √(normSq (z (k + 1) - z k)) ≤ δ k, " ++
      "√(normSq (R₀ z_K - R₀ z_0)) ≤ ∑_{k < K} δ k",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 3)" }

def node_causal_burg_quat_flow_eq_loheRHS_add_burg : NodeMeta :=
  { decl := ``causal_burg_quat_flow_eq_loheRHS_add_burg, rung := 0, kind := .proven,
    root := .rooted, imports := [],
    title := "SPINE-ROOTED SU(2) CAUSAL BURG FLOW BRIDGE: for row-i₀-symmetric K, unit q, " ++
      "and frozen P.PosDef, constrained descent on S³ ⊂ ℍ exists, decomposes into " ++
      "coupledLoheDescentField + projTangent ((α ε) P q), maps via toMatrixℂ (2 • ·) to " ++
      "SpineSU2.su2Flow + projected Burg force, and for G.PosSemidef, 0 < ε, " ++
      "P = (G + ε I)⁻¹ matches loheRHS (α G P q)",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 " ++
      "(Family 3; spine bridge to SpineSU2.su2Flow & BridgeLohe.loheRHS)" }

-- Family 4 (3 concrete non-vacuity witness nodes: all `.mathematics`)
def node_witness_shermanMorrison_and_detLemma_fin2 : NodeMeta :=
  { decl := ``witness_shermanMorrison_and_detLemma_fin2, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CONCRETE D = 2 SHERMAN–MORRISON & LOG-DET WITNESS: for ε₀ = 1/2, z 0 = ![1, 0], " ++
      "z 1 = ![3/5, 4/5], S_k := causalGramSum ε₀ z k yields det S₁ = 3/4 = det S₀ * 3, " ++
      "det S₂ = 189/100 = det S₁ * 63/25, SM inverses, scaling 25/63, and log 3 + log (63/25)",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 4 — Non-Vacuity)" }

def node_witness_huberNematic_signal_noise_separation : NodeMeta :=
  { decl := ``witness_huberNematic_signal_noise_separation, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CONCRETE HUBER–NEMATIC SIGNAL/NOISE SEPARATION WITNESS: for h := huberFilter at " ++
      "lam ∈ {0, 2, 30}, h(1/2, 2) = 4/5 > 3/4 with h(1/2, 30) / h(1/2, 2) = 75/61 < 2, " ++
      "while h(20, 2) = 1/11 < 1/10, h(20, 30) = 3/5 > 1/2, h(20, 30) / h(20, 2) = 33/5 > 6",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 4 — Non-Vacuity)" }

def node_witness_gauge_flip_vs_adiabatic_fin2 : NodeMeta :=
  { decl := ``witness_gauge_flip_vs_adiabatic_fin2, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CONCRETE D = 2 GAUGE-FLIP VS. ADIABATIC WITNESS: mode-0 flip preserves " ++
      "gramMatrix while inverting alignment +1 → -1, whereas η = 1/10 tangent retraction " ++
      "stays unit-norm with alignment 10 / √101 > 9/10 and chord² ≤ 1/100",
    paper := "Causal Burg / Sherman–Morrison Formalization 2026-11-29 (Family 4 — Non-Vacuity)" }

end RegisteredNodes

end Foundation.Rung0.CausalBurgSM
