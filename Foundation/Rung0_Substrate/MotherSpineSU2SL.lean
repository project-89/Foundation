/-
Rung 0 (substrate) — D = 2 QUATERNION HERMITIAN STUART–LANDAU + INHIBITION + DRIVEN/NUDGED
BODY LEARNING-PATH ENERGY & EXACT QUATERNION EQUILIBRIUM PROPAGATION (EP) ON THE MOTHER SPINE.

WHAT THIS MODULE PROVES (zero new axioms; Mathlib + existing MotherSpine; the extended energy terms
below are explicit definitions, and only the coupling term is identified with `motherEnergy`):
1. QUATERNION-HERMITIAN CARTESIAN COUPLING ENERGY & `d = 2` MOTHER-SPINE IDENTIFICATION:
   * `quatCartesianEnergy Q q = -(1/2) * ∑ i, ∑ j, (star (q i) * Q i j * q j).re`
     (exact `d = 2` twin of `SpineGauge.cartesianEnergy C w`).
   * `quatCoupling Q` (`K_ij = ‖Q_ij‖/2`) and `quatConn Q` (unit-quaternion bond connection `r_ij`
     with `Quaternion.normSq (quatConn Q i j) = 1`): for EVERY quaternion matrix `Q`, `quatCoupling`
     and `quatConn` reconstruct `Q`, and `motherEnergy` at `d = 2` equals `2 * quatCartesianEnergy Q q`
     (trace normalisation, `tr I₂ = 2`; exact twin of `MotherSpine.motherEnergy_u1_eq_cartesianEnergy`).
   * `quatCoupling_herm`, `quatConn_reciprocal`, `su2MatrixConn_reciprocal`: for every quaternion-Hermitian
     `Q` (`Q_ji = star Q_ij`), `quatCoupling Q` is symmetric and `toMatrixℂ (quatConn Q)` is reciprocal
     (`R_ji = R_ijᴴ`), matching `MotherPrimitive.motherEnergy_bond_symm`.
   * `quatCartesianEnergy_hasDerivAt_line`: for quaternion-Hermitian `Q`, the directional derivative along `v`
     is `-∑ k, ⟪v k, ∑ j, Q k j * q j⟫`.
   * `quatCartesianEnergy_param_hasDerivAt_line` & `_starRe`: fixing `q` and varying `Q` along an untied
     perturbation `Δ`, the directional derivative is `-(1/2) * ∑ i, ∑ j, ⟪Δ i j, q i * star (q j)⟫`
     `= -(1/2) * ∑ i, ∑ j, (star (q i) * Δ i j * q j).re` (`-(1/2) * q_i * q_j^*` per untied entry).
   * `quatHermBond`, `quatHermBlockBond`: for a Hermitian-tied off-diagonal bond `(i0, j0)` (`i0 ≠ j0`,
     putting `δ` at `(i0, j0)` and `star δ` at `(j0, i0)`) or a Hermitian-tied disjoint block `A × B`
     (`Disjoint A B`, e.g. `mouth × hidden` with `Q[H, M] = Q[M, H]ᴴ`), the `1/2` factor cancels
     identically between `(i, j)` and `(j, i)`, giving `-q_i * q_j^*` per tied off-diagonal parameter.
2. QUATERNION BETWEEN-MODULE INHIBITION (`d = 2` TWIN OF `SpineInhibition.inhEnergy`):
   * `quatModPower`, `quatModAlign`, `quatInhEnergy`, `quatInhEnergy_nonneg`, `quatInhEnergy_hasDerivAt_line`.
3. QUATERNION HERMITIAN STUART–LANDAU + INHIBITION BODY DIRECTIONAL GRADIENT:
   * `quatSLBodyEnergy`, `quatSLBodyEnergy_eq_half_mother`, `quatSLBody_hasDerivAt_line`
     (exact `d = 2` twin of `MotherSpine.complexSLBody_hasDerivAt_line`), and `_starRe`.
4. EMBEDDED `U(1) ↪ SU(2)` BODY UNIFICATION:
   * `embedComplexToQuat`: embeds `ℂ → ℍ` as `⟨z.re, z.im, 0, 0⟩`.
   * `quatSLBodyEnergy_embed_eq_complex`: on embedded complex couplings `C` and states `w`,
     `quatSLBodyEnergy` equals `MotherSpine.complexSLBodyEnergy` identically.
5. EXTENDED BODY LEARNING-PATH ENERGY (CLAMP DRIVE + FROZEN INHIBITION + BINARY-REWARD MOUTH NUDGES):
   * `quatDriveEnergy d q = -∑ i, ⟪d i, q i⟫`: directional derivative `-∑ i, ⟪d i, v i⟫` (drift `+d`).
   * `quatFrozenInhEnergy inh q = (1/2) * ∑ i, inh i * Quaternion.normSq (q i)`: nonnegative for `inh ≥ 0`,
     directional derivative `∑ i, inh i * ⟪q i, v i⟫` (drift `-inh_i • q_i`), and exact identity
     `landau_shift_eq_add_frozenInh` matching `mu_tot = mu_eff - frozen_inh` in `_relax_full_body`.
   * `quatMouthRewardPosLoss` / `quatRewardPosLoss` (`L_+`, Reward = 1 attraction):
     `(1/2) * ∑ i ∈ mouth, Quaternion.normSq (q i - c i)`, nonnegative, directional derivative
     `∑ i ∈ mouth, ⟪q i - c i, v i⟫` (nudge drift `-β • (q_i - c_i)`).
   * `quatMouthRewardNegLoss` / `quatRewardNegLoss` (`L_-`, Reward = 0 contrastive anti-alignment):
     `η * ∑ i ∈ mouth, ⟪q i, c i⟫`, directional derivative `η * ∑ i ∈ mouth, ⟪c i, v i⟫`
     (nudge drift `-(β * η) • c_i`).
   * `quatExtendedFreeEnergy` & `quatExtendedTotalEnergy`: extended body energy covering recall and `±β`
     EP relaxation (`_relax_full_body`); `quatExtendedTotalEnergy_hasDerivAt_line`, `_pos_hasDerivAt_line`,
     `_neg_hasDerivAt_line`, and exact iff stationarity characterizations
     (`quatExtended_pos_stationary_iff_drift_zero`, `quatExtended_neg_stationary_iff_drift_zero`) matching
     the ETD2 fixed-point equation `f_k(q) = 0`.
6. EXACT QUATERNION EQUILIBRIUM PROPAGATION (EP) ENVELOPE & CONTRAST THEOREMS:
   * Unconditional `C^∞` smoothness (`ContDiff ℝ ⊤`) of `quatExtendedFreeEnergy`, `quatCartesianEnergy`,
     `L_+`, and `L_-`.
   * `quatExtendedTotalEnergy_envelope_hasDerivAt`: exact Scellier–Bengio envelope theorem at a stationary
     point along a differentiable curve `q*(β)`: `d/dβ E_ext(Q, d, inh, β, L, q*(β)) = L(q*(β))`.
   * `quatExtendedTotalEnergy_param_envelope_hasDerivAt`: exact coupling-direction envelope theorem along
     `Q + θ • Δ`: `d/dθ E_ext(Q + θ • Δ, ..., q*(θ)) = -(1/2) ∑_{i,j} ⟪Δ_ij, q*_i (q*_j)^*⟫`.
   * `quatEP_contrast_exact` & `_starRe`: via Schwarz symmetry (`ContDiffAt.isSymmSndFDerivAt`) on a `C^2`
     stationary equilibrium sheet `q*(θ, β)` near `(0, 0)`, proves BOTH differentiability and exact equality:
       `d/dθ|_{θ=0} L(q*(θ, 0)) = d/dβ|_{β=0} (-(1/2) ∑_{i,j} ⟪Δ_ij, q*_i(0, β) * star (q*_j(0, β))⟫)`.
   * `quatEP_contrast_hermBond` & `quatEP_contrast_hermBlockBond`: Hermitian-tied off-diagonal bond (`i0 ≠ j0`)
     and disjoint-block (`Disjoint A B`, e.g. `mouth × hidden` with `Q[H, M] = Q[M, H]ᴴ`) corollaries where
     the `1/2` cancels identically, yielding `-Re ∑_{i∈A, j∈B} (star q*_i) ΔB_ij q*_j = -∑_{i∈A, j∈B} ⟪ΔB_ij, q*_i (q*_j)^*⟫`.
   * `quatEP_centered_contrast_tendsto`, `quatEP_centered_hermBond_tendsto`, and
     `quatEP_centered_hermBlockBond_tendsto`: exact `β → 0` (`β ≠ 0`) convergence of the centered `±β`
     outer-product contrast `((2β)⁻¹) • (q^+_i (q^+_j)^* - q^-_i (q^-_j)^*)` to minus the directional
     derivative of the per-trial loss `L` with fixed chosen code `c` (under Hermitian tying `Q[H, M] = Q[M, H]ᴴ`
     for the bond/block theorems).
   * Specializations for BOTH binary-reward losses `L_+` and `L_-` (eliminating the smoothness hypothesis on `L`,
     while remaining conditional on `hq` and `hstat`): `quatEP_contrast_rewardPos`,
     `quatEP_contrast_rewardPos_hermBond`, `quatEP_contrast_rewardNeg`, `quatEP_contrast_rewardNeg_hermBond`.
   * Direct drift-equation EP theorems (assuming Hermitian `Q`, `lam = 0`, and `quatExtendedPosDrift = 0` /
     `quatExtendedNegDrift = 0` on a neighbourhood of `(0, 0)`, removing any prose bridge to the ETD2 fixed-point
     equation): `quatEP_contrast_pos_of_drift_zero`, `quatEP_centered_pos_of_drift_zero`,
     `quatEP_contrast_neg_of_drift_zero`, `quatEP_centered_neg_of_drift_zero`.

SCOPE (honest; do not round up):
- COVERS ONLY THE BODY RECALL & `±β` EP RELAXATION PATH (`_relax_full_body` and the per-trial `Q[M, H]`
  contrast in `learn_from_reward`): quaternion-Hermitian coupling `Q`, real Landau gain `(μ, g, s)`,
  linear sensory clamp drive `d`, frozen inhibition shift `inh`, both binary-reward mouth nudges (`L_+`
  and `L_-` with fixed chosen code `c`), exact stationarity-drift equivalence, exact envelope theorems,
  and the `β → 0` centered outer-product EP contrast theorems.
- EXPLICITLY OUTSIDE LEAN (disclosed controller, transport paths, & numerical/dynamical receipts):
  * **Transport learning paths are NOT covered:** `transport_learn_g2_step` (`W` weight decay + batch mean;
    drive-parameter `U_ops` EP — no Lean theorem here perturbs a drive parameter; `R_ops` tangent projection
    and `S³` retraction), `transport_learn_order_step` (clamped `x2` state), and midpoint RK2 integration.
  * **Production `learn_from_reward` differs from the `β → 0` unmasked gradient in five ways:**
    (i) finite `β` (e.g. `0.05`) incurs `O(β²)` bias; (ii) the bell/lit gate (`dQ_mh *= lit_h`) masks the
    update (masked first-order descent direction, not full gradient); (iii) the chosen code `c` is sampled
    from `q0` (which depends on `Q`) and the binary reward comes from an oracle, both held fixed (so `L` is
    a per-trial surrogate, not expected reward); (iv) `ENTRY_CAP` clips coupling entries; (v) ETD2 stops at
    a finite residual tolerance (e.g. `1e-5`) and may clip amplitudes at `AMP_MAX`.
  * **Gradient-form `quatInhEnergy` (`lam > 0`) is NOT used in production's EP path:** production runs
    `_relax_full_body` at `lam = 0` with a frozen inhibition vector `frozen_inh` produced by the non-gradient
    lit-threshold (`max(A_m - θ_lit, 0)`) and feedforward (FF) competition controller.
  * **`write_keys` (`Q[H, S]`) is a partial gradient:** `frozen_inh`, `mu_eff`, the competition winner, and
    the bell gate all depend on `Q[H, S]` and are held fixed during the EP contrast.
  * **Competition-phase controller:** FF inhibition pool, lit-only thresholds, physical quaternion bells,
    key carving, maturation barrier, exogenous gap quench, and routed beat controller.
  * **Nondegeneracy & branch selection are genuine hypotheses, not automatic:** the undriven body energy is
    right-`S³` invariant (`q ↦ q * u`, broken only by drive and nudge terms), sensory sites (`μ = +1, g = -1`)
    have Mexican-hat potentials, and zero/near-zero Hessian eigenvalues create Goldstone `1/β` singularities.
    Existence of the `C^2` stationary sheet `q*(θ, β)` (locally guaranteed at nondegenerate equilibria by
    the implicit function theorem) and the assumption that `±β` relaxations started from `q0` land on the
    same branch are hypotheses checked numerically, not proved here.
  * Intrinsic Lie-algebra precession `Ω_k q_k` or nonisochronicity shear (real Landau gain only).
  * `mods : Fin M → Finset (Fin n)` is arbitrary (no disjointness assumed; disjoint modules avoid
    self-inhibition).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.NetworkComposition
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineGauge
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.SpineStuartLandau
import Foundation.Rung0_Substrate.SpineInhibition
import Foundation.Rung0_Substrate.MotherSpine

namespace Foundation.Rung0.MotherSpineSU2SL

open Foundation.Meta Foundation.Rung0 Foundation.Rung0.Spine
open Foundation.Rung0.SpineGauge
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.SpineStuartLandau (landau landauGain landau_hasDerivAt)
open Foundation.Rung0.SpineInhibition (inhEnergy modPower pair_sum_symm)
open Foundation.Rung0.MotherSpine (complexSLBodyEnergy)
open Filter Topology
open scoped Matrix Quaternion RealInnerProductSpace

variable {n M : ℕ}

/-! ## Part 0: Quaternion inner-product & algebra helpers -/

/-- `(star a * b).re = ⟪a, b⟫` on `ℍ`. -/
theorem quat_re_star_mul_eq_inner (a b : ℍ) : (star a * b).re = ⟪a, b⟫ := by
  rw [Quaternion.inner_def, ← Quaternion.re_star (a * star b), star_mul, star_star]
  exact quat_re_mul_comm (star a) b

/-- `Quaternion.normSq q = ‖q‖ ^ 2` on `ℍ`. -/
theorem quat_normSq_eq_sq_norm (q : ℍ) : Quaternion.normSq q = ‖q‖ ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, Quaternion.inner_self]

/-- Exact non-commutative quaternion trace-pairing identity:
`(star a * d * b).re = ⟪d, a * star b⟫` (preserving left-`a`, right-`star b` order). -/
theorem quat_re_star_mul_mul_eq_inner_outer (a d b : ℍ) :
    (star a * d * b).re = ⟪d, a * star b⟫ := by
  simp only [Quaternion.inner_def, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul,
    Quaternion.imK_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
    Quaternion.imK_star]
  ring

/-- Conjugation symmetry of the quaternion outer-product pairing:
`⟪star d, b * star a⟫ = ⟪d, a * star b⟫`. -/
theorem quat_inner_star_outer_comm (a b d : ℍ) :
    ⟪star d, b * star a⟫ = ⟪d, a * star b⟫ := by
  simp only [Quaternion.inner_def, Quaternion.re_mul, Quaternion.imI_mul, Quaternion.imJ_mul,
    Quaternion.imK_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
    Quaternion.imK_star]
  ring

/-- Along a line `q + t • v`, `‖q + t • v‖² = ‖q‖² + 2 t ⟪q, v⟫ + t² ‖v‖²`. -/
theorem quat_norm_sq_line (q v : ℍ) (t : ℝ) :
    ‖q + t • v‖ ^ 2 = ‖q‖ ^ 2 + 2 * t * ⟪q, v⟫ + t ^ 2 * ‖v‖ ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, ← real_inner_self_eq_norm_sq, ← real_inner_self_eq_norm_sq]
  rw [inner_add_left, inner_add_right, inner_add_right,
    real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right,
    real_inner_comm v q]
  ring

/-- Along a line `q + t • v`, `Quaternion.normSq` expands identically to `‖·‖²`. -/
theorem quat_normSq_line (q v : ℍ) (t : ℝ) :
    Quaternion.normSq (q + t • v) = Quaternion.normSq q + 2 * t * ⟪q, v⟫ + t ^ 2 * Quaternion.normSq v := by
  simp only [quat_normSq_eq_sq_norm]
  exact quat_norm_sq_line q v t

/-! ## Part 1: Quaternion-Hermitian Cartesian Coupling Energy & `d = 2` Mother Spine -/

/-- The `d = 2` quaternion coupling energy in Cartesian coordinates on `ℍⁿ`:
`H₂_coup(q) = -½ ∑_{i,j} Re(q_i^* Q_ij q_j)`. Exact twin of `SpineGauge.cartesianEnergy`. -/
noncomputable def quatCartesianEnergy (Q : Fin n → Fin n → ℍ) (q : Fin n → ℍ) : ℝ :=
  -(1 / 2 : ℝ) * ∑ i, ∑ j, (star (q i) * Q i j * q j).re

/-- Equivalent inner-product form: `H₂_coup(q) = -½ ∑_{i,j} ⟪q_i, Q_ij q_j⟫`. -/
theorem quatCartesianEnergy_eq_inner (Q : Fin n → Fin n → ℍ) (q : Fin n → ℍ) :
    quatCartesianEnergy Q q = -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪q i, Q i j * q j⟫ := by
  unfold quatCartesianEnergy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [mul_assoc, quat_re_star_mul_eq_inner]

/-- Equivalent outer-product pairing form: `H₂_coup(q) = -½ ∑_{i,j} ⟪Q_ij, q_i * star q_j⟫`. -/
theorem quatCartesianEnergy_eq_inner_outer (Q : Fin n → Fin n → ℍ) (q : Fin n → ℍ) :
    quatCartesianEnergy Q q = -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Q i j, q i * star (q j)⟫ := by
  unfold quatCartesianEnergy
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  exact quat_re_star_mul_mul_eq_inner_outer (q i) (Q i j) (q j)

/-- Linearity of `quatCartesianEnergy` under coupling addition `Q + θ • Δ`. -/
theorem quatCartesianEnergy_add_smul_left (Q Δ : Fin n → Fin n → ℍ) (θ : ℝ) (q : Fin n → ℍ) :
    quatCartesianEnergy (fun i j => Q i j + θ • Δ i j) q
      = quatCartesianEnergy Q q + θ * quatCartesianEnergy Δ q := by
  simp only [quatCartesianEnergy_eq_inner_outer]
  have hsum : (∑ i, ∑ j, ⟪Q i j + θ • Δ i j, q i * star (q j)⟫)
      = (∑ i, ∑ j, ⟪Q i j, q i * star (q j)⟫) + θ * (∑ i, ∑ j, ⟪Δ i j, q i * star (q j)⟫) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [inner_add_left, real_inner_smul_left]
  rw [hsum]
  ring

/-- Spine coupling strength extracted from a quaternion coupling matrix: `K_ij = ‖Q_ij‖ / 2`.
Exact `d = 2` twin of `SpineGauge.complexCoupling`. -/
noncomputable def quatCoupling (Q : Fin n → Fin n → ℍ) : Coupling (Fin n) :=
  fun i j => ‖Q i j‖₊ / 2

/-- Unit-quaternion bond connection extracted from a quaternion coupling matrix:
`r_ij = Q_ij / ‖Q_ij‖` when `Q_ij ≠ 0`, else `1`. Exact `d = 2` twin of `SpineGauge.complexTwist`. -/
noncomputable def quatConn (Q : Fin n → Fin n → ℍ) (i j : Fin n) : ℍ :=
  letI := Classical.propDecidable (Q i j = 0)
  if Q i j = 0 then 1 else (‖Q i j‖⁻¹ : ℝ) • Q i j

/-- Every extracted connection `quatConn Q i j` is a unit quaternion (`Quaternion.normSq = 1`). -/
theorem quatConn_normSq_eq_one (Q : Fin n → Fin n → ℍ) (i j : Fin n) :
    Quaternion.normSq (quatConn Q i j) = 1 := by
  unfold quatConn
  split_ifs with h0
  · simp
  · rw [quat_normSq_eq_sq_norm, norm_smul, Real.norm_eq_abs, abs_inv, abs_of_nonneg (norm_nonneg _)]
    have hn : ‖Q i j‖ ≠ 0 := norm_ne_zero_iff.mpr h0
    field_simp [hn]

/-- Reconstruction identity: `(2 * Kr (quatCoupling Q) i j) • quatConn Q i j = Q i j`. -/
theorem quatCoupling_smul_quatConn (Q : Fin n → Fin n → ℍ) (i j : Fin n) :
    (2 * Kr (quatCoupling Q) i j) • quatConn Q i j = Q i j := by
  unfold quatCoupling quatConn Kr
  simp only [NNReal.coe_div, coe_nnnorm, NNReal.coe_ofNat]
  have h2 : (2 : ℝ) * (‖Q i j‖ / 2) = ‖Q i j‖ := by ring
  rw [h2]
  split_ifs with h0
  · rw [h0, norm_zero, zero_smul]
  · rw [smul_smul, mul_inv_cancel₀ (norm_ne_zero_iff.mpr h0), one_smul]

/-- For every quaternion-Hermitian coupling `Q`, `quatCoupling Q` is symmetric. -/
theorem quatCoupling_herm (Q : Fin n → Fin n → ℍ) (hQ : ∀ i j, Q j i = star (Q i j)) (i j : Fin n) :
    quatCoupling Q j i = quatCoupling Q i j := by
  unfold quatCoupling
  rw [hQ i j]
  have hnorm : ‖star (Q i j)‖ = ‖Q i j‖ := by
    have hsq : ‖star (Q i j)‖ ^ 2 = ‖Q i j‖ ^ 2 := by
      rw [← quat_normSq_eq_sq_norm, ← quat_normSq_eq_sq_norm, Quaternion.normSq_star]
    exact (pow_left_inj₀ (norm_nonneg _) (norm_nonneg _) two_ne_zero).1 hsq
  have hnn : ‖star (Q i j)‖₊ = ‖Q i j‖₊ := Subtype.ext hnorm
  rw [hnn]

/-- For every quaternion-Hermitian coupling `Q`, `quatConn Q` is reciprocal (`r_ji = star r_ij`). -/
theorem quatConn_reciprocal (Q : Fin n → Fin n → ℍ) (hQ : ∀ i j, Q j i = star (Q i j)) (i j : Fin n) :
    quatConn Q j i = star (quatConn Q i j) := by
  unfold quatConn
  rw [hQ i j]
  have hnorm : ‖star (Q i j)‖ = ‖Q i j‖ := by
    have hsq : ‖star (Q i j)‖ ^ 2 = ‖Q i j‖ ^ 2 := by
      rw [← quat_normSq_eq_sq_norm, ← quat_normSq_eq_sq_norm, Quaternion.normSq_star]
    exact (pow_left_inj₀ (norm_nonneg _) (norm_nonneg _) two_ne_zero).1 hsq
  by_cases h0 : Q i j = 0
  · simp [h0]
  · have hs0 : star (Q i j) ≠ 0 := by
      intro hs
      apply h0
      simpa using congrArg star hs
    simp only [if_neg hs0, if_neg h0, hnorm]
    ext <;> simp

/-- The induced `2×2` complex matrix connection of a quaternion-Hermitian `Q` is reciprocal (`R_ji = R_ijᴴ`).
Exact `d = 2` twin of `MotherSpine.u1Connection_complexTwist_reciprocal`. -/
theorem su2MatrixConn_reciprocal (Q : Fin n → Fin n → ℍ) (hQ : ∀ i j, Q j i = star (Q i j)) (i j : Fin n) :
    Quaternion.toMatrixℂ (quatConn Q j i) = (Quaternion.toMatrixℂ (quatConn Q i j))ᴴ := by
  rw [quatConn_reciprocal Q hQ i j, Quaternion.toMatrixℂ_conjTranspose]

/-- **THE `d = 2` QUATERNION COUPLING ENERGY IS HALF THE `d = 2` MOTHER ENERGY.**
For EVERY quaternion coupling matrix `Q` and EVERY Cartesian state `q : Fin n → ℍ`,
`motherEnergy` at `d = 2` with `K = ‖Q‖/2` and `R_ij = toMatrixℂ (quatConn Q i j)` (from the unit
quaternion `quatConn Q i j`) equals `2 * quatCartesianEnergy Q q` (trace normalisation, `tr I₂ = 2`).
Exact `d = 2` twin of `MotherSpine.motherEnergy_u1_eq_cartesianEnergy`. -/
theorem motherEnergy_su2_eq_twice_quatCartesianEnergy (Q : Fin n → Fin n → ℍ) (q : Fin n → ℍ) :
    motherEnergy (Kr (quatCoupling Q)) (fun i j => Quaternion.toMatrixℂ (quatConn Q i j))
        (fun i => Quaternion.toMatrixℂ (q i))
      = 2 * quatCartesianEnergy Q q := by
  rw [motherEnergy_toMatrixℂ, quatCartesianEnergy_eq_inner]
  unfold quatEnergy
  have hlhs : (2 : ℝ) * -∑ i, ∑ j, Kr (quatCoupling Q) i j * ⟪q i, quatConn Q i j * q j⟫
      = -(2 * ∑ i, ∑ j, Kr (quatCoupling Q) i j * ⟪q i, quatConn Q i j * q j⟫) := by ring
  have hrhs : (2 : ℝ) * (-(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪q i, Q i j * q j⟫)
      = -(∑ i, ∑ j, ⟪q i, Q i j * q j⟫) := by ring
  rw [hlhs, hrhs, neg_inj, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hrec := quatCoupling_smul_quatConn Q i j
  conv_rhs => rw [← hrec, smul_mul_assoc, real_inner_smul_right]
  ring

/-- Quadratic line expansion of `quatCartesianEnergy` along `q + t • v`. -/
theorem quatCartesianEnergy_line (Q : Fin n → Fin n → ℍ) (q v : Fin n → ℍ) (t : ℝ) :
    quatCartesianEnergy Q (fun i => q i + t • v i)
      = quatCartesianEnergy Q q
        + t * (-(1 / 2 : ℝ) * ∑ i, ∑ j, (⟪v i, Q i j * q j⟫ + ⟪q i, Q i j * v j⟫))
        + t ^ 2 * quatCartesianEnergy Q v := by
  simp only [quatCartesianEnergy_eq_inner]
  have hsum : (∑ i, ∑ j, ⟪q i + t • v i, Q i j * (q j + t • v j)⟫)
      = (∑ i, ∑ j, ⟪q i, Q i j * q j⟫)
        + t * (∑ i, ∑ j, (⟪v i, Q i j * q j⟫ + ⟪q i, Q i j * v j⟫))
        + t ^ 2 * (∑ i, ∑ j, ⟪v i, Q i j * v j⟫) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [mul_add, mul_smul_comm, inner_add_left, inner_add_right, inner_add_right,
      real_inner_smul_left, real_inner_smul_right, real_inner_smul_left, real_inner_smul_right]
    ring
  rw [hsum]
  ring

/-- For quaternion-Hermitian `Q` (`Q j i = star (Q i j)`), the directional derivative of
`quatCartesianEnergy Q` along `v` at `t = 0` is `-∑ k, ⟪v k, ∑ j, Q k j * q j⟫`.
Exact `d = 2` twin of `SpineGauge.cartesianEnergy_hasDerivAt_line`. -/
theorem quatCartesianEnergy_hasDerivAt_line (Q : Fin n → Fin n → ℍ)
    (hQ : ∀ i j, Q j i = star (Q i j)) (q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatCartesianEnergy Q (fun i => q i + t • v i))
      (-(∑ k, ⟪v k, ∑ j, Q k j * q j⟫)) 0 := by
  set L : ℝ := -(1 / 2 : ℝ) * ∑ i, ∑ j, (⟪v i, Q i j * q j⟫ + ⟪q i, Q i j * v j⟫) with hL
  have hpoly : (fun t : ℝ => quatCartesianEnergy Q (fun i => q i + t • v i))
      = fun t : ℝ => quatCartesianEnergy Q q + t * L + t ^ 2 * quatCartesianEnergy Q v := by
    funext t; exact quatCartesianEnergy_line Q q v t
  have hd : HasDerivAt (fun t : ℝ => quatCartesianEnergy Q q + t * L + t ^ 2 * quatCartesianEnergy Q v) L 0 := by
    have h1 := (((hasDerivAt_id (0 : ℝ)).mul_const L).const_add (quatCartesianEnergy Q q)).add
      ((hasDerivAt_pow 2 (0 : ℝ)).mul_const (quatCartesianEnergy Q v))
    convert h1 using 1
    simp
  rw [hpoly]
  convert hd using 1
  have hsym : (∑ i, ∑ j, ⟪q i, Q i j * v j⟫) = ∑ i, ∑ j, ⟪v i, Q i j * q j⟫ := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [real_inner_quaternion_mul_left, hQ i j, star_star, real_inner_comm]
  have hfirst : (∑ k, ⟪v k, ∑ j, Q k j * q j⟫) = ∑ i, ∑ j, ⟪v i, Q i j * q j⟫ := by
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [inner_sum]
  rw [hL, hfirst]
  have hsplit : (∑ i, ∑ j, (⟪v i, Q i j * q j⟫ + ⟪q i, Q i j * v j⟫))
      = (∑ i, ∑ j, ⟪v i, Q i j * q j⟫) + (∑ i, ∑ j, ⟪q i, Q i j * v j⟫) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_add_distrib
  rw [hsplit, hsym]
  ring

/-- **EXACT NON-COMMUTATIVE EP COUPLING DERIVATIVE (`-(1/2) * q_i * q_j^*` per untied entry;
`-q_i * q_j^*` for a Hermitian-tied off-diagonal parameter via `quatCartesianEnergy_quatHermBond`).**
Fixing `q` and perturbing `Q ↦ Q + t • Δ` along an untied perturbation `Δ`, the derivative at `t = 0` is
`-(1/2) * ∑ i, ∑ j, ⟪Δ i j, q i * star (q j)⟫` (preserving the exact non-commutative order `q_i q_j^*`). -/
theorem quatCartesianEnergy_param_hasDerivAt_line (Q Δ : Fin n → Fin n → ℍ) (q : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatCartesianEnergy (fun i j => Q i j + t • Δ i j) q)
      (-(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, q i * star (q j)⟫) 0 := by
  have hlin : (fun t : ℝ => quatCartesianEnergy (fun i j => Q i j + t • Δ i j) q)
      = fun t : ℝ => quatCartesianEnergy Q q
          + t * (-(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, q i * star (q j)⟫) := by
    funext t
    rw [quatCartesianEnergy_add_smul_left, quatCartesianEnergy_eq_inner_outer Δ]
  rw [hlin]
  simpa using (((hasDerivAt_id (0 : ℝ)).mul_const (-(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, q i * star (q j)⟫)).const_add
    (quatCartesianEnergy Q q))

/-- Explicit `(star (q i) * Δ i j * q j).re` form of `quatCartesianEnergy_param_hasDerivAt_line`. -/
theorem quatCartesianEnergy_param_hasDerivAt_line_starRe (Q Δ : Fin n → Fin n → ℍ) (q : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatCartesianEnergy (fun i j => Q i j + t • Δ i j) q)
      (-(1 / 2 : ℝ) * ∑ i, ∑ j, (star (q i) * Δ i j * q j).re) 0 := by
  simpa only [quat_re_star_mul_mul_eq_inner_outer] using quatCartesianEnergy_param_hasDerivAt_line Q Δ q

/-- Single off-diagonal Hermitian bond perturbation placing `δ` at `(i0, j0)` and `star δ` at `(j0, i0)`. -/
noncomputable def quatHermBond (i0 j0 : Fin n) (δ : ℍ) : Fin n → Fin n → ℍ :=
  fun i j => if i = i0 ∧ j = j0 then δ else if i = j0 ∧ j = i0 then star δ else 0

/-- For `i0 ≠ j0`, `quatHermBond i0 j0 δ` is quaternion-Hermitian. -/
theorem quatHermBond_herm {i0 j0 : Fin n} (hne : i0 ≠ j0) (δ : ℍ) (i j : Fin n) :
    quatHermBond i0 j0 δ j i = star (quatHermBond i0 j0 δ i j) := by
  unfold quatHermBond
  by_cases h1 : i = i0 ∧ j = j0
  · rcases h1 with ⟨hi, hj⟩
    subst hi; subst hj
    simp [hne, hne.symm]
  · by_cases h2 : i = j0 ∧ j = i0
    · rcases h2 with ⟨hi, hj⟩
      subst hi; subst hj
      simp [hne, hne.symm]
    · have h1s : ¬(j = i0 ∧ i = j0) := fun h => h2 ⟨h.2, h.1⟩
      have h2s : ¬(j = j0 ∧ i = i0) := fun h => h1 ⟨h.2, h.1⟩
      simp [h1, h2, h1s, h2s]

/-- For an off-diagonal Hermitian bond (`i0 ≠ j0`), the `(i0, j0)` and `(j0, i0)` terms cancel the `1/2`:
`quatCartesianEnergy (quatHermBond i0 j0 δ) q = -⟪δ, q i0 * star (q j0)⟫`. -/
theorem quatCartesianEnergy_quatHermBond {i0 j0 : Fin n} (hne : i0 ≠ j0) (δ : ℍ) (q : Fin n → ℍ) :
    quatCartesianEnergy (quatHermBond i0 j0 δ) q = -⟪δ, q i0 * star (q j0)⟫ := by
  rw [quatCartesianEnergy_eq_inner_outer]
  have hsum : ∑ i, ∑ j, ⟪quatHermBond i0 j0 δ i j, q i * star (q j)⟫
      = ⟪δ, q i0 * star (q j0)⟫ + ⟪star δ, q j0 * star (q i0)⟫ := by
    have hsplit : ∀ i : Fin n,
        ∑ j, ⟪quatHermBond i0 j0 δ i j, q i * star (q j)⟫
          = (if i = i0 then ⟪δ, q i0 * star (q j0)⟫ else 0)
            + (if i = j0 then ⟪star δ, q j0 * star (q i0)⟫ else 0) := by
      intro i
      by_cases hi1 : i = i0
      · rw [hi1]
        rw [Finset.sum_eq_single j0]
        · simp [quatHermBond, hne]
        · intro j _ hj
          simp [quatHermBond, hj, hne]
        · intro h; exact absurd (Finset.mem_univ j0) h
      · by_cases hi2 : i = j0
        · rw [hi2]
          rw [Finset.sum_eq_single i0]
          · simp [quatHermBond, hne.symm]
          · intro j _ hj
            simp [quatHermBond, hj, hne.symm]
          · intro h; exact absurd (Finset.mem_univ i0) h
        · simp [quatHermBond, hi1, hi2]
    simp_rw [hsplit, Finset.sum_add_distrib]
    simp
  rw [hsum, quat_inner_star_outer_comm]
  ring

/-- Disjoint-block Hermitian perturbation placing `ΔB i j` on `A × B` and `star (ΔB j i)` on `B × A`
(e.g. `A = mouth`, `B = hidden`, tying `Q[H, M] = Q[M, H]ᴴ` as in `su2_organism.py::learn_from_reward`). -/
noncomputable def quatHermBlockBond (A B : Finset (Fin n)) (ΔB : Fin n → Fin n → ℍ) : Fin n → Fin n → ℍ :=
  fun i j => if i ∈ A ∧ j ∈ B then ΔB i j else if i ∈ B ∧ j ∈ A then star (ΔB j i) else 0

/-- For `Disjoint A B`, `quatHermBlockBond A B ΔB` is quaternion-Hermitian. -/
theorem quatHermBlockBond_herm {A B : Finset (Fin n)} (hAB : Disjoint A B) (ΔB : Fin n → Fin n → ℍ)
    (i j : Fin n) :
    quatHermBlockBond A B ΔB j i = star (quatHermBlockBond A B ΔB i j) := by
  unfold quatHermBlockBond
  by_cases h1 : i ∈ A ∧ j ∈ B
  · have hnot : ¬(j ∈ A ∧ i ∈ B) := fun h => Finset.disjoint_left.mp hAB h1.1 h.2
    simp [h1, hnot]
  · by_cases h2 : i ∈ B ∧ j ∈ A
    · simp [h1, h2]
    · have h1s : ¬(j ∈ A ∧ i ∈ B) := fun h => h2 ⟨h.2, h.1⟩
      have h2s : ¬(j ∈ B ∧ i ∈ A) := fun h => h1 ⟨h.2, h.1⟩
      simp [h1, h2, h1s, h2s]

/-- Adding a real scalar multiple of a quaternion-Hermitian perturbation preserves Hermiticity. -/
theorem quatHerm_add_smul {Q Δ : Fin n → Fin n → ℍ}
    (hQ : ∀ i j, Q j i = star (Q i j)) (hΔ : ∀ i j, Δ j i = star (Δ i j)) (θ : ℝ) (i j : Fin n) :
    Q j i + θ • Δ j i = star (Q i j + θ • Δ i j) := by
  rw [hQ i j, hΔ i j]
  ext <;> simp

/-- For disjoint blocks `A, B` (such as `mouth` and `hidden` under the Hermitian tie `Q[H, M] = Q[M, H]ᴴ`),
the `1/2` factor cancels across the entire block sum:
`quatCartesianEnergy (quatHermBlockBond A B ΔB) q = -∑ i ∈ A, ∑ j ∈ B, ⟪ΔB i j, q i * star (q j)⟫`. -/
theorem quatCartesianEnergy_quatHermBlockBond {A B : Finset (Fin n)} (hAB : Disjoint A B)
    (ΔB : Fin n → Fin n → ℍ) (q : Fin n → ℍ) :
    quatCartesianEnergy (quatHermBlockBond A B ΔB) q
      = -∑ i ∈ A, ∑ j ∈ B, ⟪ΔB i j, q i * star (q j)⟫ := by
  rw [quatCartesianEnergy_eq_inner_outer]
  have hpoint : ∀ i j : Fin n,
      ⟪quatHermBlockBond A B ΔB i j, q i * star (q j)⟫
        = (if i ∈ A ∧ j ∈ B then ⟪ΔB i j, q i * star (q j)⟫ else 0)
          + (if i ∈ B ∧ j ∈ A then ⟪star (ΔB j i), q i * star (q j)⟫ else 0) := by
    intro i j
    unfold quatHermBlockBond
    by_cases h1 : i ∈ A ∧ j ∈ B
    · have h2 : ¬(i ∈ B ∧ j ∈ A) := fun h => Finset.disjoint_left.mp hAB h1.1 h.1
      simp [h1, h2]
    · by_cases h2 : i ∈ B ∧ j ∈ A
      · simp [h1, h2]
      · simp [h1, h2]
  have hsum : (∑ i, ∑ j, ⟪quatHermBlockBond A B ΔB i j, q i * star (q j)⟫)
      = (∑ i ∈ A, ∑ j ∈ B, ⟪ΔB i j, q i * star (q j)⟫)
        + (∑ i ∈ B, ∑ j ∈ A, ⟪star (ΔB j i), q i * star (q j)⟫) := by
    simp_rw [hpoint, Finset.sum_add_distrib]
    congr 1
    · have h1 : ∀ i : Fin n, (∑ j : Fin n, if i ∈ A ∧ j ∈ B then ⟪ΔB i j, q i * star (q j)⟫ else 0)
          = if i ∈ A then ∑ j ∈ B, ⟪ΔB i j, q i * star (q j)⟫ else 0 := by
        intro i
        by_cases hi : i ∈ A
        · simp [hi, Finset.sum_ite_mem]
        · simp [hi]
      simp_rw [h1]
      simp [Finset.sum_ite_mem]
    · have h2 : ∀ i : Fin n, (∑ j : Fin n, if i ∈ B ∧ j ∈ A then ⟪star (ΔB j i), q i * star (q j)⟫ else 0)
          = if i ∈ B then ∑ j ∈ A, ⟪star (ΔB j i), q i * star (q j)⟫ else 0 := by
        intro i
        by_cases hi : i ∈ B
        · simp [hi, Finset.sum_ite_mem]
        · simp [hi]
      simp_rw [h2]
      simp [Finset.sum_ite_mem]
  have hsecond : (∑ i ∈ B, ∑ j ∈ A, ⟪star (ΔB j i), q i * star (q j)⟫)
      = ∑ i ∈ A, ∑ j ∈ B, ⟪ΔB i j, q i * star (q j)⟫ := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    exact quat_inner_star_outer_comm (q i) (q j) (ΔB i j)
  rw [hsum, hsecond]
  ring

/-! ## Part 2: Quaternion Between-Module Inhibition (`d = 2` Twin of `SpineInhibition`) -/

/-- A module's quaternion power `A_m(q) = ∑_{k∈m} ‖q_k‖² = ∑_{k∈m} normSq(q_k)`. -/
noncomputable def quatModPower (q : Fin n → ℍ) (m : Finset (Fin n)) : ℝ :=
  ∑ k ∈ m, Quaternion.normSq (q k)

/-- A module's alignment with a quaternion direction `v`: `D_m(q, v) = ∑_{k∈m} ⟪q_k, v_k⟫`. -/
noncomputable def quatModAlign (q v : Fin n → ℍ) (m : Finset (Fin n)) : ℝ :=
  ∑ k ∈ m, ⟪q k, v k⟫

/-- **QUATERNION A_inh.** `λ ∑_{a < b} A_a(q) A_b(q)` over modules indexed by `Fin M`. -/
noncomputable def quatInhEnergy (lam : ℝ) (mods : Fin M → Finset (Fin n)) (q : Fin n → ℍ) : ℝ :=
  lam * ∑ a : Fin M, ∑ b : Fin M, if a < b then quatModPower q (mods a) * quatModPower q (mods b) else 0

/-- Along a line `q + t • v`, a quaternion module's power is quadratic in `t`. -/
theorem quatModPower_line (q v : Fin n → ℍ) (m : Finset (Fin n)) (t : ℝ) :
    quatModPower (fun k => q k + t • v k) m
      = quatModPower q m + 2 * t * quatModAlign q v m + t ^ 2 * quatModPower v m := by
  unfold quatModPower quatModAlign
  simp only [quat_normSq_line, Finset.sum_add_distrib, Finset.mul_sum]

/-- Directional derivative of `quatModPower` along `v` at `t = 0`. -/
theorem quatModPower_hasDerivAt (q v : Fin n → ℍ) (m : Finset (Fin n)) :
    HasDerivAt (fun t : ℝ => quatModPower (fun k => q k + t • v k) m) (2 * quatModAlign q v m) 0 := by
  have h : (fun t : ℝ => quatModPower (fun k => q k + t • v k) m)
      = fun t : ℝ => quatModPower q m + 2 * t * quatModAlign q v m + t ^ 2 * quatModPower v m := by
    funext t; exact quatModPower_line q v m t
  rw [h]
  have h1 : HasDerivAt (fun t : ℝ => 2 * t * quatModAlign q v m) (2 * quatModAlign q v m) 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).const_mul 2).mul_const (quatModAlign q v m)
  have h2 : HasDerivAt (fun t : ℝ => t ^ 2 * quatModPower v m) 0 0 := by
    simpa using (hasDerivAt_pow 2 (0 : ℝ)).mul_const (quatModPower v m)
  simpa using ((hasDerivAt_const (0 : ℝ) (quatModPower q m)).fun_add h1).fun_add h2

/-- Directional derivative of `quatInhEnergy` along `v` at `t = 0`. -/
theorem quatInhEnergy_hasDerivAt_line (lam : ℝ) (mods : Fin M → Finset (Fin n)) (q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatInhEnergy lam mods (fun k => q k + t • v k))
      (lam * ∑ a : Fin M, ∑ b : Fin M, if a < b then
        (2 * quatModAlign q v (mods a) * quatModPower q (mods b)
          + quatModPower q (mods a) * (2 * quatModAlign q v (mods b))) else 0) 0 := by
  unfold quatInhEnergy
  apply HasDerivAt.const_mul
  apply HasDerivAt.fun_sum
  intro a _
  apply HasDerivAt.fun_sum
  intro b _
  by_cases hab : a < b
  · simp only [if_pos hab]
    have hmul := (quatModPower_hasDerivAt q v (mods a)).fun_mul (quatModPower_hasDerivAt q v (mods b))
    have e : ∀ m : Finset (Fin n), quatModPower (fun k => q k + (0 : ℝ) • v k) m = quatModPower q m := by
      intro m; simp [quatModPower]
    simpa [e] using hmul
  · simp only [if_neg hab]
    exact hasDerivAt_const _ _

/-- For `lam ≥ 0`, `quatInhEnergy` is nonnegative. -/
theorem quatInhEnergy_nonneg {lam : ℝ} (hlam : 0 ≤ lam) (mods : Fin M → Finset (Fin n)) (q : Fin n → ℍ) :
    0 ≤ quatInhEnergy lam mods q := by
  unfold quatInhEnergy
  apply mul_nonneg hlam
  apply Finset.sum_nonneg; intro a _
  apply Finset.sum_nonneg; intro b _
  split_ifs
  · apply mul_nonneg <;> (unfold quatModPower; exact Finset.sum_nonneg (fun k _ => by
      rw [quat_normSq_eq_sq_norm]; exact sq_nonneg _))
  · exact le_refl 0

/-! ## Part 3: Quaternion Hermitian Landau + Inhibition Body on the Mother Spine -/

/-- `d = 2` quaternion organism body energy (gradient form): quaternion-Hermitian coupling
(`½ × d = 2 motherEnergy`) + real-gain local Landau potential + between-module inhibition `quatInhEnergy`.
Exact `d = 2` twin of `MotherSpine.complexSLBodyEnergy`. -/
noncomputable def quatSLBodyEnergy (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (q : Fin n → ℍ) : ℝ :=
  quatCartesianEnergy Q q + ∑ k, landau (μ k) (g k) (s k) (‖q k‖ ^ 2) + quatInhEnergy lam mods q

/-- **THE `d = 2` ORGANISM BODY ENERGY IS `½ × d = 2 MOTHER ENERGY + LANDAU + QUAT A_inh`.** -/
theorem quatSLBodyEnergy_eq_half_mother (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (q : Fin n → ℍ) :
    quatSLBodyEnergy Q μ g s lam mods q
      = (1 / 2 : ℝ) * motherEnergy (Kr (quatCoupling Q))
            (fun i j => Quaternion.toMatrixℂ (quatConn Q i j))
            (fun i => Quaternion.toMatrixℂ (q i))
        + ∑ k, landau (μ k) (g k) (s k) (‖q k‖ ^ 2)
        + quatInhEnergy lam mods q := by
  unfold quatSLBodyEnergy
  rw [motherEnergy_su2_eq_twice_quatCartesianEnergy]
  ring

private theorem quat_landau_site_hasDerivAt_line (μ g s : ℝ) (z v : ℍ) :
    HasDerivAt (fun t : ℝ => landau μ g s (‖z + t • v‖ ^ 2))
      (-(landauGain μ g s (‖z‖ ^ 2) * ⟪v, z⟫)) 0 := by
  have hnorm : (fun t : ℝ => landau μ g s (‖z + t • v‖ ^ 2))
      = fun t : ℝ => landau μ g s (‖z‖ ^ 2 + 2 * t * ⟪z, v⟫ + t ^ 2 * ‖v‖ ^ 2) := by
    funext t; rw [quat_norm_sq_line]
  rw [hnorm]
  have hlin : HasDerivAt (fun t : ℝ => ‖z‖ ^ 2 + 2 * t * ⟪z, v⟫ + t ^ 2 * ‖v‖ ^ 2)
      (2 * ⟪z, v⟫) 0 := by
    have h1 := ((hasDerivAt_id (0 : ℝ)).const_mul 2).mul_const ⟪z, v⟫
    have h2 := (hasDerivAt_pow 2 (0 : ℝ)).mul_const (‖v‖ ^ 2)
    have h3 := ((hasDerivAt_const (0 : ℝ) (‖z‖ ^ 2)).fun_add h1).fun_add h2
    simpa using h3
  have hcomp := (landau_hasDerivAt μ g s (‖z‖ ^ 2 + 2 * 0 * ⟪z, v⟫ + 0 ^ 2 * ‖v‖ ^ 2)).comp 0 hlin
  convert hcomp using 1
  simp only [mul_zero, zero_mul, add_zero, zero_pow two_ne_zero]
  rw [real_inner_comm v z]
  ring

/-- **QUATERNION HERMITIAN LANDAU + INHIBITION DIRECTIONAL GRADIENT (CARTESIAN METRIC ON `ℍⁿ`).**
Exact `d = 2` twin of `MotherSpine.complexSLBody_hasDerivAt_line`: for EVERY quaternion-Hermitian `Q`
(`Q j i = star (Q i j)`), real Landau parameters `(μ, g, s)`, and any finite family of modules `mods`,
the directional derivative of `quatSLBodyEnergy` along `v` at `t = 0` is minus the Euclidean inner product
of `v` with the Landau + `Q q` drift plus the module-indexed `quatInhEnergy` inhibition force. -/
theorem quatSLBody_hasDerivAt_line (Q : Fin n → Fin n → ℍ) (hQ : ∀ i j, Q j i = star (Q i j))
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatSLBodyEnergy Q μ g s lam mods (fun i => q i + t • v i))
      (-(∑ k, ⟪v k, landauGain (μ k) (g k) (s k) (‖q k‖ ^ 2) • q k + ∑ j, Q k j * q j⟫)
       - (∑ a : Fin M, ∑ k ∈ mods a,
           ⟪v k, (-(2 * lam * ∑ b : Fin M, if b ≠ a then quatModPower q (mods b) else 0)) • q k⟫))
      0 := by
  have hc := quatCartesianEnergy_hasDerivAt_line Q hQ q v
  have hl : HasDerivAt (fun t : ℝ => ∑ k, landau (μ k) (g k) (s k) (‖q k + t • v k‖ ^ 2))
      (∑ k, -(landauGain (μ k) (g k) (s k) (‖q k‖ ^ 2) * ⟪v k, q k⟫)) 0 :=
    HasDerivAt.fun_sum (fun k _ => quat_landau_site_hasDerivAt_line (μ k) (g k) (s k) (q k) (v k))
  have hi := quatInhEnergy_hasDerivAt_line lam mods q v
  have htot := (hc.fun_add hl).fun_add hi
  convert htot using 1
  have h1 : -(∑ k, ⟪v k, ∑ j, Q k j * q j⟫)
      + ∑ k, -(landauGain (μ k) (g k) (s k) (‖q k‖ ^ 2) * ⟪v k, q k⟫)
      = -(∑ k, ⟪v k, landauGain (μ k) (g k) (s k) (‖q k‖ ^ 2) • q k + ∑ j, Q k j * q j⟫) := by
    rw [Finset.sum_neg_distrib, ← neg_add, ← Finset.sum_add_distrib]
    congr 1
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [inner_add_right, real_inner_smul_right]
    ring
  have h2 : lam * ∑ a : Fin M, ∑ b : Fin M, (if a < b then
        2 * quatModAlign q v (mods a) * quatModPower q (mods b)
          + quatModPower q (mods a) * (2 * quatModAlign q v (mods b)) else 0)
      = -(∑ a : Fin M, ∑ k ∈ mods a,
          ⟪v k, (-(2 * lam * ∑ b : Fin M, if b ≠ a then quatModPower q (mods b) else 0)) • q k⟫) := by
    have hstep : ∑ a : Fin M, ∑ b : Fin M, (if a < b then
          2 * quatModAlign q v (mods a) * quatModPower q (mods b)
            + quatModPower q (mods a) * (2 * quatModAlign q v (mods b)) else 0)
        = 2 * ∑ a : Fin M, ∑ b : Fin M, (if a < b then
          quatModAlign q v (mods a) * quatModPower q (mods b)
            + quatModPower q (mods a) * quatModAlign q v (mods b) else 0) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun b _ => ?_
      split_ifs <;> ring
    rw [hstep, pair_sum_symm (fun a => quatModAlign q v (mods a)) (fun a => quatModPower q (mods a))]
    rw [← mul_assoc, Finset.mul_sum, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    unfold quatModAlign
    rw [← Finset.sum_neg_distrib]
    set P_other : ℝ := ∑ b : Fin M, if b ≠ a then quatModPower q (mods b) else 0
    have hlhs : lam * 2 * ((∑ k ∈ mods a, ⟪q k, v k⟫) * P_other)
        = ∑ k ∈ mods a, (lam * 2 * P_other) * ⟪q k, v k⟫ := by
      rw [← Finset.mul_sum]; ring
    rw [hlhs]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [real_inner_smul_right, real_inner_comm (v k) (q k)]
    ring
  linarith

/-- Explicit `(star (v k) * drift_k).re` form of `quatSLBody_hasDerivAt_line`, matching the syntactic shape of
`MotherSpine.complexSLBody_hasDerivAt_line`. -/
theorem quatSLBody_hasDerivAt_line_starRe (Q : Fin n → Fin n → ℍ) (hQ : ∀ i j, Q j i = star (Q i j))
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatSLBodyEnergy Q μ g s lam mods (fun i => q i + t • v i))
      (-(∑ k, (star (v k) * (landauGain (μ k) (g k) (s k) (‖q k‖ ^ 2) • q k + ∑ j, Q k j * q j)).re)
       - (∑ a : Fin M, ∑ k ∈ mods a,
           (star (v k) * ((-(2 * lam * ∑ b : Fin M, if b ≠ a then quatModPower q (mods b) else 0)) • q k)).re))
      0 := by
  simpa only [quat_re_star_mul_eq_inner] using quatSLBody_hasDerivAt_line Q hQ μ g s lam mods q v

/-! ## Part 4: `ℂ ↪ ℍ` Body Unification (`complexSLBodyEnergy` sits inside `quatSLBodyEnergy`) -/

/-- Canonical embedding of `ℂ` into the `(1, i)` subalgebra of `ℍ`: `z ↦ z.re + z.im · i`. -/
def embedComplexToQuat (z : ℂ) : ℍ := ⟨z.re, z.im, 0, 0⟩

theorem embedComplexToQuat_mul (a b : ℂ) :
    embedComplexToQuat (a * b) = embedComplexToQuat a * embedComplexToQuat b := by
  ext <;> simp [embedComplexToQuat, Complex.mul_re, Complex.mul_im]

theorem embedComplexToQuat_star (z : ℂ) :
    embedComplexToQuat ((starRingEnd ℂ) z) = star (embedComplexToQuat z) := by
  ext <;> simp [embedComplexToQuat]

theorem embedComplexToQuat_normSq (z : ℂ) :
    Quaternion.normSq (embedComplexToQuat z) = Complex.normSq z := by
  simp [embedComplexToQuat, Quaternion.normSq_def', Complex.normSq_apply]
  ring

theorem embedComplexToQuat_norm_sq (z : ℂ) :
    ‖embedComplexToQuat z‖ ^ 2 = ‖z‖ ^ 2 := by
  rw [← quat_normSq_eq_sq_norm, Complex.sq_norm, embedComplexToQuat_normSq]

/-- **PHASE-INSIDE-FRAME BODY UNIFICATION.** Embedding any complex coupling `C` and state `w` into `ℍ` via
`embedComplexToQuat` makes `quatSLBodyEnergy` equal `MotherSpine.complexSLBodyEnergy` identically. -/
theorem quatSLBodyEnergy_embed_eq_complex (C : Fin n → Fin n → ℂ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (w : Fin n → ℂ) :
    quatSLBodyEnergy (fun i j => embedComplexToQuat (C i j)) μ g s lam mods (fun i => embedComplexToQuat (w i))
      = complexSLBodyEnergy C μ g s lam mods w := by
  unfold quatSLBodyEnergy complexSLBodyEnergy quatCartesianEnergy cartesianEnergy quatInhEnergy inhEnergy
  congr 1
  · congr 1
    · congr 1
      rw [Complex.re_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Complex.re_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [← embedComplexToQuat_star, ← embedComplexToQuat_mul, ← embedComplexToQuat_mul]
      rfl
    · refine Finset.sum_congr rfl fun k _ => ?_
      rw [embedComplexToQuat_norm_sq]
  · congr 1
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
    split_ifs
    · have hp : ∀ m : Finset (Fin n),
          quatModPower (fun i => embedComplexToQuat (w i)) m = modPower w m := by
        intro m
        unfold quatModPower modPower
        refine Finset.sum_congr rfl fun k _ => embedComplexToQuat_normSq (w k)
      rw [hp, hp]
    · rfl

/-! ## Part 5: Extended Body Learning-Path Energy (Drive + Frozen Inhibition + Binary-Reward Nudges) -/

/-- Linear sensory clamp drive energy: `E_drive(d, q) = -∑_i ⟪d_i, q_i⟫`. -/
noncomputable def quatDriveEnergy (d q : Fin n → ℍ) : ℝ :=
  -∑ i, ⟪d i, q i⟫

/-- Equivalent `(star (d i) * q i).re` form of `quatDriveEnergy`. -/
theorem quatDriveEnergy_eq_starRe (d q : Fin n → ℍ) :
    quatDriveEnergy d q = -∑ i, (star (d i) * q i).re := by
  unfold quatDriveEnergy
  congr 1
  refine Finset.sum_congr rfl fun i _ => (quat_re_star_mul_eq_inner (d i) (q i)).symm

/-- Affine line expansion of `quatDriveEnergy` along `q + t • v`. -/
theorem quatDriveEnergy_line (d q v : Fin n → ℍ) (t : ℝ) :
    quatDriveEnergy d (fun i => q i + t • v i)
      = quatDriveEnergy d q + t * (-∑ i, ⟪d i, v i⟫) := by
  unfold quatDriveEnergy
  have hsum : (∑ i, ⟪d i, q i + t • v i⟫) = (∑ i, ⟪d i, q i⟫) + t * (∑ i, ⟪d i, v i⟫) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [inner_add_right, real_inner_smul_right]
  rw [hsum]
  ring

/-- Directional derivative of `quatDriveEnergy` along `v` at `t = 0` is `-∑ i, ⟪d i, v i⟫` (gradient `-d`). -/
theorem quatDriveEnergy_hasDerivAt_line (d q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatDriveEnergy d (fun i => q i + t • v i))
      (-∑ i, ⟪d i, v i⟫) 0 := by
  have h : (fun t : ℝ => quatDriveEnergy d (fun i => q i + t • v i))
      = fun t : ℝ => quatDriveEnergy d q + t * (-∑ i, ⟪d i, v i⟫) := by
    funext t; exact quatDriveEnergy_line d q v t
  rw [h]
  simpa using (((hasDerivAt_id (0 : ℝ)).mul_const (-∑ i, ⟪d i, v i⟫)).const_add (quatDriveEnergy d q))

/-- Frozen-inhibition linear shift energy: `E_inh_frozen(inh, q) = (1/2) * ∑_i inh_i * normSq(q_i)`. -/
noncomputable def quatFrozenInhEnergy (inh : Fin n → ℝ) (q : Fin n → ℍ) : ℝ :=
  (1 / 2 : ℝ) * ∑ i, inh i * Quaternion.normSq (q i)

/-- For `inh_i ≥ 0` on every site, `quatFrozenInhEnergy inh q ≥ 0`. -/
theorem quatFrozenInhEnergy_nonneg {inh : Fin n → ℝ} (hinh : ∀ i, 0 ≤ inh i) (q : Fin n → ℍ) :
    0 ≤ quatFrozenInhEnergy inh q := by
  unfold quatFrozenInhEnergy
  apply mul_nonneg (by norm_num)
  refine Finset.sum_nonneg fun i _ => mul_nonneg (hinh i) ?_
  rw [quat_normSq_eq_sq_norm]
  exact sq_nonneg _

/-- Quadratic line expansion of `quatFrozenInhEnergy` along `q + t • v`. -/
theorem quatFrozenInhEnergy_line (inh : Fin n → ℝ) (q v : Fin n → ℍ) (t : ℝ) :
    quatFrozenInhEnergy inh (fun i => q i + t • v i)
      = quatFrozenInhEnergy inh q + t * (∑ i, inh i * ⟪q i, v i⟫) + t ^ 2 * quatFrozenInhEnergy inh v := by
  unfold quatFrozenInhEnergy
  have hsum : (∑ i, inh i * Quaternion.normSq (q i + t • v i))
      = (∑ i, inh i * Quaternion.normSq (q i))
        + 2 * t * (∑ i, inh i * ⟪q i, v i⟫)
        + t ^ 2 * (∑ i, inh i * Quaternion.normSq (v i)) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [quat_normSq_line]
    ring
  rw [hsum]
  ring

/-- Directional derivative of `quatFrozenInhEnergy` along `v` at `t = 0` is `∑ i, inh i * ⟪q i, v i⟫`
(gradient `inh_i • q_i`, drift `-inh_i • q_i`). -/
theorem quatFrozenInhEnergy_hasDerivAt_line (inh : Fin n → ℝ) (q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatFrozenInhEnergy inh (fun i => q i + t • v i))
      (∑ i, inh i * ⟪q i, v i⟫) 0 := by
  have h : (fun t : ℝ => quatFrozenInhEnergy inh (fun i => q i + t • v i))
      = fun t : ℝ => quatFrozenInhEnergy inh q + t * (∑ i, inh i * ⟪q i, v i⟫)
          + t ^ 2 * quatFrozenInhEnergy inh v := by
    funext t; exact quatFrozenInhEnergy_line inh q v t
  rw [h]
  have h1 := (((hasDerivAt_id (0 : ℝ)).mul_const (∑ i, inh i * ⟪q i, v i⟫)).const_add
    (quatFrozenInhEnergy inh q)).fun_add ((hasDerivAt_pow 2 (0 : ℝ)).mul_const (quatFrozenInhEnergy inh v))
  convert h1 using 1
  simp

/-- Exact equivalence with `mu_tot = mu_eff - frozen_inh` in `su2_organism.py::_relax_full_body`:
shifting the Landau linear parameter `μ ↦ μ - inh` adds `quatFrozenInhEnergy inh q` identically. -/
theorem landau_shift_eq_add_frozenInh (μ inh g s : Fin n → ℝ) (q : Fin n → ℍ) :
    (∑ k, landau (μ k - inh k) (g k) (s k) (‖q k‖ ^ 2))
      = (∑ k, landau (μ k) (g k) (s k) (‖q k‖ ^ 2)) + quatFrozenInhEnergy inh q := by
  unfold quatFrozenInhEnergy landau
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [quat_normSq_eq_sq_norm]
  ring

/-- **Reward = 1 Attraction Loss (`L_+`) on a mouth subset `mouth : Finset (Fin n)`:**
`L_+(mouth, c, q) = (1/2) * ∑_{i ∈ mouth} ‖q_i - c_i‖²`. -/
noncomputable def quatMouthRewardPosLoss (mouth : Finset (Fin n)) (c q : Fin n → ℍ) : ℝ :=
  (1 / 2 : ℝ) * ∑ i ∈ mouth, Quaternion.normSq (q i - c i)

/-- **Reward = 1 Attraction Loss (`L_+`) over all sites:**
`L_+(c, q) = (1/2) * ∑_i ‖q_i - c_i‖²`. -/
noncomputable def quatRewardPosLoss (c q : Fin n → ℍ) : ℝ :=
  (1 / 2 : ℝ) * ∑ i, Quaternion.normSq (q i - c i)

theorem quatMouthRewardPosLoss_univ (c q : Fin n → ℍ) :
    quatMouthRewardPosLoss Finset.univ c q = quatRewardPosLoss c q := rfl

theorem quatMouthRewardPosLoss_nonneg (mouth : Finset (Fin n)) (c q : Fin n → ℍ) :
    0 ≤ quatMouthRewardPosLoss mouth c q := by
  unfold quatMouthRewardPosLoss
  apply mul_nonneg (by norm_num)
  refine Finset.sum_nonneg fun i _ => ?_
  rw [quat_normSq_eq_sq_norm]
  exact sq_nonneg _

theorem quatRewardPosLoss_nonneg (c q : Fin n → ℍ) :
    0 ≤ quatRewardPosLoss c q :=
  quatMouthRewardPosLoss_nonneg Finset.univ c q

/-- Quadratic line expansion of `quatMouthRewardPosLoss` along `q + t • v`. -/
theorem quatMouthRewardPosLoss_line (mouth : Finset (Fin n)) (c q v : Fin n → ℍ) (t : ℝ) :
    quatMouthRewardPosLoss mouth c (fun i => q i + t • v i)
      = quatMouthRewardPosLoss mouth c q
        + t * (∑ i ∈ mouth, ⟪q i - c i, v i⟫)
        + t ^ 2 * ((1 / 2 : ℝ) * ∑ i ∈ mouth, Quaternion.normSq (v i)) := by
  unfold quatMouthRewardPosLoss
  have hsum : (∑ i ∈ mouth, Quaternion.normSq (q i + t • v i - c i))
      = (∑ i ∈ mouth, Quaternion.normSq (q i - c i))
        + 2 * t * (∑ i ∈ mouth, ⟪q i - c i, v i⟫)
        + t ^ 2 * (∑ i ∈ mouth, Quaternion.normSq (v i)) := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    have hrearr : q i + t • v i - c i = (q i - c i) + t • v i := by abel
    rw [hrearr, quat_normSq_line]
  rw [hsum]
  ring

/-- Directional derivative of `quatMouthRewardPosLoss` along `v` at `t = 0` is `∑ i ∈ mouth, ⟪q i - c i, v i⟫`
(gradient `q_i - c_i` on `mouth`). -/
theorem quatMouthRewardPosLoss_hasDerivAt_line (mouth : Finset (Fin n)) (c q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatMouthRewardPosLoss mouth c (fun i => q i + t • v i))
      (∑ i ∈ mouth, ⟪q i - c i, v i⟫) 0 := by
  have h : (fun t : ℝ => quatMouthRewardPosLoss mouth c (fun i => q i + t • v i))
      = fun t : ℝ => quatMouthRewardPosLoss mouth c q + t * (∑ i ∈ mouth, ⟪q i - c i, v i⟫)
          + t ^ 2 * ((1 / 2 : ℝ) * ∑ i ∈ mouth, Quaternion.normSq (v i)) := by
    funext t; exact quatMouthRewardPosLoss_line mouth c q v t
  rw [h]
  have h1 := (((hasDerivAt_id (0 : ℝ)).mul_const (∑ i ∈ mouth, ⟪q i - c i, v i⟫)).const_add
    (quatMouthRewardPosLoss mouth c q)).fun_add
    ((hasDerivAt_pow 2 (0 : ℝ)).mul_const ((1 / 2 : ℝ) * ∑ i ∈ mouth, Quaternion.normSq (v i)))
  convert h1 using 1
  simp

/-- Directional derivative of `quatRewardPosLoss` along `v` at `t = 0` is `∑ i, ⟪q i - c i, v i⟫` (gradient `q - c`). -/
theorem quatRewardPosLoss_hasDerivAt_line (c q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatRewardPosLoss c (fun i => q i + t • v i))
      (∑ i, ⟪q i - c i, v i⟫) 0 :=
  quatMouthRewardPosLoss_hasDerivAt_line Finset.univ c q v

/-- **Reward = 0 Contrastive Anti-Alignment Loss (`L_-`) on a mouth subset `mouth : Finset (Fin n)`:**
`L_-(mouth, η, c, q) = η * ∑_{i ∈ mouth} ⟪q_i, c_i⟫`. -/
noncomputable def quatMouthRewardNegLoss (mouth : Finset (Fin n)) (η : ℝ) (c q : Fin n → ℍ) : ℝ :=
  η * ∑ i ∈ mouth, ⟪q i, c i⟫

/-- **Reward = 0 Contrastive Anti-Alignment Loss (`L_-`) over all sites:**
`L_-(η, c, q) = η * ∑_i ⟪q_i, c_i⟫`. -/
noncomputable def quatRewardNegLoss (η : ℝ) (c q : Fin n → ℍ) : ℝ :=
  η * ∑ i, ⟪q i, c i⟫

theorem quatMouthRewardNegLoss_univ (η : ℝ) (c q : Fin n → ℍ) :
    quatMouthRewardNegLoss Finset.univ η c q = quatRewardNegLoss η c q := rfl

/-- Affine line expansion of `quatMouthRewardNegLoss` along `q + t • v`. -/
theorem quatMouthRewardNegLoss_line (mouth : Finset (Fin n)) (η : ℝ) (c q v : Fin n → ℍ) (t : ℝ) :
    quatMouthRewardNegLoss mouth η c (fun i => q i + t • v i)
      = quatMouthRewardNegLoss mouth η c q + t * (η * ∑ i ∈ mouth, ⟪c i, v i⟫) := by
  unfold quatMouthRewardNegLoss
  have hsum : (∑ i ∈ mouth, ⟪q i + t • v i, c i⟫)
      = (∑ i ∈ mouth, ⟪q i, c i⟫) + t * (∑ i ∈ mouth, ⟪c i, v i⟫) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [inner_add_left, real_inner_smul_left, real_inner_comm (v i) (c i)]
  rw [hsum]
  ring

/-- Directional derivative of `quatMouthRewardNegLoss` along `v` at `t = 0` is `η * ∑ i ∈ mouth, ⟪c i, v i⟫`
(gradient `η • c_i` on `mouth`). -/
theorem quatMouthRewardNegLoss_hasDerivAt_line (mouth : Finset (Fin n)) (η : ℝ) (c q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatMouthRewardNegLoss mouth η c (fun i => q i + t • v i))
      (η * ∑ i ∈ mouth, ⟪c i, v i⟫) 0 := by
  have h : (fun t : ℝ => quatMouthRewardNegLoss mouth η c (fun i => q i + t • v i))
      = fun t : ℝ => quatMouthRewardNegLoss mouth η c q + t * (η * ∑ i ∈ mouth, ⟪c i, v i⟫) := by
    funext t; exact quatMouthRewardNegLoss_line mouth η c q v t
  rw [h]
  simpa using (((hasDerivAt_id (0 : ℝ)).mul_const (η * ∑ i ∈ mouth, ⟪c i, v i⟫)).const_add
    (quatMouthRewardNegLoss mouth η c q))

/-- Directional derivative of `quatRewardNegLoss` along `v` at `t = 0` is `η * ∑ i, ⟪c i, v i⟫` (gradient `η • c`). -/
theorem quatRewardNegLoss_hasDerivAt_line (η : ℝ) (c q v : Fin n → ℍ) :
    HasDerivAt (fun t : ℝ => quatRewardNegLoss η c (fun i => q i + t • v i))
      (η * ∑ i, ⟪c i, v i⟫) 0 :=
  quatMouthRewardNegLoss_hasDerivAt_line Finset.univ η c q v

/-- Extended free (unnudged) driven-inhibited quaternion body energy:
`E_free(Q, d, inh, q) = quatSLBodyEnergy Q μ g s lam mods q + quatDriveEnergy d q + quatFrozenInhEnergy inh q`. -/
noncomputable def quatExtendedFreeEnergy (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ) (q : Fin n → ℍ) : ℝ :=
  quatSLBodyEnergy Q μ g s lam mods q + quatDriveEnergy d q + quatFrozenInhEnergy inh q

/-- Full extended driven-inhibited-nudged quaternion energy for body EP relaxation:
`E_ext(Q, d, inh, β, L, q) = quatSLBodyEnergy Q μ g s lam mods q + quatDriveEnergy d q + quatFrozenInhEnergy inh q + β * L q`. -/
noncomputable def quatExtendedTotalEnergy (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (β : ℝ) (L : (Fin n → ℍ) → ℝ) (q : Fin n → ℍ) : ℝ :=
  quatExtendedFreeEnergy Q μ g s lam mods d inh q + β * L q

/-- **FULL EXTENDED DIRECTIONAL GRADIENT (GENERAL LOSS `L`).**
For every quaternion-Hermitian `Q`, Landau parameters `(μ, g, s)`, between-module inhibition `(lam, mods)`,
linear clamp drive `d`, frozen inhibition shift `inh`, nudge `β`, and loss `L` with directional derivative
`dL` along `v`, the directional derivative of `quatExtendedTotalEnergy` at `t = 0` equals minus the Euclidean
inner product of `v` with the exact driven-inhibited Landau + `Q q` drift (with shifted `μ - inh`), plus the
`quatInhEnergy` force, plus `β * dL`. -/
theorem quatExtendedTotalEnergy_hasDerivAt_line (Q : Fin n → Fin n → ℍ)
    (hQ : ∀ i j, Q j i = star (Q i j)) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (β : ℝ) (L : (Fin n → ℍ) → ℝ) (q v : Fin n → ℍ) {dL : ℝ}
    (hL : HasDerivAt (fun t : ℝ => L (fun i => q i + t • v i)) dL 0) :
    HasDerivAt (fun t : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh β L (fun i => q i + t • v i))
      (-(∑ k, ⟪v k, landauGain (μ k - inh k) (g k) (s k) (‖q k‖ ^ 2) • q k + d k + ∑ j, Q k j * q j⟫)
       - (∑ a : Fin M, ∑ k ∈ mods a,
           ⟪v k, (-(2 * lam * ∑ b : Fin M, if b ≠ a then quatModPower q (mods b) else 0)) • q k⟫)
       + β * dL) 0 := by
  have hb := quatSLBody_hasDerivAt_line Q hQ μ g s lam mods q v
  have hd := quatDriveEnergy_hasDerivAt_line d q v
  have hi := quatFrozenInhEnergy_hasDerivAt_line inh q v
  have hloss := hL.const_mul β
  have htot := ((hb.fun_add hd).fun_add hi).fun_add hloss
  convert htot using 1
  have hcombine :
      -(∑ k, ⟪v k, landauGain (μ k) (g k) (s k) (‖q k‖ ^ 2) • q k + ∑ j, Q k j * q j⟫)
        + (-∑ k, ⟪d k, v k⟫) + (∑ k, inh k * ⟪q k, v k⟫)
      = -(∑ k, ⟪v k, landauGain (μ k - inh k) (g k) (s k) (‖q k‖ ^ 2) • q k + d k + ∑ j, Q k j * q j⟫) := by
    have hneg : -(∑ k, ⟪v k, landauGain (μ k) (g k) (s k) (‖q k‖ ^ 2) • q k + ∑ j, Q k j * q j⟫)
        + (-∑ k, ⟪d k, v k⟫) + (∑ k, inh k * ⟪q k, v k⟫)
        = -(∑ k, (⟪v k, landauGain (μ k) (g k) (s k) (‖q k‖ ^ 2) • q k + ∑ j, Q k j * q j⟫
            + ⟪d k, v k⟫ - inh k * ⟪q k, v k⟫)) := by
      simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib]
      ring
    rw [hneg]
    congr 1
    refine Finset.sum_congr rfl fun k _ => ?_
    unfold landauGain
    rw [inner_add_right, inner_add_right, inner_add_right, real_inner_smul_right, real_inner_smul_right,
      real_inner_comm (d k) (v k), real_inner_comm (q k) (v k)]
    ring
  linarith

/-- Site-wise ETD2 drift vector for Reward = 1 (`L_+`) relaxation on `mouth` (with `lam = 0`,
matching the unsplit vector field `f(q)` in `su2_organism.py::_nb_relax_full_body`). -/
noncomputable def quatExtendedPosDrift (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (d : Fin n → ℍ) (inh : Fin n → ℝ) (mouth : Finset (Fin n)) (β : ℝ) (c q : Fin n → ℍ) (k : Fin n) : ℍ :=
  landauGain (μ k - inh k) (g k) (s k) (‖q k‖ ^ 2) • q k + d k + ∑ j, Q k j * q j
    - (if k ∈ mouth then β • (q k - c k) else 0)

/-- Site-wise ETD2 drift vector for Reward = 0 (`L_-`) relaxation on `mouth` (with `lam = 0`,
matching the unsplit vector field `f(q)` in `su2_organism.py::_nb_relax_full_body`). -/
noncomputable def quatExtendedNegDrift (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (d : Fin n → ℍ) (inh : Fin n → ℝ) (mouth : Finset (Fin n)) (β η : ℝ) (c q : Fin n → ℍ) (k : Fin n) : ℍ :=
  landauGain (μ k - inh k) (g k) (s k) (‖q k‖ ^ 2) • q k + d k + ∑ j, Q k j * q j
    - (if k ∈ mouth then (β * η) • c k else 0)

/-- **BODY REWARD = 1 (`L_+`) GRADIENT FLOW IDENTITY (`su2_organism.py::_nb_relax_full_body`).**
At `lam = 0` (frozen inhibition `inh`), the directional derivative of `quatExtendedTotalEnergy` with
`L = quatMouthRewardPosLoss mouth c` is `-∑ k, ⟪v k, quatExtendedPosDrift ... k⟫`. -/
theorem quatExtendedTotalEnergy_pos_hasDerivAt_line (Q : Fin n → Fin n → ℍ)
    (hQ : ∀ i j, Q j i = star (Q i j)) (μ g s : Fin n → ℝ)
    (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (β : ℝ) (c q v : Fin n → ℍ) :
    HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy Q μ g s 0 mods d inh β (quatMouthRewardPosLoss mouth c)
        (fun i => q i + t • v i))
      (-(∑ k, ⟪v k, quatExtendedPosDrift Q μ g s d inh mouth β c q k⟫)) 0 := by
  have h := quatExtendedTotalEnergy_hasDerivAt_line Q hQ μ g s 0 mods d inh β
    (quatMouthRewardPosLoss mouth c) q v (quatMouthRewardPosLoss_hasDerivAt_line mouth c q v)
  convert h using 1
  have hinh0 : (∑ a : Fin M, ∑ k ∈ mods a,
      ⟪v k, (-(2 * (0 : ℝ) * ∑ b : Fin M, if b ≠ a then quatModPower q (mods b) else 0)) • q k⟫) = 0 := by
    simp
  rw [hinh0, sub_zero]
  have hnudge : β * ∑ i ∈ mouth, ⟪q i - c i, v i⟫
      = ∑ k : Fin n, ⟪v k, if k ∈ mouth then β • (q k - c k) else 0⟫ := by
    rw [Finset.mul_sum]
    have hite : (∑ k : Fin n, ⟪v k, if k ∈ mouth then β • (q k - c k) else 0⟫)
        = ∑ k : Fin n, if k ∈ mouth then β * ⟪q k - c k, v k⟫ else 0 := by
      refine Finset.sum_congr rfl fun k _ => ?_
      split_ifs
      · rw [real_inner_smul_right, real_inner_comm]
      · simp
    rw [hite, Finset.sum_ite_mem, Finset.univ_inter]
  rw [hnudge]
  unfold quatExtendedPosDrift
  simp only [inner_sub_right, Finset.sum_sub_distrib]
  ring

/-- **BODY REWARD = 0 (`L_-`) GRADIENT FLOW IDENTITY (`su2_organism.py::_nb_relax_full_body`).**
At `lam = 0` (frozen inhibition `inh`), the directional derivative of `quatExtendedTotalEnergy` with
`L = quatMouthRewardNegLoss mouth η c` is `-∑ k, ⟪v k, quatExtendedNegDrift ... k⟫`. -/
theorem quatExtendedTotalEnergy_neg_hasDerivAt_line (Q : Fin n → Fin n → ℍ)
    (hQ : ∀ i j, Q j i = star (Q i j)) (μ g s : Fin n → ℝ)
    (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (β η : ℝ) (c q v : Fin n → ℍ) :
    HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy Q μ g s 0 mods d inh β (quatMouthRewardNegLoss mouth η c)
        (fun i => q i + t • v i))
      (-(∑ k, ⟪v k, quatExtendedNegDrift Q μ g s d inh mouth β η c q k⟫)) 0 := by
  have h := quatExtendedTotalEnergy_hasDerivAt_line Q hQ μ g s 0 mods d inh β
    (quatMouthRewardNegLoss mouth η c) q v (quatMouthRewardNegLoss_hasDerivAt_line mouth η c q v)
  convert h using 1
  have hinh0 : (∑ a : Fin M, ∑ k ∈ mods a,
      ⟪v k, (-(2 * (0 : ℝ) * ∑ b : Fin M, if b ≠ a then quatModPower q (mods b) else 0)) • q k⟫) = 0 := by
    simp
  rw [hinh0, sub_zero]
  have hnudge : β * (η * ∑ i ∈ mouth, ⟪c i, v i⟫)
      = ∑ k : Fin n, ⟪v k, if k ∈ mouth then (β * η) • c k else 0⟫ := by
    rw [← mul_assoc, Finset.mul_sum]
    have hite : (∑ k : Fin n, ⟪v k, if k ∈ mouth then (β * η) • c k else 0⟫)
        = ∑ k : Fin n, if k ∈ mouth then (β * η) * ⟪c k, v k⟫ else 0 := by
      refine Finset.sum_congr rfl fun k _ => ?_
      split_ifs
      · rw [real_inner_smul_right, real_inner_comm]
      · simp
    rw [hite, Finset.sum_ite_mem, Finset.univ_inter]
  rw [hnudge]
  unfold quatExtendedNegDrift
  simp only [inner_sub_right, Finset.sum_sub_distrib]
  ring

/-- Stationarity of `quatExtendedTotalEnergy` (Reward = 1, `lam = 0`) is equivalent to the exact
pointwise ETD2 fixed-point equation `quatExtendedPosDrift ... k = 0` at every site `k`. -/
theorem quatExtended_pos_stationary_iff_drift_zero (Q : Fin n → Fin n → ℍ)
    (hQ : ∀ i j, Q j i = star (Q i j)) (μ g s : Fin n → ℝ)
    (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (β : ℝ) (c q : Fin n → ℍ) :
    (∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy Q μ g s 0 mods d inh β (quatMouthRewardPosLoss mouth c)
        (fun i => q i + t • v i)) 0 0)
      ↔ (∀ k : Fin n, quatExtendedPosDrift Q μ g s d inh mouth β c q k = 0) := by
  constructor
  · intro hstat k
    let v : Fin n → ℍ := fun i => if i = k then quatExtendedPosDrift Q μ g s d inh mouth β c q k else 0
    have h1 := hstat v
    have h2 := quatExtendedTotalEnergy_pos_hasDerivAt_line Q hQ μ g s mods d inh mouth β c q v
    have heq : (0 : ℝ) = -(∑ i, ⟪v i, quatExtendedPosDrift Q μ g s d inh mouth β c q i⟫) := h1.unique h2
    have hsingle : (∑ i, ⟪v i, quatExtendedPosDrift Q μ g s d inh mouth β c q i⟫)
        = ⟪quatExtendedPosDrift Q μ g s d inh mouth β c q k,
           quatExtendedPosDrift Q μ g s d inh mouth β c q k⟫ := by
      rw [Finset.sum_eq_single k]
      · simp [v]
      · intro i _ hik; simp [v, hik]
      · intro h; exact absurd (Finset.mem_univ k) h
    rw [hsingle, real_inner_self_eq_norm_sq] at heq
    have hnsq : ‖quatExtendedPosDrift Q μ g s d inh mouth β c q k‖ ^ 2 = 0 := by linarith
    exact norm_eq_zero.mp (sq_eq_zero_iff.mp hnsq)
  · intro hzero v
    have h := quatExtendedTotalEnergy_pos_hasDerivAt_line Q hQ μ g s mods d inh mouth β c q v
    simpa [hzero] using h

/-- Stationarity of `quatExtendedTotalEnergy` (Reward = 0, `lam = 0`) is equivalent to the exact
pointwise ETD2 fixed-point equation `quatExtendedNegDrift ... k = 0` at every site `k`. -/
theorem quatExtended_neg_stationary_iff_drift_zero (Q : Fin n → Fin n → ℍ)
    (hQ : ∀ i j, Q j i = star (Q i j)) (μ g s : Fin n → ℝ)
    (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (β η : ℝ) (c q : Fin n → ℍ) :
    (∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy Q μ g s 0 mods d inh β (quatMouthRewardNegLoss mouth η c)
        (fun i => q i + t • v i)) 0 0)
      ↔ (∀ k : Fin n, quatExtendedNegDrift Q μ g s d inh mouth β η c q k = 0) := by
  constructor
  · intro hstat k
    let v : Fin n → ℍ := fun i => if i = k then quatExtendedNegDrift Q μ g s d inh mouth β η c q k else 0
    have h1 := hstat v
    have h2 := quatExtendedTotalEnergy_neg_hasDerivAt_line Q hQ μ g s mods d inh mouth β η c q v
    have heq : (0 : ℝ) = -(∑ i, ⟪v i, quatExtendedNegDrift Q μ g s d inh mouth β η c q i⟫) := h1.unique h2
    have hsingle : (∑ i, ⟪v i, quatExtendedNegDrift Q μ g s d inh mouth β η c q i⟫)
        = ⟪quatExtendedNegDrift Q μ g s d inh mouth β η c q k,
           quatExtendedNegDrift Q μ g s d inh mouth β η c q k⟫ := by
      rw [Finset.sum_eq_single k]
      · simp [v]
      · intro i _ hik; simp [v, hik]
      · intro h; exact absurd (Finset.mem_univ k) h
    rw [hsingle, real_inner_self_eq_norm_sq] at heq
    have hnsq : ‖quatExtendedNegDrift Q μ g s d inh mouth β η c q k‖ ^ 2 = 0 := by linarith
    exact norm_eq_zero.mp (sq_eq_zero_iff.mp hnsq)
  · intro hzero v
    have h := quatExtendedTotalEnergy_neg_hasDerivAt_line Q hQ μ g s mods d inh mouth β η c q v
    simpa [hzero] using h

/-! ## Part 6: Exact Quaternion EP Envelope & Contrast Theorems (Scellier–Bengio via Schwarz Symmetry) -/

/-! ### 6A. Unconditional `C^∞` smoothness of all polynomial quaternion energy terms -/

private theorem contDiff_quatNormSq_coord (i : Fin n) :
    ContDiff ℝ (⊤ : ℕ∞) (fun q : Fin n → ℍ => Quaternion.normSq (q i)) := by
  have heq : (fun q : Fin n → ℍ => Quaternion.normSq (q i)) = fun q => ⟪q i, q i⟫ := by
    funext q; exact (Quaternion.inner_self (q i)).symm
  rw [heq]
  exact (contDiff_apply ℝ ℍ i).inner ℝ (contDiff_apply ℝ ℍ i)

private theorem contDiff_quatNormSq_sq_coord (i : Fin n) :
    ContDiff ℝ (⊤ : ℕ∞) (fun q : Fin n → ℍ => ‖q i‖ ^ 2) := by
  have heq : (fun q : Fin n → ℍ => ‖q i‖ ^ 2) = fun q => Quaternion.normSq (q i) := by
    funext q; exact (quat_normSq_eq_sq_norm (q i)).symm
  rw [heq]
  exact contDiff_quatNormSq_coord i

theorem contDiff_quatCartesianEnergy (Q : Fin n → Fin n → ℍ) :
    ContDiff ℝ (⊤ : ℕ∞) (quatCartesianEnergy Q) := by
  have heq : quatCartesianEnergy Q = fun q => -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪q i, Q i j * q j⟫ := by
    funext q; exact quatCartesianEnergy_eq_inner Q q
  rw [heq]
  refine contDiff_const.mul (ContDiff.sum fun i _ => ContDiff.sum fun j _ => ?_)
  exact (contDiff_apply ℝ ℍ i).inner ℝ (contDiff_const.mul (contDiff_apply ℝ ℍ j))

theorem contDiff_quatInhEnergy (lam : ℝ) (mods : Fin M → Finset (Fin n)) :
    ContDiff ℝ (⊤ : ℕ∞) (quatInhEnergy lam mods) := by
  unfold quatInhEnergy quatModPower
  refine contDiff_const.mul (ContDiff.sum fun a _ => ContDiff.sum fun b _ => ?_)
  by_cases hab : a < b
  · simp only [if_pos hab]
    exact (ContDiff.sum fun k _ => contDiff_quatNormSq_coord k).mul
      (ContDiff.sum fun k _ => contDiff_quatNormSq_coord k)
  · simp only [if_neg hab]
    exact contDiff_const

theorem contDiff_quatSLBodyEnergy (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) :
    ContDiff ℝ (⊤ : ℕ∞) (quatSLBodyEnergy Q μ g s lam mods) := by
  unfold quatSLBodyEnergy landau
  refine ((contDiff_quatCartesianEnergy Q).add (ContDiff.sum fun k _ => ?_)).add
    (contDiff_quatInhEnergy lam mods)
  have hr := contDiff_quatNormSq_sq_coord k
  exact ((contDiff_const.mul hr).sub (contDiff_const.mul (hr.pow 2))).add
    (contDiff_const.mul (hr.pow 3))

theorem contDiff_quatDriveEnergy (d : Fin n → ℍ) :
    ContDiff ℝ (⊤ : ℕ∞) (quatDriveEnergy d) := by
  unfold quatDriveEnergy
  exact (ContDiff.sum fun i _ => contDiff_const.inner ℝ (contDiff_apply ℝ ℍ i)).neg

theorem contDiff_quatFrozenInhEnergy (inh : Fin n → ℝ) :
    ContDiff ℝ (⊤ : ℕ∞) (quatFrozenInhEnergy inh) := by
  unfold quatFrozenInhEnergy
  exact contDiff_const.mul (ContDiff.sum fun i _ => contDiff_const.mul (contDiff_quatNormSq_coord i))

theorem contDiff_quatExtendedFreeEnergy (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ) :
    ContDiff ℝ (⊤ : ℕ∞) (quatExtendedFreeEnergy Q μ g s lam mods d inh) :=
  ((contDiff_quatSLBodyEnergy Q μ g s lam mods).add (contDiff_quatDriveEnergy d)).add
    (contDiff_quatFrozenInhEnergy inh)

theorem contDiff_quatMouthRewardPosLoss (mouth : Finset (Fin n)) (c : Fin n → ℍ) :
    ContDiff ℝ (⊤ : ℕ∞) (quatMouthRewardPosLoss mouth c) := by
  unfold quatMouthRewardPosLoss
  refine contDiff_const.mul (ContDiff.sum fun i _ => ?_)
  have heq : (fun q : Fin n → ℍ => Quaternion.normSq (q i - c i)) = fun q => ⟪q i - c i, q i - c i⟫ := by
    funext q; exact (Quaternion.inner_self (q i - c i)).symm
  rw [heq]
  exact ((contDiff_apply ℝ ℍ i).sub contDiff_const).inner ℝ ((contDiff_apply ℝ ℍ i).sub contDiff_const)

theorem contDiff_quatRewardPosLoss (c : Fin n → ℍ) :
    ContDiff ℝ (⊤ : ℕ∞) (quatRewardPosLoss c) :=
  contDiff_quatMouthRewardPosLoss Finset.univ c

theorem contDiff_quatMouthRewardNegLoss (mouth : Finset (Fin n)) (η : ℝ) (c : Fin n → ℍ) :
    ContDiff ℝ (⊤ : ℕ∞) (quatMouthRewardNegLoss mouth η c) := by
  unfold quatMouthRewardNegLoss
  exact contDiff_const.mul (ContDiff.sum fun i _ => (contDiff_apply ℝ ℍ i).inner ℝ contDiff_const)

theorem contDiff_quatRewardNegLoss (η : ℝ) (c : Fin n → ℍ) :
    ContDiff ℝ (⊤ : ℕ∞) (quatRewardNegLoss η c) :=
  contDiff_quatMouthRewardNegLoss Finset.univ η c

/-! ### 6B. Exact Quaternion Envelope Theorems (`β`-nudge and `θ`-coupling directions) -/

private theorem fderiv_eq_zero_of_gateaux_zero {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {f : E → ℝ} {q : E} (hf : DifferentiableAt ℝ f q)
    (hstat : ∀ v : E, HasDerivAt (fun t : ℝ => f (q + t • v)) 0 0) (v : E) :
    fderiv ℝ f q v = 0 := by
  have hline : HasDerivAt (fun t : ℝ => q + t • v) v 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).smul_const v).const_add q
  have hf0 : HasFDerivAt f (fderiv ℝ f q) (q + (0 : ℝ) • v) := by simpa using hf.hasFDerivAt
  have hcomp : HasDerivAt (fun t : ℝ => f (q + t • v)) (fderiv ℝ f q v) 0 :=
    hf0.comp_hasDerivAt 0 hline
  exact hcomp.unique (hstat v)

/-- **EXACT QUATERNION EP ENVELOPE THEOREM (`β`-DIRECTION).**
For any curve `q*(β)` differentiable at `β0` whose value `q*(β0)` is stationary for
`quatExtendedTotalEnergy` at `β0`, the total `β`-derivative of the energy along `q*` equals `L(q*(β0))`:
`d/dβ|_{β = β0} E_ext(Q, d, inh, β, L, q*(β)) = L(q*(β0))`. -/
theorem quatExtendedTotalEnergy_envelope_hasDerivAt (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ → Fin n → ℍ) (β0 : ℝ) {v0 : Fin n → ℍ}
    (hq : HasDerivAt qStar v0 β0)
    (hL : DifferentiableAt ℝ L (qStar β0))
    (hstat : ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh β0 L (fun i => qStar β0 i + t • v i))
      0 0) :
    HasDerivAt (fun β : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh β L (qStar β))
      (L (qStar β0)) β0 := by
  have hFdiff : DifferentiableAt ℝ (quatExtendedFreeEnergy Q μ g s lam mods d inh) (qStar β0) :=
    (contDiff_quatExtendedFreeEnergy Q μ g s lam mods d inh).differentiable (by simp) (qStar β0)
  have hEdiff : DifferentiableAt ℝ (quatExtendedTotalEnergy Q μ g s lam mods d inh β0 L) (qStar β0) :=
    hFdiff.add (hL.const_mul β0)
  have hzero : fderiv ℝ (quatExtendedTotalEnergy Q μ g s lam mods d inh β0 L) (qStar β0) v0 = 0 := by
    refine fderiv_eq_zero_of_gateaux_zero hEdiff ?_ v0
    intro v
    convert hstat v using 1
  have hEsplit : fderiv ℝ (quatExtendedTotalEnergy Q μ g s lam mods d inh β0 L) (qStar β0) v0
      = fderiv ℝ (quatExtendedFreeEnergy Q μ g s lam mods d inh) (qStar β0) v0
        + β0 * fderiv ℝ L (qStar β0) v0 := by
    have hf1 : HasFDerivAt (quatExtendedTotalEnergy Q μ g s lam mods d inh β0 L)
        (fderiv ℝ (quatExtendedFreeEnergy Q μ g s lam mods d inh) (qStar β0)
          + β0 • fderiv ℝ L (qStar β0)) (qStar β0) :=
      hFdiff.hasFDerivAt.add (hL.hasFDerivAt.const_smul β0)
    rw [hf1.fderiv]
    simp
  have hdF : HasDerivAt (fun β => quatExtendedFreeEnergy Q μ g s lam mods d inh (qStar β))
      (fderiv ℝ (quatExtendedFreeEnergy Q μ g s lam mods d inh) (qStar β0) v0) β0 :=
    hFdiff.hasFDerivAt.comp_hasDerivAt β0 hq
  have hdL : HasDerivAt (fun β => L (qStar β)) (fderiv ℝ L (qStar β0) v0) β0 :=
    hL.hasFDerivAt.comp_hasDerivAt β0 hq
  have hdProd : HasDerivAt (fun β : ℝ => β * L (qStar β))
      (1 * L (qStar β0) + β0 * fderiv ℝ L (qStar β0) v0) β0 :=
    (hasDerivAt_id β0).mul hdL
  have htot : HasDerivAt (fun β : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh β L (qStar β))
      (fderiv ℝ (quatExtendedFreeEnergy Q μ g s lam mods d inh) (qStar β0) v0
        + (1 * L (qStar β0) + β0 * fderiv ℝ L (qStar β0) v0)) β0 :=
    hdF.add hdProd
  convert htot using 1
  linarith

/-- Envelope theorem specialized at `β0 = 0`. -/
theorem quatExtendedTotalEnergy_envelope_hasDerivAt_zero (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ → Fin n → ℍ) {v0 : Fin n → ℍ}
    (hq : HasDerivAt qStar v0 0)
    (hL : DifferentiableAt ℝ L (qStar 0))
    (hstat : ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh 0 L (fun i => qStar 0 i + t • v i))
      0 0) :
    HasDerivAt (fun β : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh β L (qStar β))
      (L (qStar 0)) 0 :=
  quatExtendedTotalEnergy_envelope_hasDerivAt Q μ g s lam mods d inh L qStar 0 hq hL hstat

/-- Envelope theorem specialized to Reward = 1 attraction (`L_+`, eliminating the differentiability hypothesis
on `L`; still conditional on `hq` and `hstat`). -/
theorem quatExtendedTotalEnergy_envelope_pos_hasDerivAt (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (c : Fin n → ℍ) (qStar : ℝ → Fin n → ℍ) (β0 : ℝ) {v0 : Fin n → ℍ}
    (hq : HasDerivAt qStar v0 β0)
    (hstat : ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh β0 (quatMouthRewardPosLoss mouth c)
        (fun i => qStar β0 i + t • v i)) 0 0) :
    HasDerivAt
      (fun β : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh β (quatMouthRewardPosLoss mouth c) (qStar β))
      (quatMouthRewardPosLoss mouth c (qStar β0)) β0 :=
  quatExtendedTotalEnergy_envelope_hasDerivAt Q μ g s lam mods d inh
    (quatMouthRewardPosLoss mouth c) qStar β0 hq
    ((contDiff_quatMouthRewardPosLoss mouth c).differentiable (by simp) (qStar β0)) hstat

/-- Envelope theorem specialized to Reward = 0 anti-alignment (`L_-`, eliminating the differentiability
hypothesis on `L`; still conditional on `hq` and `hstat`). -/
theorem quatExtendedTotalEnergy_envelope_neg_hasDerivAt (Q : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (η : ℝ) (c : Fin n → ℍ) (qStar : ℝ → Fin n → ℍ) (β0 : ℝ) {v0 : Fin n → ℍ}
    (hq : HasDerivAt qStar v0 β0)
    (hstat : ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh β0 (quatMouthRewardNegLoss mouth η c)
        (fun i => qStar β0 i + t • v i)) 0 0) :
    HasDerivAt
      (fun β : ℝ => quatExtendedTotalEnergy Q μ g s lam mods d inh β (quatMouthRewardNegLoss mouth η c) (qStar β))
      (quatMouthRewardNegLoss mouth η c (qStar β0)) β0 :=
  quatExtendedTotalEnergy_envelope_hasDerivAt Q μ g s lam mods d inh
    (quatMouthRewardNegLoss mouth η c) qStar β0 hq
    ((contDiff_quatMouthRewardNegLoss mouth η c).differentiable (by simp) (qStar β0)) hstat

/-- **EXACT QUATERNION COUPLING-PARAMETER ENVELOPE THEOREM (`θ`-DIRECTION).**
For any curve `q*(θ)` differentiable at `θ0` whose value `q*(θ0)` is stationary for
`quatExtendedTotalEnergy` under `Q(θ0) = Q + θ0 • Δ`, the total `θ`-derivative of the energy along `q*`
equals `quatCartesianEnergy Δ (q*(θ0)) = -(1/2) * ∑ i, ∑ j, ⟪Δ i j, q*(θ0) i * star (q*(θ0) j)⟫`. -/
theorem quatExtendedTotalEnergy_param_envelope_hasDerivAt (Q Δ : Fin n → Fin n → ℍ)
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n))
    (d : Fin n → ℍ) (inh : Fin n → ℝ) (β : ℝ) (L : (Fin n → ℍ) → ℝ)
    (qStar : ℝ → Fin n → ℍ) (θ0 : ℝ) {v0 : Fin n → ℍ}
    (hq : HasDerivAt qStar v0 θ0)
    (hL : DifferentiableAt ℝ L (qStar θ0))
    (hstat : ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy (fun i j => Q i j + θ0 • Δ i j) μ g s lam mods d inh β L
        (fun i => qStar θ0 i + t • v i)) 0 0) :
    HasDerivAt
      (fun θ : ℝ => quatExtendedTotalEnergy (fun i j => Q i j + θ • Δ i j) μ g s lam mods d inh β L (qStar θ))
      (-(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar θ0 i * star (qStar θ0 j)⟫) θ0 := by
  have hdecomp : ∀ θ : ℝ, ∀ q : Fin n → ℍ,
      quatExtendedTotalEnergy (fun i j => Q i j + θ • Δ i j) μ g s lam mods d inh β L q
        = quatExtendedTotalEnergy Q μ g s lam mods d inh β L q + θ * quatCartesianEnergy Δ q := by
    intro θ q
    unfold quatExtendedTotalEnergy quatExtendedFreeEnergy quatSLBodyEnergy
    rw [quatCartesianEnergy_add_smul_left]
    ring
  have hE0diff : DifferentiableAt ℝ (quatExtendedTotalEnergy Q μ g s lam mods d inh β L) (qStar θ0) :=
    ((contDiff_quatExtendedFreeEnergy Q μ g s lam mods d inh).differentiable (by simp) (qStar θ0)).add
      (hL.const_mul β)
  have hΔdiff : DifferentiableAt ℝ (quatCartesianEnergy Δ) (qStar θ0) :=
    (contDiff_quatCartesianEnergy Δ).differentiable (by simp) (qStar θ0)
  have hEθdiff : DifferentiableAt ℝ
      (quatExtendedTotalEnergy (fun i j => Q i j + θ0 • Δ i j) μ g s lam mods d inh β L) (qStar θ0) := by
    have hfun : quatExtendedTotalEnergy (fun i j => Q i j + θ0 • Δ i j) μ g s lam mods d inh β L
        = fun q => quatExtendedTotalEnergy Q μ g s lam mods d inh β L q + θ0 * quatCartesianEnergy Δ q := by
      funext q; exact hdecomp θ0 q
    rw [hfun]
    exact hE0diff.add (hΔdiff.const_mul θ0)
  have hzero : fderiv ℝ (quatExtendedTotalEnergy (fun i j => Q i j + θ0 • Δ i j) μ g s lam mods d inh β L)
      (qStar θ0) v0 = 0 := by
    refine fderiv_eq_zero_of_gateaux_zero hEθdiff ?_ v0
    intro v
    convert hstat v using 1
  have hEsplit : fderiv ℝ (quatExtendedTotalEnergy (fun i j => Q i j + θ0 • Δ i j) μ g s lam mods d inh β L)
      (qStar θ0) v0
      = fderiv ℝ (quatExtendedTotalEnergy Q μ g s lam mods d inh β L) (qStar θ0) v0
        + θ0 * fderiv ℝ (quatCartesianEnergy Δ) (qStar θ0) v0 := by
    have hfun : quatExtendedTotalEnergy (fun i j => Q i j + θ0 • Δ i j) μ g s lam mods d inh β L
        = fun q => quatExtendedTotalEnergy Q μ g s lam mods d inh β L q + θ0 * quatCartesianEnergy Δ q := by
      funext q; exact hdecomp θ0 q
    have hf1 : HasFDerivAt
        (quatExtendedTotalEnergy (fun i j => Q i j + θ0 • Δ i j) μ g s lam mods d inh β L)
        (fderiv ℝ (quatExtendedTotalEnergy Q μ g s lam mods d inh β L) (qStar θ0)
          + θ0 • fderiv ℝ (quatCartesianEnergy Δ) (qStar θ0)) (qStar θ0) := by
      rw [hfun]
      exact hE0diff.hasFDerivAt.add (hΔdiff.hasFDerivAt.const_smul θ0)
    rw [hf1.fderiv]
    simp
  have hd0 : HasDerivAt (fun θ => quatExtendedTotalEnergy Q μ g s lam mods d inh β L (qStar θ))
      (fderiv ℝ (quatExtendedTotalEnergy Q μ g s lam mods d inh β L) (qStar θ0) v0) θ0 :=
    hE0diff.hasFDerivAt.comp_hasDerivAt θ0 hq
  have hdΔ : HasDerivAt (fun θ => quatCartesianEnergy Δ (qStar θ))
      (fderiv ℝ (quatCartesianEnergy Δ) (qStar θ0) v0) θ0 :=
    hΔdiff.hasFDerivAt.comp_hasDerivAt θ0 hq
  have hdProd : HasDerivAt (fun θ : ℝ => θ * quatCartesianEnergy Δ (qStar θ))
      (1 * quatCartesianEnergy Δ (qStar θ0) + θ0 * fderiv ℝ (quatCartesianEnergy Δ) (qStar θ0) v0) θ0 :=
    (hasDerivAt_id θ0).mul hdΔ
  have htot : HasDerivAt
      (fun θ : ℝ => quatExtendedTotalEnergy (fun i j => Q i j + θ • Δ i j) μ g s lam mods d inh β L (qStar θ))
      (fderiv ℝ (quatExtendedTotalEnergy Q μ g s lam mods d inh β L) (qStar θ0) v0
        + (1 * quatCartesianEnergy Δ (qStar θ0) + θ0 * fderiv ℝ (quatCartesianEnergy Δ) (qStar θ0) v0)) θ0 := by
    have hfun : (fun θ : ℝ =>
        quatExtendedTotalEnergy (fun i j => Q i j + θ • Δ i j) μ g s lam mods d inh β L (qStar θ))
        = fun θ => quatExtendedTotalEnergy Q μ g s lam mods d inh β L (qStar θ)
            + θ * quatCartesianEnergy Δ (qStar θ) := by
      funext θ; exact hdecomp θ (qStar θ)
    rw [hfun]
    exact hd0.add hdProd
  convert htot using 1
  rw [← quatCartesianEnergy_eq_inner_outer]
  linarith

/-! ### 6C. Schwarz Mixed-Partial Symmetry & Exact Quaternion EP Contrast Theorem -/

private theorem schwarz_mixed_partials (Φ : ℝ × ℝ → ℝ) (hΦ : ContDiffAt ℝ 2 Φ (0, 0))
    (g₁ g₂ : ℝ × ℝ → ℝ)
    (hg₁ : ∀ᶠ p in nhds (0, 0), HasDerivAt (fun θ => Φ (θ, p.2)) (g₁ p) p.1)
    (hg₂ : ∀ᶠ p in nhds (0, 0), HasDerivAt (fun β => Φ (p.1, β)) (g₂ p) p.2) :
    HasDerivAt (fun θ => g₂ (θ, 0)) (deriv (fun β => g₁ (0, β)) 0) 0 ∧
    HasDerivAt (fun β => g₁ (0, β)) (deriv (fun θ => g₂ (θ, 0)) 0) 0 := by
  have hsymm : fderiv ℝ (fderiv ℝ Φ) (0, 0) (1, 0) (0, 1)
      = fderiv ℝ (fderiv ℝ Φ) (0, 0) (0, 1) (1, 0) :=
    (hΦ.isSymmSndFDerivAt (by simp)).eq (1, 0) (0, 1)
  have h1 : ContDiffAt ℝ 1 (fderiv ℝ Φ) (0, 0) := by
    have h2 : ContDiffAt ℝ (1 + 1) Φ (0, 0) := hΦ
    exact h2.fderiv_right (by norm_num)
  have hdf : DifferentiableAt ℝ (fderiv ℝ Φ) (0, 0) := h1.differentiableAt (by norm_num)
  have hdiffΦ : ∀ᶠ p in nhds (0, 0), DifferentiableAt ℝ Φ p :=
    (hΦ.eventually (by norm_num)).mono fun p hp => hp.differentiableAt (by norm_num)
  have hEq1 : (fun p => g₁ p) =ᶠ[nhds (0, 0)] (fun p => fderiv ℝ Φ p (1, 0)) := by
    filter_upwards [hg₁, hdiffΦ] with p hgp hdp
    have hline : HasDerivAt (fun θ : ℝ => (θ, p.2)) ((1 : ℝ), (0 : ℝ)) p.1 :=
      (hasDerivAt_id p.1).prodMk (hasDerivAt_const p.1 p.2)
    exact hgp.unique (hdp.hasFDerivAt.comp_hasDerivAt p.1 hline)
  have hEq2 : (fun p => g₂ p) =ᶠ[nhds (0, 0)] (fun p => fderiv ℝ Φ p (0, 1)) := by
    filter_upwards [hg₂, hdiffΦ] with p hgp hdp
    have hline : HasDerivAt (fun β : ℝ => (p.1, β)) ((0 : ℝ), (1 : ℝ)) p.2 :=
      (hasDerivAt_const p.2 p.1).prodMk (hasDerivAt_id p.2)
    exact hgp.unique (hdp.hasFDerivAt.comp_hasDerivAt p.2 hline)
  have hd2 : HasDerivAt (fun θ : ℝ => g₂ (θ, 0)) (fderiv ℝ (fderiv ℝ Φ) (0, 0) (1, 0) (0, 1)) 0 := by
    have hclm : HasFDerivAt (fun p => fderiv ℝ Φ p (0, 1))
        ((ContinuousLinearMap.apply ℝ ℝ ((0 : ℝ), (1 : ℝ))).comp (fderiv ℝ (fderiv ℝ Φ) (0, 0))) (0, 0) :=
      (ContinuousLinearMap.apply ℝ ℝ ((0 : ℝ), (1 : ℝ))).hasFDerivAt.comp (0, 0) hdf.hasFDerivAt
    have hline : HasDerivAt (fun θ : ℝ => (θ, (0 : ℝ))) ((1 : ℝ), (0 : ℝ)) 0 :=
      (hasDerivAt_id (0 : ℝ)).prodMk (hasDerivAt_const (0 : ℝ) (0 : ℝ))
    have hcomp : HasDerivAt (fun θ : ℝ => fderiv ℝ Φ (θ, 0) (0, 1))
        (fderiv ℝ (fderiv ℝ Φ) (0, 0) (1, 0) (0, 1)) 0 :=
      HasFDerivAt.comp_hasDerivAt (f := fun θ : ℝ => (θ, (0 : ℝ))) 0 hclm hline
    have hEq2_slice : (fun θ : ℝ => g₂ (θ, 0)) =ᶠ[nhds 0] (fun θ : ℝ => fderiv ℝ Φ (θ, 0) (0, 1)) :=
      hline.continuousAt.eventually hEq2
    exact hcomp.congr_of_eventuallyEq hEq2_slice
  have hd1 : HasDerivAt (fun β : ℝ => g₁ (0, β)) (fderiv ℝ (fderiv ℝ Φ) (0, 0) (0, 1) (1, 0)) 0 := by
    have hclm : HasFDerivAt (fun p => fderiv ℝ Φ p (1, 0))
        ((ContinuousLinearMap.apply ℝ ℝ ((1 : ℝ), (0 : ℝ))).comp (fderiv ℝ (fderiv ℝ Φ) (0, 0))) (0, 0) :=
      (ContinuousLinearMap.apply ℝ ℝ ((1 : ℝ), (0 : ℝ))).hasFDerivAt.comp (0, 0) hdf.hasFDerivAt
    have hline : HasDerivAt (fun β : ℝ => ((0 : ℝ), β)) ((0 : ℝ), (1 : ℝ)) 0 :=
      (hasDerivAt_const (0 : ℝ) (0 : ℝ)).prodMk (hasDerivAt_id (0 : ℝ))
    have hcomp : HasDerivAt (fun β : ℝ => fderiv ℝ Φ (0, β) (1, 0))
        (fderiv ℝ (fderiv ℝ Φ) (0, 0) (0, 1) (1, 0)) 0 :=
      HasFDerivAt.comp_hasDerivAt (f := fun β : ℝ => ((0 : ℝ), β)) 0 hclm hline
    have hEq1_slice : (fun β : ℝ => g₁ (0, β)) =ᶠ[nhds 0] (fun β : ℝ => fderiv ℝ Φ (0, β) (1, 0)) :=
      hline.continuousAt.eventually hEq1
    exact hcomp.congr_of_eventuallyEq hEq1_slice
  constructor
  · rw [hd1.deriv, ← hsymm]; exact hd2
  · rw [hd2.deriv, hsymm]; exact hd1

private theorem two_le_coe_top : (2 : WithTop ℕ∞) ≤ (⊤ : ℕ∞) := by
  change ((2 : ℕ∞) : WithTop ℕ∞) ≤ ((⊤ : ℕ∞) : WithTop ℕ∞)
  exact WithTop.coe_le_coe.mpr le_top

/-- **EXACT QUATERNION EQUILIBRIUM PROPAGATION (EP) CONTRAST THEOREM (UNTIED PERTURBATION `Δ`, GENERAL LOSS `L`).**
For any coupling matrix `Q`, untied perturbation `Δ`, `C^2` loss `L`, and `C^2` stationary equilibrium sheet
`q*(θ, β)` near `(0, 0)`, BOTH derivatives exist and are identically equal:
$$\left.\frac{d}{d\theta}\right|_{\theta=0} L(q^*(\theta, 0))
  = \left.\frac{d}{d\beta}\right|_{\beta=0}
    \left(-\frac{1}{2}\sum_{i,j} \langle \Delta_{ij},\, q^*_i(0, \beta)\,\overline{q^*_j(0, \beta)}\rangle\right).$$
For Hermitian-tied off-diagonal bonds / disjoint blocks (`Q_{j,i} = Q_{i,j}^*`, removing the `1/2`), see
`quatEP_contrast_hermBond` and `quatEP_contrast_hermBlockBond`. -/
theorem quatEP_contrast_exact (Q Δ : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hL : ContDiffAt ℝ 2 L (qStar (0, 0)))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy (fun i j => Q i j + p.1 • Δ i j) μ g s lam mods d inh p.2 L
        (fun i => qStar p i + t • v i)) 0 0) :
    HasDerivAt (fun θ : ℝ => L (qStar (θ, 0)))
      (deriv (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      (deriv (fun θ : ℝ => L (qStar (θ, 0))) 0) 0 := by
  let Φ : ℝ × ℝ → ℝ := fun p =>
    quatExtendedTotalEnergy (fun i j => Q i j + p.1 • Δ i j) μ g s lam mods d inh p.2 L (qStar p)
  have hΦ_eq : Φ = fun p =>
      quatExtendedFreeEnergy Q μ g s lam mods d inh (qStar p)
        + p.1 * quatCartesianEnergy Δ (qStar p)
        + p.2 * L (qStar p) := by
    funext p
    simp only [Φ, quatExtendedTotalEnergy, quatExtendedFreeEnergy, quatSLBodyEnergy]
    rw [quatCartesianEnergy_add_smul_left]
    ring
  have hΦ_smooth : ContDiffAt ℝ 2 Φ (0, 0) := by
    rw [hΦ_eq]
    have hF : ContDiffAt ℝ 2 (fun p => quatExtendedFreeEnergy Q μ g s lam mods d inh (qStar p)) (0, 0) :=
      (((contDiff_quatExtendedFreeEnergy Q μ g s lam mods d inh).of_le two_le_coe_top).contDiffAt).comp (0, 0) hq
    have hΔ : ContDiffAt ℝ 2 (fun p => quatCartesianEnergy Δ (qStar p)) (0, 0) :=
      (((contDiff_quatCartesianEnergy Δ).of_le two_le_coe_top).contDiffAt).comp (0, 0) hq
    have hLq : ContDiffAt ℝ 2 (fun p => L (qStar p)) (0, 0) := hL.comp (0, 0) hq
    exact (hF.add (contDiffAt_fst.mul hΔ)).add (contDiffAt_snd.mul hLq)
  have hq_diff : ∀ᶠ p in nhds (0, 0), DifferentiableAt ℝ qStar p :=
    (hq.eventually (by norm_num)).mono fun p hp => hp.differentiableAt (by norm_num)
  have hL_diff : ∀ᶠ p in nhds (0, 0), DifferentiableAt ℝ L (qStar p) := by
    have hLev : ∀ᶠ y in nhds (qStar (0, 0)), DifferentiableAt ℝ L y :=
      (hL.eventually (by norm_num)).mono fun y hy => hy.differentiableAt (by norm_num)
    exact hq.continuousAt.eventually hLev
  have hg₁ : ∀ᶠ p : ℝ × ℝ in nhds (0, 0),
      HasDerivAt (fun θ => Φ (θ, p.2))
        (-(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar p i * star (qStar p j)⟫) p.1 := by
    filter_upwards [hstat, hq_diff, hL_diff] with p hsp hqp hLp
    have hline : HasDerivAt (fun θ : ℝ => (θ, p.2)) ((1 : ℝ), (0 : ℝ)) p.1 :=
      (hasDerivAt_id p.1).prodMk (hasDerivAt_const p.1 p.2)
    have hqθ : HasDerivAt (fun θ : ℝ => qStar (θ, p.2)) (fderiv ℝ qStar p (1, 0)) p.1 :=
      hqp.hasFDerivAt.comp_hasDerivAt p.1 hline
    exact quatExtendedTotalEnergy_param_envelope_hasDerivAt Q Δ μ g s lam mods d inh p.2 L
      (fun θ => qStar (θ, p.2)) p.1 hqθ hLp hsp
  have hg₂ : ∀ᶠ p : ℝ × ℝ in nhds (0, 0),
      HasDerivAt (fun β => Φ (p.1, β)) (L (qStar p)) p.2 := by
    filter_upwards [hstat, hq_diff, hL_diff] with p hsp hqp hLp
    have hline : HasDerivAt (fun β : ℝ => (p.1, β)) ((0 : ℝ), (1 : ℝ)) p.2 :=
      (hasDerivAt_const p.2 p.1).prodMk (hasDerivAt_id p.2)
    have hqβ : HasDerivAt (fun β : ℝ => qStar (p.1, β)) (fderiv ℝ qStar p (0, 1)) p.2 :=
      hqp.hasFDerivAt.comp_hasDerivAt p.2 hline
    exact quatExtendedTotalEnergy_envelope_hasDerivAt (fun i j => Q i j + p.1 • Δ i j) μ g s lam mods d inh L
      (fun β => qStar (p.1, β)) p.2 hqβ hLp hsp
  exact schwarz_mixed_partials Φ hΦ_smooth
    (fun p => -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar p i * star (qStar p j)⟫)
    (fun p => L (qStar p)) hg₁ hg₂

/-- Explicit `(star (q*_i) * Δ_ij * q*_j).re` form of `quatEP_contrast_exact`. -/
theorem quatEP_contrast_exact_starRe (Q Δ : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hL : ContDiffAt ℝ 2 L (qStar (0, 0)))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy (fun i j => Q i j + p.1 • Δ i j) μ g s lam mods d inh p.2 L
        (fun i => qStar p i + t • v i)) 0 0) :
    HasDerivAt (fun θ : ℝ => L (qStar (θ, 0)))
      (deriv (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j, (star (qStar (0, β) i) * Δ i j * qStar (0, β) j).re) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j, (star (qStar (0, β) i) * Δ i j * qStar (0, β) j).re)
      (deriv (fun θ : ℝ => L (qStar (θ, 0))) 0) 0 := by
  simpa only [quat_re_star_mul_mul_eq_inner_outer] using
    quatEP_contrast_exact Q Δ μ g s lam mods d inh L qStar hq hL hstat

/-- **EXACT QUATERNION EP CONTRAST FOR A HERMITIAN-TIED OFF-DIAGONAL BOND (`i0 ≠ j0`, NO `1/2` FACTOR).**
Perturbing a Hermitian-tied bond `Q_{i0, j0} ↦ Q_{i0, j0} + θ • δ` and `Q_{j0, i0} ↦ Q_{j0, i0} + θ • star δ`
cancels the `1/2` identically, yielding:
$$\left.\frac{d}{d\theta}\right|_{\theta=0} L(q^*(\theta, 0))
  = \left.\frac{d}{d\beta}\right|_{\beta=0} \bigl(-\langle \delta,\, q^*_{i_0}(0, \beta) \overline{q^*_{j_0}(0, \beta)} \rangle\bigr).$$ -/
theorem quatEP_contrast_hermBond (Q : Fin n → Fin n → ℍ) {i0 j0 : Fin n} (hne : i0 ≠ j0) (δ : ℍ)
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hL : ContDiffAt ℝ 2 L (qStar (0, 0)))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBond i0 j0 δ i j) μ g s lam mods d inh p.2 L
        (fun i => qStar p i + t • v i)) 0 0) :
    HasDerivAt (fun θ : ℝ => L (qStar (θ, 0)))
      (deriv (fun β : ℝ => -⟪δ, qStar (0, β) i0 * star (qStar (0, β) j0)⟫) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -⟪δ, qStar (0, β) i0 * star (qStar (0, β) j0)⟫)
      (deriv (fun θ : ℝ => L (qStar (θ, 0))) 0) 0 := by
  have h := quatEP_contrast_exact Q (quatHermBond i0 j0 δ) μ g s lam mods d inh L qStar hq hL hstat
  have hsimp : (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j,
        ⟪quatHermBond i0 j0 δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      = fun β : ℝ => -⟪δ, qStar (0, β) i0 * star (qStar (0, β) j0)⟫ := by
    funext β
    rw [← quatCartesianEnergy_eq_inner_outer, quatCartesianEnergy_quatHermBond hne]
  simpa only [hsimp] using h

/-- Explicit `-(star (q*_{i0}) * δ * q*_{j0}).re` form of `quatEP_contrast_hermBond`. -/
theorem quatEP_contrast_hermBond_starRe (Q : Fin n → Fin n → ℍ) {i0 j0 : Fin n} (hne : i0 ≠ j0) (δ : ℍ)
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hL : ContDiffAt ℝ 2 L (qStar (0, 0)))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBond i0 j0 δ i j) μ g s lam mods d inh p.2 L
        (fun i => qStar p i + t • v i)) 0 0) :
    HasDerivAt (fun θ : ℝ => L (qStar (θ, 0)))
      (deriv (fun β : ℝ => -(star (qStar (0, β) i0) * δ * qStar (0, β) j0).re) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -(star (qStar (0, β) i0) * δ * qStar (0, β) j0).re)
      (deriv (fun θ : ℝ => L (qStar (θ, 0))) 0) 0 := by
  simpa only [quat_re_star_mul_mul_eq_inner_outer] using
    quatEP_contrast_hermBond Q hne δ μ g s lam mods d inh L qStar hq hL hstat

/-- **EXACT QUATERNION EP CONTRAST FOR A HERMITIAN-TIED DISJOINT BLOCK (`Disjoint A B`, NO `1/2` FACTOR).**
Under the Hermitian tie `Q[B, A] = Q[A, B]ᴴ` (e.g. `Q[H, M] = Q[M, H]ᴴ` in `su2_organism.py::learn_from_reward`),
the `1/2` cancels across the entire block:
$$\left.\frac{d}{d\theta}\right|_{\theta=0} L(q^*(\theta, 0))
  = \left.\frac{d}{d\beta}\right|_{\beta=0}
    \left(-\operatorname{Re}\sum_{i \in A}\sum_{j \in B} \overline{q^*_i(0, \beta)}\,\Delta B_{ij}\,q^*_j(0, \beta)\right).$$ -/
theorem quatEP_contrast_hermBlockBond (Q : Fin n → Fin n → ℍ)
    {A B : Finset (Fin n)} (hAB : Disjoint A B) (ΔB : Fin n → Fin n → ℍ)
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hL : ContDiffAt ℝ 2 L (qStar (0, 0)))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j) μ g s lam mods d inh p.2 L
        (fun i => qStar p i + t • v i)) 0 0) :
    HasDerivAt (fun θ : ℝ => L (qStar (θ, 0)))
      (deriv (fun β : ℝ => -∑ i ∈ A, ∑ j ∈ B, (star (qStar (0, β) i) * ΔB i j * qStar (0, β) j).re) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -∑ i ∈ A, ∑ j ∈ B, (star (qStar (0, β) i) * ΔB i j * qStar (0, β) j).re)
      (deriv (fun θ : ℝ => L (qStar (θ, 0))) 0) 0 := by
  have h := quatEP_contrast_exact Q (quatHermBlockBond A B ΔB) μ g s lam mods d inh L qStar hq hL hstat
  have hsimp : (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j,
        ⟪quatHermBlockBond A B ΔB i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      = fun β : ℝ => -∑ i ∈ A, ∑ j ∈ B, (star (qStar (0, β) i) * ΔB i j * qStar (0, β) j).re := by
    funext β
    rw [← quatCartesianEnergy_eq_inner_outer, quatCartesianEnergy_quatHermBlockBond hAB]
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ =>
      (quat_re_star_mul_mul_eq_inner_outer (qStar (0, β) i) (ΔB i j) (qStar (0, β) j)).symm
  simpa only [hsimp] using h

/-! ### 6D. Symmetric `±β` Centered Contrast Limits, Binary-Reward Corollaries, and Drift-Equation Forms -/

/-- Centered finite-difference convergence: for any `HasDerivAt g d 0`,
`(g β - g (-β)) / (2 * β) → d` as `β → 0` (`β ≠ 0`). -/
theorem centered_diff_tendsto_of_hasDerivAt {g : ℝ → ℝ} {d : ℝ} (hg : HasDerivAt g d 0) :
    Tendsto (fun β : ℝ => (g β - g (-β)) / (2 * β)) (nhdsWithin 0 {0}ᶜ) (nhds d) := by
  have hpos : Tendsto (fun β : ℝ => (g β - g 0) / β) (nhdsWithin 0 {0}ᶜ) (nhds d) := by
    simpa [smul_eq_mul, div_eq_inv_mul] using hg.tendsto_slope_zero
  have hneg_map : Tendsto (fun β : ℝ => -β) (nhdsWithin (0 : ℝ) {0}ᶜ) (nhdsWithin (0 : ℝ) {0}ᶜ) := by
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
    · simpa using (continuous_neg.tendsto (0 : ℝ)).mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with β hβ
      exact neg_ne_zero.mpr hβ
  have hneg : Tendsto (fun β : ℝ => (g (-β) - g 0) / (-β)) (nhdsWithin 0 {0}ᶜ) (nhds d) :=
    hpos.comp hneg_map
  have havg : Tendsto (fun β : ℝ => ((g β - g 0) / β + (g (-β) - g 0) / (-β)) / 2)
      (nhdsWithin 0 {0}ᶜ) (nhds ((d + d) / 2)) :=
    (hpos.add hneg).div_const 2
  have hval : (d + d) / 2 = d := by ring
  rw [hval] at havg
  refine havg.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with β (hβ : β ≠ 0)
  field_simp [hβ]
  ring

/-- **SYMMETRIC `±β` QUATERNION EP CONTRAST LIMIT (GENERAL UNTIED PERTURBATION `Δ`).**
For any untied perturbation `Δ`, the centered `±β` outer-product contrast (with factor `1/2`)
converges as `β → 0` (`β ≠ 0`) to minus the directional derivative `-d/dθ|_{θ=0} L(q*(θ, 0))`. -/
theorem quatEP_centered_contrast_tendsto (Q Δ : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hL : ContDiffAt ℝ 2 L (qStar (0, 0)))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy (fun i j => Q i j + p.1 • Δ i j) μ g s lam mods d inh p.2 L
        (fun i => qStar p i + t • v i)) 0 0) :
    Tendsto
      (fun β : ℝ =>
        (1 / 2 : ℝ) * ∑ i, ∑ j,
          ⟪Δ i j, ((2 * β)⁻¹ : ℝ) •
            (qStar (0, β) i * star (qStar (0, β) j) - qStar (0, -β) i * star (qStar (0, -β) j))⟫)
      (nhdsWithin 0 {0}ᶜ)
      (nhds (-(deriv (fun θ : ℝ => L (qStar (θ, 0))) 0))) := by
  have h := (quatEP_contrast_exact Q Δ μ g s lam mods d inh L qStar hq hL hstat).2
  have hneg : HasDerivAt
      (fun β : ℝ => (1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      (-(deriv (fun θ : ℝ => L (qStar (θ, 0))) 0)) 0 := by
    have h' := h.fun_neg
    convert h' using 1
    funext β
    ring
  have ht := centered_diff_tendsto_of_hasDerivAt hneg
  refine ht.congr fun β => ?_
  have hsub : (∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      - (∑ i, ∑ j, ⟪Δ i j, qStar (0, -β) i * star (qStar (0, -β) j)⟫)
      = ∑ i, ∑ j, ⟪Δ i j,
          qStar (0, β) i * star (qStar (0, β) j) - qStar (0, -β) i * star (qStar (0, -β) j)⟫ := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [inner_sub_right]
  have hdiv : ((1 / 2 : ℝ) * (∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      - (1 / 2 : ℝ) * (∑ i, ∑ j, ⟪Δ i j, qStar (0, -β) i * star (qStar (0, -β) j)⟫)) / (2 * β)
      = (1 / 2 : ℝ) * ((2 * β)⁻¹ *
          ((∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
            - (∑ i, ∑ j, ⟪Δ i j, qStar (0, -β) i * star (qStar (0, -β) j)⟫))) := by
    ring
  rw [hdiv, hsub, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [real_inner_smul_right]

/-- **SYMMETRIC `±β` QUATERNION EP CONTRAST LIMIT (HERMITIAN-TIED OFF-DIAGONAL BOND `(i0, j0)`).**
Under the Hermitian tie `Q_{j0, i0} = Q_{i0, j0}^*` (`i0 ≠ j0`), the centered `±β` outer-product contrast
`((2β)⁻¹) • (q^+_{i0} (q^+_{j0})^* - q^-_{i0} (q^-_{j0})^*)` converges as `β → 0` (`β ≠ 0`) to minus
the directional derivative `-d/dθ|_{θ=0} L(q*(θ, 0))` of the per-trial loss `L` along every quaternion
direction `δ`. (Production `learn_from_reward` differs by finite `β`, bell/lit masking, fixed sampled
code `c`, `ENTRY_CAP` clipping, and finite relaxation tolerance.) -/
theorem quatEP_centered_hermBond_tendsto (Q : Fin n → Fin n → ℍ) {i0 j0 : Fin n} (hne : i0 ≠ j0) (δ : ℍ)
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hL : ContDiffAt ℝ 2 L (qStar (0, 0)))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBond i0 j0 δ i j) μ g s lam mods d inh p.2 L
        (fun i => qStar p i + t • v i)) 0 0) :
    Tendsto
      (fun β : ℝ =>
        ⟪δ, ((2 * β)⁻¹ : ℝ) •
          (qStar (0, β) i0 * star (qStar (0, β) j0) - qStar (0, -β) i0 * star (qStar (0, -β) j0))⟫)
      (nhdsWithin 0 {0}ᶜ)
      (nhds (-(deriv (fun θ : ℝ => L (qStar (θ, 0))) 0))) := by
  have h := (quatEP_contrast_hermBond Q hne δ μ g s lam mods d inh L qStar hq hL hstat).2
  have hneg : HasDerivAt (fun β : ℝ => ⟪δ, qStar (0, β) i0 * star (qStar (0, β) j0)⟫)
      (-(deriv (fun θ : ℝ => L (qStar (θ, 0))) 0)) 0 := by
    simpa using h.fun_neg
  have ht := centered_diff_tendsto_of_hasDerivAt hneg
  refine ht.congr fun β => ?_
  rw [real_inner_smul_right, inner_sub_right, div_eq_inv_mul]

/-- **SYMMETRIC `±β` QUATERNION EP CONTRAST LIMIT (HERMITIAN-TIED DISJOINT BLOCK `A × B`).**
Under the Hermitian tie `Q[B, A] = Q[A, B]ᴴ` (`Disjoint A B`, e.g. `Q[H, M] = Q[M, H]ᴴ` in
`su2_organism.py::learn_from_reward`), the block centered `±β` outer-product contrast
`((2β)⁻¹) • (q^+_i (q^+_j)^* - q^-_i (q^-_j)^*)` converges as `β → 0` (`β ≠ 0`) to minus the directional
derivative `-d/dθ|_{θ=0} L(q*(θ, 0))` of the per-trial loss `L` along every block perturbation `ΔB`. -/
theorem quatEP_centered_hermBlockBond_tendsto (Q : Fin n → Fin n → ℍ)
    {A B : Finset (Fin n)} (hAB : Disjoint A B) (ΔB : Fin n → Fin n → ℍ)
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (L : (Fin n → ℍ) → ℝ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hL : ContDiffAt ℝ 2 L (qStar (0, 0)))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j) μ g s lam mods d inh p.2 L
        (fun i => qStar p i + t • v i)) 0 0) :
    Tendsto
      (fun β : ℝ =>
        ∑ i ∈ A, ∑ j ∈ B,
          ⟪ΔB i j, ((2 * β)⁻¹ : ℝ) •
            (qStar (0, β) i * star (qStar (0, β) j) - qStar (0, -β) i * star (qStar (0, -β) j))⟫)
      (nhdsWithin 0 {0}ᶜ)
      (nhds (-(deriv (fun θ : ℝ => L (qStar (θ, 0))) 0))) := by
  have h := (quatEP_contrast_hermBlockBond Q hAB ΔB μ g s lam mods d inh L qStar hq hL hstat).2
  have hneg : HasDerivAt
      (fun β : ℝ => ∑ i ∈ A, ∑ j ∈ B, ⟪ΔB i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      (-(deriv (fun θ : ℝ => L (qStar (θ, 0))) 0)) 0 := by
    have h' := h.fun_neg
    convert h' using 1
    funext β
    simp only [neg_neg]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ =>
      (quat_re_star_mul_mul_eq_inner_outer (qStar (0, β) i) (ΔB i j) (qStar (0, β) j)).symm
  have ht := centered_diff_tendsto_of_hasDerivAt hneg
  refine ht.congr fun β => ?_
  have hsub : (∑ i ∈ A, ∑ j ∈ B, ⟪ΔB i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      - (∑ i ∈ A, ∑ j ∈ B, ⟪ΔB i j, qStar (0, -β) i * star (qStar (0, -β) j)⟫)
      = ∑ i ∈ A, ∑ j ∈ B, ⟪ΔB i j,
          qStar (0, β) i * star (qStar (0, β) j) - qStar (0, -β) i * star (qStar (0, -β) j)⟫ := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [inner_sub_right]
  rw [div_eq_inv_mul, hsub, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [real_inner_smul_right]

/-- **EXACT QUATERNION EP CONTRAST FOR REWARD = 1 ATTRACTION (`L_+`, UNTIED `Δ`).**
Eliminates the smoothness hypothesis on `L` (`quatMouthRewardPosLoss` is proved `C^∞`);
remains conditional on `hq` and `hstat`. -/
theorem quatEP_contrast_rewardPos (Q Δ : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (c : Fin n → ℍ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy (fun i j => Q i j + p.1 • Δ i j) μ g s lam mods d inh p.2
        (quatMouthRewardPosLoss mouth c) (fun i => qStar p i + t • v i)) 0 0) :
    HasDerivAt (fun θ : ℝ => quatMouthRewardPosLoss mouth c (qStar (θ, 0)))
      (deriv (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      (deriv (fun θ : ℝ => quatMouthRewardPosLoss mouth c (qStar (θ, 0))) 0) 0 :=
  quatEP_contrast_exact Q Δ μ g s lam mods d inh (quatMouthRewardPosLoss mouth c) qStar hq
    (((contDiff_quatMouthRewardPosLoss mouth c).of_le two_le_coe_top).contDiffAt) hstat

/-- **EXACT QUATERNION EP CONTRAST FOR REWARD = 1 ATTRACTION (`L_+`, HERMITIAN-TIED BOND `(i0, j0)`).**
Eliminates the smoothness hypothesis on `L`; remains conditional on `hq` and `hstat`. -/
theorem quatEP_contrast_rewardPos_hermBond (Q : Fin n → Fin n → ℍ) {i0 j0 : Fin n} (hne : i0 ≠ j0) (δ : ℍ)
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (c : Fin n → ℍ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBond i0 j0 δ i j) μ g s lam mods d inh p.2
        (quatMouthRewardPosLoss mouth c) (fun i => qStar p i + t • v i)) 0 0) :
    HasDerivAt (fun θ : ℝ => quatMouthRewardPosLoss mouth c (qStar (θ, 0)))
      (deriv (fun β : ℝ => -⟪δ, qStar (0, β) i0 * star (qStar (0, β) j0)⟫) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -⟪δ, qStar (0, β) i0 * star (qStar (0, β) j0)⟫)
      (deriv (fun θ : ℝ => quatMouthRewardPosLoss mouth c (qStar (θ, 0))) 0) 0 :=
  quatEP_contrast_hermBond Q hne δ μ g s lam mods d inh (quatMouthRewardPosLoss mouth c) qStar hq
    (((contDiff_quatMouthRewardPosLoss mouth c).of_le two_le_coe_top).contDiffAt) hstat

/-- **EXACT QUATERNION EP CONTRAST FOR REWARD = 0 ANTI-ALIGNMENT (`L_-`, UNTIED `Δ`).**
Eliminates the smoothness hypothesis on `L` (`quatMouthRewardNegLoss` is proved `C^∞`);
remains conditional on `hq` and `hstat`. -/
theorem quatEP_contrast_rewardNeg (Q Δ : Fin n → Fin n → ℍ) (μ g s : Fin n → ℝ)
    (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (η : ℝ) (c : Fin n → ℍ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy (fun i j => Q i j + p.1 • Δ i j) μ g s lam mods d inh p.2
        (quatMouthRewardNegLoss mouth η c) (fun i => qStar p i + t • v i)) 0 0) :
    HasDerivAt (fun θ : ℝ => quatMouthRewardNegLoss mouth η c (qStar (θ, 0)))
      (deriv (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -(1 / 2 : ℝ) * ∑ i, ∑ j, ⟪Δ i j, qStar (0, β) i * star (qStar (0, β) j)⟫)
      (deriv (fun θ : ℝ => quatMouthRewardNegLoss mouth η c (qStar (θ, 0))) 0) 0 :=
  quatEP_contrast_exact Q Δ μ g s lam mods d inh (quatMouthRewardNegLoss mouth η c) qStar hq
    (((contDiff_quatMouthRewardNegLoss mouth η c).of_le two_le_coe_top).contDiffAt) hstat

/-- **EXACT QUATERNION EP CONTRAST FOR REWARD = 0 ANTI-ALIGNMENT (`L_-`, HERMITIAN-TIED BOND `(i0, j0)`).**
Eliminates the smoothness hypothesis on `L`; remains conditional on `hq` and `hstat`. -/
theorem quatEP_contrast_rewardNeg_hermBond (Q : Fin n → Fin n → ℍ) {i0 j0 : Fin n} (hne : i0 ≠ j0) (δ : ℍ)
    (μ g s : Fin n → ℝ) (lam : ℝ) (mods : Fin M → Finset (Fin n)) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (η : ℝ) (c : Fin n → ℍ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBond i0 j0 δ i j) μ g s lam mods d inh p.2
        (quatMouthRewardNegLoss mouth η c) (fun i => qStar p i + t • v i)) 0 0) :
    HasDerivAt (fun θ : ℝ => quatMouthRewardNegLoss mouth η c (qStar (θ, 0)))
      (deriv (fun β : ℝ => -⟪δ, qStar (0, β) i0 * star (qStar (0, β) j0)⟫) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -⟪δ, qStar (0, β) i0 * star (qStar (0, β) j0)⟫)
      (deriv (fun θ : ℝ => quatMouthRewardNegLoss mouth η c (qStar (θ, 0))) 0) 0 :=
  quatEP_contrast_hermBond Q hne δ μ g s lam mods d inh (quatMouthRewardNegLoss mouth η c) qStar hq
    (((contDiff_quatMouthRewardNegLoss mouth η c).of_le two_le_coe_top).contDiffAt) hstat

/-- **END-TO-END DRIFT-EQUATION EP CONTRAST (REWARD = 1 `L_+`, HERMITIAN-TIED DISJOINT BLOCK `A × B`).**
Takes the ETD2 fixed-point equation `quatExtendedPosDrift ... = 0` directly as its hypothesis (for
Hermitian `Q` and `Disjoint A B`), discharging stationarity inside Lean with no prose bridge. -/
theorem quatEP_contrast_pos_of_drift_zero (Q : Fin n → Fin n → ℍ) (hQ : ∀ i j, Q j i = star (Q i j))
    {A B : Finset (Fin n)} (hAB : Disjoint A B) (ΔB : Fin n → Fin n → ℍ)
    (μ g s : Fin n → ℝ) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (c : Fin n → ℍ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hdrift : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ k : Fin n,
      quatExtendedPosDrift (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j)
        μ g s d inh mouth p.2 c (qStar p) k = 0) :
    HasDerivAt (fun θ : ℝ => quatMouthRewardPosLoss mouth c (qStar (θ, 0)))
      (deriv (fun β : ℝ => -∑ i ∈ A, ∑ j ∈ B, (star (qStar (0, β) i) * ΔB i j * qStar (0, β) j).re) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -∑ i ∈ A, ∑ j ∈ B, (star (qStar (0, β) i) * ΔB i j * qStar (0, β) j).re)
      (deriv (fun θ : ℝ => quatMouthRewardPosLoss mouth c (qStar (θ, 0))) 0) 0 := by
  let mods0 : Fin 0 → Finset (Fin n) := Fin.elim0
  have hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j) μ g s 0 mods0 d inh p.2
        (quatMouthRewardPosLoss mouth c) (fun i => qStar p i + t • v i)) 0 0 := by
    refine hdrift.mono fun p hp => ?_
    have hQp : ∀ i j, Q j i + p.1 • quatHermBlockBond A B ΔB j i
        = star (Q i j + p.1 • quatHermBlockBond A B ΔB i j) :=
      quatHerm_add_smul hQ (quatHermBlockBond_herm hAB ΔB) p.1
    exact (quatExtended_pos_stationary_iff_drift_zero _ hQp μ g s mods0 d inh mouth p.2 c (qStar p)).mpr hp
  exact quatEP_contrast_hermBlockBond Q hAB ΔB μ g s 0 mods0 d inh (quatMouthRewardPosLoss mouth c) qStar hq
    (((contDiff_quatMouthRewardPosLoss mouth c).of_le two_le_coe_top).contDiffAt) hstat

/-- **END-TO-END DRIFT-EQUATION `±β` CENTERED EP LIMIT (REWARD = 1 `L_+`, HERMITIAN-TIED BLOCK `A × B`).**
Directly proves that for a `C^2` fixed-point sheet of `quatExtendedPosDrift = 0` with Hermitian `Q` and
Hermitian-tied block `A × B` (`Q[B, A] = Q[A, B]ᴴ`), the centered `±β` outer-product contrast converges as
`β → 0` (`β ≠ 0`) to minus the directional derivative of the per-trial loss `L_+` with fixed chosen code `c`. -/
theorem quatEP_centered_pos_of_drift_zero (Q : Fin n → Fin n → ℍ) (hQ : ∀ i j, Q j i = star (Q i j))
    {A B : Finset (Fin n)} (hAB : Disjoint A B) (ΔB : Fin n → Fin n → ℍ)
    (μ g s : Fin n → ℝ) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (c : Fin n → ℍ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hdrift : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ k : Fin n,
      quatExtendedPosDrift (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j)
        μ g s d inh mouth p.2 c (qStar p) k = 0) :
    Tendsto
      (fun β : ℝ =>
        ∑ i ∈ A, ∑ j ∈ B,
          ⟪ΔB i j, ((2 * β)⁻¹ : ℝ) •
            (qStar (0, β) i * star (qStar (0, β) j) - qStar (0, -β) i * star (qStar (0, -β) j))⟫)
      (nhdsWithin 0 {0}ᶜ)
      (nhds (-(deriv (fun θ : ℝ => quatMouthRewardPosLoss mouth c (qStar (θ, 0))) 0))) := by
  let mods0 : Fin 0 → Finset (Fin n) := Fin.elim0
  have hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j) μ g s 0 mods0 d inh p.2
        (quatMouthRewardPosLoss mouth c) (fun i => qStar p i + t • v i)) 0 0 := by
    refine hdrift.mono fun p hp => ?_
    have hQp : ∀ i j, Q j i + p.1 • quatHermBlockBond A B ΔB j i
        = star (Q i j + p.1 • quatHermBlockBond A B ΔB i j) :=
      quatHerm_add_smul hQ (quatHermBlockBond_herm hAB ΔB) p.1
    exact (quatExtended_pos_stationary_iff_drift_zero _ hQp μ g s mods0 d inh mouth p.2 c (qStar p)).mpr hp
  exact quatEP_centered_hermBlockBond_tendsto Q hAB ΔB μ g s 0 mods0 d inh
    (quatMouthRewardPosLoss mouth c) qStar hq
    (((contDiff_quatMouthRewardPosLoss mouth c).of_le two_le_coe_top).contDiffAt) hstat

/-- **END-TO-END DRIFT-EQUATION EP CONTRAST (REWARD = 0 `L_-`, HERMITIAN-TIED DISJOINT BLOCK `A × B`).**
Takes the ETD2 fixed-point equation `quatExtendedNegDrift ... = 0` directly as its hypothesis (for
Hermitian `Q` and `Disjoint A B`), discharging stationarity inside Lean with no prose bridge. -/
theorem quatEP_contrast_neg_of_drift_zero (Q : Fin n → Fin n → ℍ) (hQ : ∀ i j, Q j i = star (Q i j))
    {A B : Finset (Fin n)} (hAB : Disjoint A B) (ΔB : Fin n → Fin n → ℍ)
    (μ g s : Fin n → ℝ) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (η : ℝ) (c : Fin n → ℍ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hdrift : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ k : Fin n,
      quatExtendedNegDrift (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j)
        μ g s d inh mouth p.2 η c (qStar p) k = 0) :
    HasDerivAt (fun θ : ℝ => quatMouthRewardNegLoss mouth η c (qStar (θ, 0)))
      (deriv (fun β : ℝ => -∑ i ∈ A, ∑ j ∈ B, (star (qStar (0, β) i) * ΔB i j * qStar (0, β) j).re) 0) 0
    ∧
    HasDerivAt (fun β : ℝ => -∑ i ∈ A, ∑ j ∈ B, (star (qStar (0, β) i) * ΔB i j * qStar (0, β) j).re)
      (deriv (fun θ : ℝ => quatMouthRewardNegLoss mouth η c (qStar (θ, 0))) 0) 0 := by
  let mods0 : Fin 0 → Finset (Fin n) := Fin.elim0
  have hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j) μ g s 0 mods0 d inh p.2
        (quatMouthRewardNegLoss mouth η c) (fun i => qStar p i + t • v i)) 0 0 := by
    refine hdrift.mono fun p hp => ?_
    have hQp : ∀ i j, Q j i + p.1 • quatHermBlockBond A B ΔB j i
        = star (Q i j + p.1 • quatHermBlockBond A B ΔB i j) :=
      quatHerm_add_smul hQ (quatHermBlockBond_herm hAB ΔB) p.1
    exact (quatExtended_neg_stationary_iff_drift_zero _ hQp μ g s mods0 d inh mouth p.2 η c (qStar p)).mpr hp
  exact quatEP_contrast_hermBlockBond Q hAB ΔB μ g s 0 mods0 d inh (quatMouthRewardNegLoss mouth η c) qStar hq
    (((contDiff_quatMouthRewardNegLoss mouth η c).of_le two_le_coe_top).contDiffAt) hstat

/-- **END-TO-END DRIFT-EQUATION `±β` CENTERED EP LIMIT (REWARD = 0 `L_-`, HERMITIAN-TIED BLOCK `A × B`).**
Directly proves that for a `C^2` fixed-point sheet of `quatExtendedNegDrift = 0` with Hermitian `Q` and
Hermitian-tied block `A × B` (`Q[B, A] = Q[A, B]ᴴ`), the centered `±β` outer-product contrast converges as
`β → 0` (`β ≠ 0`) to minus the directional derivative of the per-trial loss `L_-` with fixed chosen code `c`. -/
theorem quatEP_centered_neg_of_drift_zero (Q : Fin n → Fin n → ℍ) (hQ : ∀ i j, Q j i = star (Q i j))
    {A B : Finset (Fin n)} (hAB : Disjoint A B) (ΔB : Fin n → Fin n → ℍ)
    (μ g s : Fin n → ℝ) (d : Fin n → ℍ) (inh : Fin n → ℝ)
    (mouth : Finset (Fin n)) (η : ℝ) (c : Fin n → ℍ) (qStar : ℝ × ℝ → Fin n → ℍ)
    (hq : ContDiffAt ℝ 2 qStar (0, 0))
    (hdrift : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ k : Fin n,
      quatExtendedNegDrift (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j)
        μ g s d inh mouth p.2 η c (qStar p) k = 0) :
    Tendsto
      (fun β : ℝ =>
        ∑ i ∈ A, ∑ j ∈ B,
          ⟪ΔB i j, ((2 * β)⁻¹ : ℝ) •
            (qStar (0, β) i * star (qStar (0, β) j) - qStar (0, -β) i * star (qStar (0, -β) j))⟫)
      (nhdsWithin 0 {0}ᶜ)
      (nhds (-(deriv (fun θ : ℝ => quatMouthRewardNegLoss mouth η c (qStar (θ, 0))) 0))) := by
  let mods0 : Fin 0 → Finset (Fin n) := Fin.elim0
  have hstat : ∀ᶠ p : ℝ × ℝ in nhds (0, 0), ∀ v : Fin n → ℍ, HasDerivAt
      (fun t : ℝ => quatExtendedTotalEnergy
        (fun i j => Q i j + p.1 • quatHermBlockBond A B ΔB i j) μ g s 0 mods0 d inh p.2
        (quatMouthRewardNegLoss mouth η c) (fun i => qStar p i + t • v i)) 0 0 := by
    refine hdrift.mono fun p hp => ?_
    have hQp : ∀ i j, Q j i + p.1 • quatHermBlockBond A B ΔB j i
        = star (Q i j + p.1 • quatHermBlockBond A B ΔB i j) :=
      quatHerm_add_smul hQ (quatHermBlockBond_herm hAB ΔB) p.1
    exact (quatExtended_neg_stationary_iff_drift_zero _ hQp μ g s mods0 d inh mouth p.2 η c (qStar p)).mpr hp
  exact quatEP_centered_hermBlockBond_tendsto Q hAB ΔB μ g s 0 mods0 d inh
    (quatMouthRewardNegLoss mouth η c) qStar hq
    (((contDiff_quatMouthRewardNegLoss mouth η c).of_le two_le_coe_top).contDiffAt) hstat

/-! ## Registered nodes -/

def node_motherEnergy_su2_eq_twice_quatCartesianEnergy : NodeMeta :=
  { decl := ``motherEnergy_su2_eq_twice_quatCartesianEnergy, rung := 0, kind := .proven, root := .rooted,
    title := "MOTHER SPINE (d = 2 quaternion body): MotherPrimitive.motherEnergy at d = 2 with K = ‖Q‖/2 and R = toMatrixℂ (quatConn Q) equals 2 * quatCartesianEnergy Q q (trace normalisation, tr I₂ = 2)",
    paper := "MotherSpineSU2SL.lean; MotherSpine.lean" }

def node_su2MatrixConn_reciprocal : NodeMeta :=
  { decl := ``su2MatrixConn_reciprocal, rung := 0, kind := .proven, root := .mathematics,
    imports := ["Quaternion-matrix reciprocity lemma used with motherEnergy_su2_eq_twice_quatCartesianEnergy to satisfy MotherPrimitive.motherEnergy_bond_symm"],
    title := "QUATERNION-HERMITIAN RECIPROCITY: for every quaternion-Hermitian Q, the induced 2×2 complex matrix connection toMatrixℂ (quatConn Q) is reciprocal (R_ji = R_ijᴴ)",
    paper := "MotherSpineSU2SL.lean; MotherSpine.lean" }

def node_quatCartesianEnergy_param_hasDerivAt_line : NodeMeta :=
  { decl := ``quatCartesianEnergy_param_hasDerivAt_line, rung := 0, kind := .proven, root := .mathematics,
    imports := ["Untied entry derivative -(1/2) * q_i * q_j^*; for a Hermitian-tied off-diagonal bond/block (Q_{ji} = Q_{ij}^*) the 1/2 cancels via quatCartesianEnergy_quatHermBond / _quatHermBlockBond"],
    title := "NON-COMMUTATIVE QUATERNION COUPLING DERIVATIVE: ∂_θ H₂_coup(Q + θ Δ, q) = -(1/2) ∑_{i,j} ⟪Δ_ij, q_i * star q_j⟫ (exact order q_i q_j^*)",
    paper := "MotherSpineSU2SL.lean" }

def node_quatSLBody_hasDerivAt_line : NodeMeta :=
  { decl := ``quatSLBody_hasDerivAt_line, rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: Euclidean directional gradient on ℍⁿ; real Landau gain only; gradient-form quatInhEnergy (not used in production EP, which runs lam = 0 + frozen_inh); fixed quaternion-Hermitian Q"],
    title := "QUATERNION HERMITIAN ORGANISM GRADIENT: exact d = 2 twin of MotherSpine.complexSLBody_hasDerivAt_line for Landau + Q q + module-indexed quatInhEnergy",
    paper := "MotherSpineSU2SL.lean; MotherSpine.lean" }

def node_quatSLBodyEnergy_embed_eq_complex : NodeMeta :=
  { decl := ``quatSLBodyEnergy_embed_eq_complex, rung := 0, kind := .proven, root := .rooted,
    title := "PHASE-INSIDE-FRAME BODY UNIFICATION: embedding ℂ ↪ ℍ via (1, i) makes quatSLBodyEnergy equal MotherSpine.complexSLBodyEnergy identically",
    paper := "MotherSpineSU2SL.lean; MotherSpine.lean" }

def node_quatExtendedTotalEnergy_hasDerivAt_line : NodeMeta :=
  { decl := ``quatExtendedTotalEnergy_hasDerivAt_line, rung := 0, kind := .proven, root := .rooted,
    imports := ["MODELING DEFINITIONS: drive d, frozen inhibition inh, and nudge β L are explicit definitions (only coupling is identified with motherEnergy)",
                "SCOPE: body recall & ±β EP relaxation only (_relax_full_body / _nb_relax_full_body); excludes transport learning paths (transport_learn_g2_step, transport_learn_order_step, drive-parameter U_ops EP, R_ops S³ retraction, RK2) and competition controller (FF pool, lit threshold, bells, carving, quench, beat); production EP runs lam = 0 with frozen_inh from the non-gradient controller"],
    title := "EXTENDED QUATERNION BODY LEARNING-PATH GRADIENT: directional derivative of quatExtendedTotalEnergy gives the driven-inhibited-nudged drift with shifted μ − inh",
    paper := "MotherSpineSU2SL.lean; su2_organism.py::_relax_full_body, _nb_relax_full_body" }

def node_quatExtendedTotalEnergy_envelope_hasDerivAt : NodeMeta :=
  { decl := ``quatExtendedTotalEnergy_envelope_hasDerivAt, rung := 0, kind := .proven, root := .rooted,
    imports := ["MODELING DEFINITIONS: drive, frozen inhibition, and nudge are explicit definitions (only coupling is identified with motherEnergy)",
                "HYPOTHESIS: differentiable curve q*(β) stationary at β0 (IFT existence not constructed in Lean; nondegeneracy is a real hypothesis broken only by drive/nudge)"],
    title := "QUATERNION EP ENVELOPE THEOREM: at a stationary point q*(β0) along a differentiable curve q*(β), d/dβ E_ext(Q, d, inh, β, L, q*(β)) = L(q*(β0))",
    paper := "MotherSpineSU2SL.lean" }

def node_quatEP_contrast_exact : NodeMeta :=
  { decl := ``quatEP_contrast_exact, rung := 0, kind := .proven, root := .rooted,
    imports := ["MODELING DEFINITIONS: drive, frozen inhibition, and nudge are explicit definitions (only coupling is identified with motherEnergy)",
                "HYPOTHESIS: C^2 stationary equilibrium sheet q*(θ, β) near (0, 0) (IFT existence not constructed in Lean; nondegeneracy and same-branch ±β settling are hypotheses)",
                "UNTIED PERTURBATION: carries factor -1/2 per untied entry Δ_ij; for Hermitian-tied off-diagonal blocks (Q[H,M] = Q[M,H]ᴴ) see quatEP_contrast_hermBlockBond"],
    title := "EXACT QUATERNION EP CONTRAST THEOREM (UNTIED Δ): d/dθ|_{θ=0} L(q*(θ, 0)) = d/dβ|_{β=0} (-(1/2) ∑_{i,j} ⟪Δ_ij, q*_i(0, β) * star (q*_j(0, β))⟫) via Schwarz symmetry",
    paper := "MotherSpineSU2SL.lean" }

def node_quatEP_contrast_hermBlockBond : NodeMeta :=
  { decl := ``quatEP_contrast_hermBlockBond, rung := 0, kind := .proven, root := .rooted,
    imports := ["MODELING DEFINITIONS: drive, frozen inhibition, and nudge are explicit definitions (only coupling is identified with motherEnergy)",
                "HYPOTHESIS: C^2 stationary equilibrium sheet q*(θ, β) near (0, 0) (IFT existence not constructed in Lean; nondegeneracy and same-branch ±β settling are hypotheses)",
                "SCOPE: body Q[M,H] EP path under Hermitian tie Q[H,M] = Q[M,H]ᴴ for per-trial loss L with fixed chosen code c; excludes transport learning paths, competition controller, bell/lit masking, finite-β bias, ENTRY_CAP, and finite-step residuals; write_keys (Q[H,S]) is a partial gradient with controller frozen"],
    title := "EXACT QUATERNION EP CONTRAST (HERMITIAN-TIED DISJOINT BLOCK Q[B,A] = Q[A,B]ᴴ): d/dθ|_{θ=0} L(q*(θ, 0)) = d/dβ|_{β=0} (-Re ∑_{i∈A, j∈B} (star q*_i) ΔB_ij q*_j)",
    paper := "MotherSpineSU2SL.lean; su2_organism.py::learn_from_reward" }

def node_quatEP_centered_hermBond_tendsto : NodeMeta :=
  { decl := ``quatEP_centered_hermBond_tendsto, rung := 0, kind := .proven, root := .rooted,
    imports := ["MODELING DEFINITIONS: drive, frozen inhibition, and nudge are explicit definitions (only coupling is identified with motherEnergy)",
                "HYPOTHESIS: C^2 stationary equilibrium sheet q*(θ, β) near (0, 0) (IFT existence not constructed in Lean; nondegeneracy and same-branch ±β settling are hypotheses)",
                "SCOPE: β → 0 limit for per-trial loss L with fixed chosen code c under Hermitian tie Q_{j0,i0} = Q_{i0,j0}^*; production differs by finite β (O(β²) bias), bell/lit gate masking, fixed sampled c & oracle reward, ENTRY_CAP clipping, and finite relaxation tolerance"],
    title := "SYMMETRIC ±β QUATERNION EP LIMIT (HERMITIAN-TIED BOND Q_{j0,i0} = Q_{i0,j0}^*): ⟪δ, (q^+_{i0}(q^+_{j0})^* − q^-_{i0}(q^-_{j0})^*) / (2β)⟫ → −d/dθ|_{θ=0} L(q*(θ, 0)) as β → 0",
    paper := "MotherSpineSU2SL.lean" }

def node_quatEP_centered_hermBlockBond_tendsto : NodeMeta :=
  { decl := ``quatEP_centered_hermBlockBond_tendsto, rung := 0, kind := .proven, root := .rooted,
    imports := ["MODELING DEFINITIONS: drive, frozen inhibition, and nudge are explicit definitions (only coupling is identified with motherEnergy)",
                "HYPOTHESIS: C^2 stationary equilibrium sheet q*(θ, β) near (0, 0) (IFT existence not constructed in Lean; nondegeneracy and same-branch ±β settling are hypotheses)",
                "SCOPE: β → 0 limit of the Hermitian-tied block update (Q[B,A] = Q[A,B]ᴴ) for per-trial loss L with fixed chosen code c; production learn_from_reward differs by finite β (O(β²) bias), bell/lit gate masking, fixed sampled c & oracle reward, ENTRY_CAP clipping, and finite relaxation tolerance; transport paths and competition controller excluded; write_keys is a partial gradient with controller frozen"],
    title := "SYMMETRIC ±β QUATERNION EP LIMIT (HERMITIAN-TIED BLOCK Q[B,A] = Q[A,B]ᴴ): ∑_{i∈A,j∈B} ⟪ΔB_ij, (q^+_i(q^+_j)^* − q^-_i(q^-_j)^*) / (2β)⟫ → −d/dθ|_{θ=0} L(q*(θ, 0)) as β → 0",
    paper := "MotherSpineSU2SL.lean; su2_organism.py::learn_from_reward" }

def node_quatEP_centered_pos_of_drift_zero : NodeMeta :=
  { decl := ``quatEP_centered_pos_of_drift_zero, rung := 0, kind := .proven, root := .rooted,
    imports := ["MODELING DEFINITIONS: drive, frozen inhibition, and L_+ nudge are explicit definitions (only coupling is identified with motherEnergy)",
                "HYPOTHESIS: C^2 fixed-point sheet of quatExtendedPosDrift = 0 near (0, 0) (IFT existence not constructed in Lean; nondegeneracy and same-branch ±β settling are hypotheses)",
                "SCOPE: β → 0 limit for Reward = 1 per-trial L_+ with fixed chosen code c, Hermitian Q, lam = 0, and Hermitian tie Q[B,A] = Q[A,B]ᴴ; production learn_from_reward differs by finite β, bell/lit gate masking, ENTRY_CAP clipping, and finite relaxation tolerance"],
    title := "DRIFT-EQUATION ±β QUATERNION EP LIMIT (REWARD = 1 L_+, HERMITIAN-TIED BLOCK Q[B,A] = Q[A,B]ᴴ): centered outer-product contrast on a C^2 sheet of quatExtendedPosDrift = 0 converges to −∂L_+/∂θ as β → 0",
    paper := "MotherSpineSU2SL.lean; su2_organism.py::_nb_relax_full_body, learn_from_reward" }

def node_quatEP_centered_neg_of_drift_zero : NodeMeta :=
  { decl := ``quatEP_centered_neg_of_drift_zero, rung := 0, kind := .proven, root := .rooted,
    imports := ["MODELING DEFINITIONS: drive, frozen inhibition, and L_- nudge are explicit definitions (only coupling is identified with motherEnergy)",
                "HYPOTHESIS: C^2 fixed-point sheet of quatExtendedNegDrift = 0 near (0, 0) (IFT existence not constructed in Lean; nondegeneracy and same-branch ±β settling are hypotheses)",
                "SCOPE: β → 0 limit for Reward = 0 per-trial L_- with fixed chosen code c, Hermitian Q, lam = 0, and Hermitian tie Q[B,A] = Q[A,B]ᴴ; production learn_from_reward differs by finite β, bell/lit gate masking, ENTRY_CAP clipping, and finite relaxation tolerance"],
    title := "DRIFT-EQUATION ±β QUATERNION EP LIMIT (REWARD = 0 L_-, HERMITIAN-TIED BLOCK Q[B,A] = Q[A,B]ᴴ): centered outer-product contrast on a C^2 sheet of quatExtendedNegDrift = 0 converges to −∂L_-/∂θ as β → 0",
    paper := "MotherSpineSU2SL.lean; su2_organism.py::_nb_relax_full_body, learn_from_reward" }

end Foundation.Rung0.MotherSpineSU2SL
