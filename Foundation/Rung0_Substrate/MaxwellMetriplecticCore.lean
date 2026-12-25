/-
Rung 0 (substrate) — THE MAXWELL STEP (PART 1 OF 3):
BATH-AUGMENTED EXACT GENERIC LIFT, ARBITRARY-DIMENSIONAL EPISODE-PLANE LIE–POISSON REALIZATION,
JACOBI / EQUIVARIANCE / LINEAR-SKEW OBSTRUCTIONS, COORDINATE-FREE CLIFFORD METRIPLECTIC LIFT,
AND `U10` CONTRACTIVE TRANSPORT AFFINE-PROJECTION GRADIENT FLOW & HALMOS DILATION.

Part 1 of the Phase 2 Lean 4 formalization of `docs/MAXWELL_UNIFIED_DERIVATION.md` (Nodes 1–6 of 13):
  1. `bath_generic_lift_degeneracy_and_energy_entropy_balance` (`.mathematics`, `standalone_mathematics`)
  2. `maxwell_bath_lift_rooted_spine_coherence_ascent` (`.rooted`, `spine_law_strict`)
  3. `episode_plane_lie_poisson_order_and_jacobi_obstructions` (`.mathematics`, `standalone_mathematics`)
  4. `episode_plane_cayley_zero_spine_capital_cost_and_cycle_witness` (`.rooted`, `spine_law_strict`)
  5. `clifford_bivector_homomorphism_and_reversion_unit_metriplectic` (`.mathematics`, `standalone_mathematics`)
  6. `transport_affine_projection_gradient_contraction_and_halmos_dilation` (`.mathematics`, `standalone_mathematics`)

Strictly Rung 0 (zero Rung-2 imports), zero `sorry`, zero `admit`, zero `native_decide`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MotherPrimitive
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Rung0_Substrate.DrivenCoherenceAscent
import Foundation.Rung0_Substrate.LivingLLGGyrotropicCoherence
import Foundation.Rung0_Substrate.HankelRealizationEntanglement

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.MaxwellMetriplecticCore

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.SpineCoherenceAscent
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.CliffordMotherPrimitive
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Rung0.FiniteStepAlternatingCoherenceAscent
open Foundation.Rung0.LivingLLGGyrotropicCoherence
open Foundation.Rung0.DrivenCoherenceAscent
open Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.HankelRealizationEntanglement
open scoped BigOperators Matrix Quaternion RealInnerProductSpace

noncomputable section

/-! ## Section 1 — Bath-Augmented Exact GENERIC Lift & Rank-1 Mother Embedding -/

section BathGenericLift

/-- Ideal-bath augmented reversible operator `L̂ = blockDiag(L, 0)` on `ι ⊕ Fin 1`. -/
def bathL {ι : Type*} [Fintype ι] [DecidableEq ι] (L : Matrix ι ι ℝ) :
    Matrix (ι ⊕ Fin 1) (ι ⊕ Fin 1) ℝ :=
  Matrix.fromBlocks L 0 0 0

/-- Bath-coupling rectangular lift `B(h) = [I; -hᵀ] : Matrix (ι ⊕ Fin 1) ι ℝ`. -/
def bathB {ι : Type*} [Fintype ι] [DecidableEq ι] (h : ι → ℝ) : Matrix (ι ⊕ Fin 1) ι ℝ :=
  Matrix.of fun r j =>
    match r with
    | Sum.inl i => if i = j then 1 else 0
    | Sum.inr _ => -(h j)

/-- Ideal-bath augmented dissipative operator `M̂ = T • B(h) * M * B(h)ᵀ` on `ι ⊕ Fin 1`. -/
def bathM {ι : Type*} [Fintype ι] [DecidableEq ι] (T : ℝ) (M : Matrix ι ι ℝ) (h : ι → ℝ) :
    Matrix (ι ⊕ Fin 1) (ι ⊕ Fin 1) ℝ :=
  T • (bathB h * M * (bathB h)ᵀ)

/-- Augmented total-energy gradient `∇E = (h, 1)` on `ι ⊕ Fin 1`. -/
def bathGradE {ι : Type*} (h : ι → ℝ) : ι ⊕ Fin 1 → ℝ :=
  Sum.elim h (fun _ => (1 : ℝ))

/-- Augmented total-entropy gradient `∇S = (s, 1/T)` on `ι ⊕ Fin 1`. -/
def bathGradS {ι : Type*} (s : ι → ℝ) (T : ℝ) : ι ⊕ Fin 1 → ℝ :=
  Sum.elim s (fun _ => T⁻¹)

/-- Rank-1 ambient matrix embedding `U_i = x_i e₀ᵀ` (real matrix regarded as complex) into
`MotherPrimitive.motherEnergy`. -/
def rankOneMat {D : ℕ} (x e₀ : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℂ :=
  Matrix.of fun a b => ((x a * e₀ b : ℝ) : ℂ)

/-- Real matrix lifted entrywise into `Matrix (Fin D) (Fin D) ℂ`. -/
def realToComplexMat {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℂ :=
  Matrix.of fun a b => ((R a b : ℝ) : ℂ)

/-- Linear functional `v ↦ g ⬝ᵥ v` on `ι → ℝ` as a continuous linear map. -/
def dotCLM {ι : Type*} [Fintype ι] (g : ι → ℝ) : (ι → ℝ) →L[ℝ] ℝ :=
  ∑ i : ι, g i • (ContinuousLinearMap.proj i : (ι → ℝ) →L[ℝ] ℝ)

/-- Whole-network skew-symmetric LLG gyrotropic precession block on `(Fin n × Fin 3) ⊕ Fin m`:
acts on each spin site by `+γ_i [x_i]×` so `L *ᵥ (-H_i) = -γ_i (x_i × H_i)`, and `0` on bonds. -/
def llgClrSysL {n m : ℕ} (γ : Fin n → ℝ) (x : Fin n → Fin 3 → ℝ) :
    Matrix ((Fin n × Fin 3) ⊕ Fin m) ((Fin n × Fin 3) ⊕ Fin m) ℝ :=
  Matrix.of fun r c =>
    match r, c with
    | Sum.inl (i, a), Sum.inl (j, b) => if i = j then γ i * crossMat3 (x i) a b else 0
    | _, _ => 0

/-- Whole-network symmetric PSD LLG + `vecProfileClr` dissipative mobility block on
`(Fin n × Fin 3) ⊕ Fin m`: `α (I - x_i x_iᵀ)` on spins and `diag(η_e P.R(k_e))` on bonds. -/
def llgClrSysM (P : CLRProfile) {n m : ℕ} (α : ℝ) (η : Fin m → ℝ)
    (x : Fin n → Fin 3 → ℝ) (k : Fin m → ℝ) :
    Matrix ((Fin n × Fin 3) ⊕ Fin m) ((Fin n × Fin 3) ⊕ Fin m) ℝ :=
  Matrix.of fun r c =>
    match r, c with
    | Sum.inl (i, a), Sum.inl (j, b) =>
        if i = j then α * (1 - Matrix.vecMulVec (x i) (x i)) a b else 0
    | Sum.inr e, Sum.inr e' => if e = e' then η e * P.R (k e) else 0
    | _, _ => 0

/-- Whole-network free-capital gradient `(effField g k h x, c_e - U'_{P,0}(r, k_e))` on
`(Fin n × Fin 3) ⊕ Fin m`. -/
def llgClrGradF (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
    (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (k : Fin m → ℝ) :
    (Fin n × Fin 3) ⊕ Fin m → ℝ :=
  Sum.elim (fun p => effField g k h x p.1 p.2)
    (fun e => dotProduct (x (g.src e)) (x (g.dst e)) - profileCostSlope P r (k e))

private lemma dotCLM_apply {ι : Type*} [Fintype ι] (g v : ι → ℝ) :
    dotCLM g v = dotProduct g v := by
  simp [dotCLM, dotProduct, ContinuousLinearMap.sum_apply]

private lemma bathL_skew {ι : Type*} [Fintype ι] [DecidableEq ι]
    {L : Matrix ι ι ℝ} (hL : Lᵀ = -L) :
    (bathL L)ᵀ = -bathL L := by
  unfold bathL
  rw [Matrix.fromBlocks_transpose, hL, Matrix.fromBlocks_neg]
  simp

private lemma bathM_symm {ι : Type*} [Fintype ι] [DecidableEq ι] (T : ℝ)
    {M : Matrix ι ι ℝ} (hM : Mᵀ = M) (h : ι → ℝ) :
    (bathM T M h)ᵀ = bathM T M h := by
  unfold bathM
  rw [Matrix.transpose_smul, Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose,
    hM, Matrix.mul_assoc]

private lemma bathM_psd {ι : Type*} [Fintype ι] [DecidableEq ι] {T : ℝ} (hT : 0 ≤ T)
    {M : Matrix ι ι ℝ} (hM_psd : ∀ w : ι → ℝ, 0 ≤ dotProduct w (M *ᵥ w)) (h : ι → ℝ)
    (v : ι ⊕ Fin 1 → ℝ) :
    0 ≤ dotProduct v (bathM T M h *ᵥ v) := by
  unfold bathM
  rw [Matrix.smul_mulVec, dotProduct_smul, smul_eq_mul, Matrix.mul_assoc, ← Matrix.mulVec_mulVec,
    ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
  exact mul_nonneg hT (hM_psd ((bathB h)ᵀ *ᵥ v))

private lemma bathB_transpose_mulVec {ι : Type*} [Fintype ι] [DecidableEq ι]
    (h : ι → ℝ) (v : ι ⊕ Fin 1 → ℝ) :
    (bathB h)ᵀ *ᵥ v = fun j => v (Sum.inl j) - v (Sum.inr 0) * h j := by
  funext j
  simp only [Matrix.mulVec, dotProduct, Fintype.sum_sum_type, Fin.sum_univ_one,
    Matrix.transpose_apply, bathB, Matrix.of_apply]
  have h1 : ∑ i : ι, (if i = j then (1 : ℝ) else 0) * v (Sum.inl i) = v (Sum.inl j) := by
    rw [Finset.sum_eq_single j]
    · simp
    · intro i _ hij; simp [hij]
    · intro hj; exact absurd (Finset.mem_univ j) hj
  rw [h1]; ring

private lemma bathB_mulVec {ι : Type*} [Fintype ι] [DecidableEq ι] (h w : ι → ℝ) :
    bathB h *ᵥ w = Sum.elim w (fun _ => -dotProduct h w) := by
  funext r
  cases r with
  | inl i =>
    simp only [Matrix.mulVec, dotProduct, bathB, Matrix.of_apply, Sum.elim_inl]
    rw [Finset.sum_eq_single i]
    · simp
    · intro j _ hji; simp [Ne.symm hji]
    · intro hi; exact absurd (Finset.mem_univ i) hi
  | inr _ =>
    simp only [Matrix.mulVec, dotProduct, bathB, Matrix.of_apply, Sum.elim_inr, neg_mul,
      Finset.sum_neg_distrib]

private lemma bathB_transpose_gradE {ι : Type*} [Fintype ι] [DecidableEq ι] (h : ι → ℝ) :
    (bathB h)ᵀ *ᵥ bathGradE h = 0 := by
  rw [bathB_transpose_mulVec]
  funext j
  simp [bathGradE]

private lemma bathB_transpose_gradS {ι : Type*} [Fintype ι] [DecidableEq ι]
    (h s : ι → ℝ) {T : ℝ} (hT : T ≠ 0) :
    (bathB h)ᵀ *ᵥ bathGradS s T = T⁻¹ • (T • s - h) := by
  rw [bathB_transpose_mulVec]
  funext j
  simp only [bathGradS, Sum.elim_inl, Sum.elim_inr, Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
  field_simp [hT]

private lemma bathM_mulVec_gradE {ι : Type*} [Fintype ι] [DecidableEq ι]
    (T : ℝ) (M : Matrix ι ι ℝ) (h : ι → ℝ) :
    bathM T M h *ᵥ bathGradE h = 0 := by
  unfold bathM
  rw [Matrix.smul_mulVec, Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
    bathB_transpose_gradE, Matrix.mulVec_zero, Matrix.mulVec_zero, smul_zero]

private lemma bathM_mulVec_gradS {ι : Type*} [Fintype ι] [DecidableEq ι]
    {T : ℝ} (hT : T ≠ 0) (M : Matrix ι ι ℝ) (h s : ι → ℝ) :
    bathM T M h *ᵥ bathGradS s T =
      Sum.elim (M *ᵥ (T • s - h)) (fun _ => -dotProduct h (M *ᵥ (T • s - h))) := by
  unfold bathM
  rw [Matrix.smul_mulVec, Matrix.mul_assoc, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
    bathB_transpose_gradS h s hT, Matrix.mulVec_smul, Matrix.mulVec_smul, smul_smul,
    mul_inv_cancel₀ hT, one_smul, bathB_mulVec]

private lemma bathL_mulVec_sumElim {ι : Type*} [Fintype ι] [DecidableEq ι]
    (L : Matrix ι ι ℝ) (u : ι → ℝ) (v : Fin 1 → ℝ) :
    bathL L *ᵥ Sum.elim u v = Sum.elim (L *ᵥ u) (0 : Fin 1 → ℝ) := by
  unfold bathL
  funext r
  cases r with
  | inl i => simp [Matrix.mulVec, dotProduct, Matrix.fromBlocks]
  | inr i => simp [Matrix.mulVec, dotProduct, Matrix.fromBlocks]

private lemma bathL_mulVec_gradS_eq_zero_iff {ι : Type*} [Fintype ι] [DecidableEq ι]
    (L : Matrix ι ι ℝ) (s : ι → ℝ) (T : ℝ) :
    bathL L *ᵥ bathGradS s T = 0 ↔ L *ᵥ s = 0 := by
  unfold bathGradS
  rw [bathL_mulVec_sumElim]
  constructor
  · intro h0
    funext i
    have hi := congrFun h0 (Sum.inl i)
    simpa using hi
  · intro h0
    funext r
    cases r with
    | inl i => simpa using congrFun h0 i
    | inr i => simp

private lemma rankOneMat_bond_eq_dot {D : ℕ} (R : Matrix (Fin D) (Fin D) ℝ) (x y e₀ : Fin D → ℝ)
    (he₀ : vecNormSq e₀ = 1) :
    (Matrix.trace ((rankOneMat x e₀)ᴴ * realToComplexMat R * rankOneMat y e₀)).re =
      dotProduct x (R *ᵥ y) := by
  have htr :
      (Matrix.trace ((rankOneMat x e₀)ᴴ * realToComplexMat R * rankOneMat y e₀)).re =
        (∑ a : Fin D, e₀ a * e₀ a) * (∑ b : Fin D, x b * ∑ c : Fin D, R b c * y c) := by
    simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.conjTranspose_apply,
      rankOneMat, realToComplexMat, Matrix.of_apply, Complex.star_def, Complex.conj_ofReal,
      ← Complex.ofReal_mul, ← Complex.ofReal_sum, Complex.ofReal_re]
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun a _ => ?_
    calc
      ∑ c : Fin D, (∑ b : Fin D, x b * e₀ a * R b c) * (y c * e₀ a)
          = ∑ c : Fin D, ∑ b : Fin D, e₀ a * e₀ a * (x b * (R b c * y c)) := by
              refine Finset.sum_congr rfl fun c _ => ?_
              rw [Finset.sum_mul]
              refine Finset.sum_congr rfl fun b _ => by ring
      _ = ∑ b : Fin D, ∑ c : Fin D, e₀ a * e₀ a * (x b * (R b c * y c)) := Finset.sum_comm
      _ = e₀ a * e₀ a * ∑ b : Fin D, x b * ∑ c : Fin D, R b c * y c := by
              rw [Finset.mul_sum]
              refine Finset.sum_congr rfl fun b _ => ?_
              rw [Finset.mul_sum, Finset.mul_sum]
  rw [htr]
  have he : ∑ a : Fin D, e₀ a * e₀ a = 1 := he₀
  rw [he, one_mul]
  rfl

private lemma skew_quad_zero {ι : Type*} [Fintype ι] {L : Matrix ι ι ℝ} (hL : Lᵀ = -L) (v : ι → ℝ) :
    dotProduct v (L *ᵥ v) = 0 := by
  have h1 : dotProduct v (L *ᵥ v) = dotProduct (Lᵀ *ᵥ v) v := by
    rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
  rw [hL, Matrix.neg_mulVec, neg_dotProduct, dotProduct_comm (L *ᵥ v) v] at h1
  linarith

/-- Public helper wrapping the exact identification `s2NetworkFreeCap = sdNetworkFreeCap` directly
from `SpineSU2.su2Energy_ofQuat` for EVERY `CLRProfile P` and nonnegative `k`. -/
lemma s2NetworkFreeCap_eq_sdNetworkFreeCap_all (P : CLRProfile) {n m : ℕ} (g : BondGraph n m)
    (r : ℝ) (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) :
    s2NetworkFreeCap P g r h x hx k = sdNetworkFreeCap P g r h x k := by
  have hinner : ∀ u v : Fin 3 → ℝ, ⟪spinQuat u, spinQuat v⟫ = dotProduct u v := by
    intro u v
    rw [Quaternion.inner_def]
    unfold spinQuat dotProduct
    rw [Fin.sum_univ_three]
    simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
      Quaternion.imK_star]
    ring
  have hsu2 :
      SpineSU2.su2Energy (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx) =
        -2 * ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
    unfold spinSU2State
    rw [su2Energy_ofQuat]
    unfold quatEnergy Kr bondCoupling
    simp only [NNReal.coe_one, one_smul, one_mul, NNReal.coe_sum, hinner]
    rw [mul_neg, show -(2 : ℝ) * _ = -(2 * _) by ring, neg_inj, Finset.mul_sum]
    have hterm : ∀ (e : Fin m) (i j : Fin n),
        ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ) *
          dotProduct (x i) (x j) =
        if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0 := by
      intro e i j
      by_cases h1 : g.src e = i <;> by_cases h2 : g.dst e = j <;>
        simp [h1, h2, Real.coe_toNNReal (k e) (hk e)]
    have hsum : ∑ i : Fin n, ∑ j : Fin n,
          (∑ e : Fin m, ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ)) *
            dotProduct (x i) (x j) =
        ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
      simp_rw [Finset.sum_mul, hterm]
      calc
        ∑ i : Fin n, ∑ j : Fin n, ∑ e : Fin m,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0)
          = ∑ i : Fin n, ∑ e : Fin m, ∑ j : Fin n,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0) :=
              Finset.sum_congr rfl fun _ _ => Finset.sum_comm
        _ = ∑ e : Fin m, ∑ i : Fin n, ∑ j : Fin n,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0) :=
              Finset.sum_comm
        _ = ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
              refine Finset.sum_congr rfl fun e _ => ?_
              simp [Finset.sum_ite_eq]
    rw [← Finset.mul_sum, hsum]
  unfold s2NetworkFreeCap sdNetworkFreeCap
  rw [hsu2]
  ring

/-- **Node 1 (`bath_generic_lift_degeneracy_and_energy_entropy_balance`, `.mathematics`):**
Exact bath-augmented GENERIC lift on `ι ⊕ Fin 1` (`E = H_sys + u_B`, `S = S_int + u_B / T`,
`F_T = T S_int - H_sys`, `L̂ = blockDiag(L, 0)`, `M̂ = T B(h) M B(h)ᵀ`):
1. Skew-symmetry of `L̂`, symmetry & PSD of `M̂`, strong energy degeneracy `M̂ ∇E = 0`, exact
   necessary-and-sufficient entropy degeneracy `L̂ ∇S = 0 ↔ L ∇S_int = 0`, and exact projected
   master velocity `(L h + M (T s - h), -⟨h, M (T s - h)⟩)`.
2. Exact undriven First Law (`dE/dt = 0`) and Second Law / Free-Capital Ascent
   (`dF_T/dt = T dS/dt = ⟨g, M g⟩ ≥ 0`) derived via `HasFDerivAt.comp_hasDerivAt` along any
   differentiable state trajectory `q(t)` with `q̇ = L ∇H_sys + M (T ∇S_int - ∇H_sys)` and `L ∇S_int = 0`.
3. Full driven external-work balance along a jointly differentiable parameterized potential
   `F_dr(λ(t), q(t))` under `q̇ = L h + M g + v_ext`: explicit external power
   `w_ext = ∂_λ F_dr · λ̇ + ⟨g, v_ext⟩`, exact balance `d/dt F_dr = ⟨g, M g⟩ + w_ext`, smooth-interval
   compensated monotonicity `MonotoneOn (F_dr - W) [a, b]`, and discrete jump-work invariance
   `F_after - (W + (F_after - F_before)) = F_before - W`.
4. Exact all-dimensional rank-1 matrix embedding `U_i = x_i e₀ᵀ` into `MotherPrimitive.motherEnergy`
   for every single-link reciprocal graph (symmetrized half-weight `Kmat`). -/
theorem bath_generic_lift_degeneracy_and_energy_entropy_balance :
    (∀ {ι : Type} [Fintype ι] [DecidableEq ι] (T : ℝ) (L M : Matrix ι ι ℝ) (h s : ι → ℝ),
      0 < T → Lᵀ = -L → Mᵀ = M → (∀ w, 0 ≤ dotProduct w (M *ᵥ w)) →
      (bathL L)ᵀ = -bathL L ∧
      (bathM T M h)ᵀ = bathM T M h ∧
      (∀ v, 0 ≤ dotProduct v (bathM T M h *ᵥ v)) ∧
      bathM T M h *ᵥ bathGradE h = 0 ∧
      (bathL L *ᵥ bathGradS s T = 0 ↔ L *ᵥ s = 0) ∧
      bathL L *ᵥ bathGradE h + bathM T M h *ᵥ bathGradS s T =
        Sum.elim (L *ᵥ h + M *ᵥ (T • s - h)) (fun _ => -dotProduct h (M *ᵥ (T • s - h)))) ∧
    (∀ {ι : Type} [Fintype ι] [DecidableEq ι] (T t : ℝ) (L M : Matrix ι ι ℝ)
      (H_sys S_int : (ι → ℝ) → ℝ) (q : ℝ → ι → ℝ) (uB : ℝ → ℝ) (h s : ι → ℝ),
      0 < T → Lᵀ = -L → (∀ w, 0 ≤ dotProduct w (M *ᵥ w)) → L *ᵥ s = 0 →
      let g := T • s - h
      HasFDerivAt H_sys (dotCLM h) (q t) →
      HasFDerivAt S_int (dotCLM s) (q t) →
      HasDerivAt q (L *ᵥ h + M *ᵥ g) t →
      HasDerivAt uB (-dotProduct h (M *ᵥ g)) t →
      HasDerivAt (fun τ => H_sys (q τ) + uB τ) 0 t ∧
      HasDerivAt (fun τ => S_int (q τ) + uB τ / T) (T⁻¹ * dotProduct g (M *ᵥ g)) t ∧
      HasDerivAt (fun τ => T * S_int (q τ) - H_sys (q τ)) (dotProduct g (M *ᵥ g)) t ∧
      0 ≤ deriv (fun τ => T * S_int (q τ) - H_sys (q τ)) t) ∧
    ((∀ {ι : Type} [Fintype ι] [DecidableEq ι] (T t dF_dlam lamdot : ℝ) (L M : Matrix ι ι ℝ)
      (F_dr : ℝ × (ι → ℝ) → ℝ) (lam : ℝ → ℝ) (q : ℝ → ι → ℝ) (h s v_ext : ι → ℝ),
      Lᵀ = -L → L *ᵥ s = 0 →
      let g := T • s - h
      let w_ext := dF_dlam * lamdot + dotProduct g v_ext
      HasFDerivAt F_dr
        (dF_dlam • ContinuousLinearMap.fst ℝ ℝ (ι → ℝ) +
          (dotCLM g).comp (ContinuousLinearMap.snd ℝ ℝ (ι → ℝ))) (lam t, q t) →
      HasDerivAt lam lamdot t →
      HasDerivAt q (L *ᵥ h + M *ᵥ g + v_ext) t →
      HasDerivAt (fun τ => F_dr (lam τ, q τ)) (dotProduct g (M *ᵥ g) + w_ext) t) ∧
     (∀ {ι : Type} [Fintype ι] [DecidableEq ι] (T a b : ℝ)
      (L M : ℝ → Matrix ι ι ℝ) (F_dr : ℝ × (ι → ℝ) → ℝ)
      (lam W dF_dlam lamdot : ℝ → ℝ) (q h s v_ext : ℝ → ι → ℝ),
      (∀ τ ∈ Set.Icc a b,
        (L τ)ᵀ = -L τ ∧ (∀ w, 0 ≤ dotProduct w (M τ *ᵥ w)) ∧ L τ *ᵥ s τ = 0 ∧
        HasFDerivAt F_dr
          (dF_dlam τ • ContinuousLinearMap.fst ℝ ℝ (ι → ℝ) +
            (dotCLM (T • s τ - h τ)).comp (ContinuousLinearMap.snd ℝ ℝ (ι → ℝ))) (lam τ, q τ) ∧
        HasDerivAt lam (lamdot τ) τ ∧
        HasDerivAt q (L τ *ᵥ h τ + M τ *ᵥ (T • s τ - h τ) + v_ext τ) τ ∧
        HasDerivAt W (dF_dlam τ * lamdot τ + dotProduct (T • s τ - h τ) (v_ext τ)) τ) →
      MonotoneOn (fun τ => F_dr (lam τ, q τ) - W τ) (Set.Icc a b)) ∧
     (∀ (F_before F_after W : ℝ),
      let ΔW := F_after - F_before
      F_after - (W + ΔW) = F_before - W)) ∧
    (∀ {D N m : ℕ} (g : BondGraph N m) (k : Fin m → ℝ)
      (Rlink : Fin N → Fin N → Matrix (Fin D) (Fin D) ℝ)
      (x : Fin N → Fin D → ℝ) (e₀ : Fin D → ℝ),
      (∀ i j, Rlink j i = (Rlink i j)ᵀ) →
      vecNormSq e₀ = 1 →
      let Kmat : Fin N → Fin N → ℝ := fun i j =>
        (1 / 2 : ℝ) * ∑ e : Fin m,
          ((if g.src e = i ∧ g.dst e = j then k e else 0) +
           (if g.dst e = i ∧ g.src e = j then k e else 0))
      motherEnergy Kmat (fun i j => realToComplexMat (Rlink i j)) (fun i => rankOneMat (x i) e₀) =
        - ∑ e : Fin m, k e * dotProduct (x (g.src e)) (Rlink (g.src e) (g.dst e) *ᵥ x (g.dst e))) := by
  have hdriven_pt :
      ∀ {ι : Type} [Fintype ι] [DecidableEq ι] (T t dF_dlam lamdot : ℝ) (L M : Matrix ι ι ℝ)
        (F_dr : ℝ × (ι → ℝ) → ℝ) (lam : ℝ → ℝ) (q : ℝ → ι → ℝ) (h s v_ext : ι → ℝ),
        Lᵀ = -L → L *ᵥ s = 0 →
        let g := T • s - h
        let w_ext := dF_dlam * lamdot + dotProduct g v_ext
        HasFDerivAt F_dr
          (dF_dlam • ContinuousLinearMap.fst ℝ ℝ (ι → ℝ) +
            (dotCLM g).comp (ContinuousLinearMap.snd ℝ ℝ (ι → ℝ))) (lam t, q t) →
        HasDerivAt lam lamdot t →
        HasDerivAt q (L *ᵥ h + M *ᵥ g + v_ext) t →
        HasDerivAt (fun τ => F_dr (lam τ, q τ)) (dotProduct g (M *ᵥ g) + w_ext) t := by
    intro ι _ _ T t dF_dlam lamdot L M F_dr lam q h s v_ext hL hLs g w_ext dF dlam dq
    have hLhh : dotProduct h (L *ᵥ h) = 0 := skew_quad_zero hL h
    have hLsh : dotProduct s (L *ᵥ h) = 0 := by
      have h1 : dotProduct s (L *ᵥ h) = dotProduct (Lᵀ *ᵥ s) h := by
        rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
      rw [hL, Matrix.neg_mulVec, hLs, neg_zero, zero_dotProduct] at h1
      exact h1
    have hLgh : dotProduct g (L *ᵥ h) = 0 := by
      dsimp only [g]; rw [sub_dotProduct, smul_dotProduct, hLsh, hLhh, smul_zero, sub_self]
    have hcomp := dF.comp_hasDerivAt t (dlam.prodMk dq)
    refine hcomp.congr_deriv ?_
    change (dF_dlam • ContinuousLinearMap.fst ℝ ℝ (ι → ℝ)) (lamdot, L *ᵥ h + M *ᵥ g + v_ext) +
      ((dotCLM g).comp (ContinuousLinearMap.snd ℝ ℝ (ι → ℝ))) (lamdot, L *ᵥ h + M *ᵥ g + v_ext) = _
    simp only [ContinuousLinearMap.smul_apply, ContinuousLinearMap.comp_apply,
      ContinuousLinearMap.coe_fst', ContinuousLinearMap.coe_snd', smul_eq_mul, dotCLM_apply]
    rw [dotProduct_add, dotProduct_add, hLgh, zero_add]
    dsimp only [w_ext]; ring
  refine ⟨?_, ?_, ⟨hdriven_pt, ?_, fun _ _ _ => by ring⟩, ?_⟩
  · intro ι _ _ T L M h s hT hL hM hM_psd
    refine ⟨bathL_skew hL, bathM_symm T hM h, bathM_psd hT.le hM_psd h, bathM_mulVec_gradE T M h,
      bathL_mulVec_gradS_eq_zero_iff L s T, ?_⟩
    unfold bathGradE
    rw [bathL_mulVec_sumElim, bathM_mulVec_gradS hT.ne' M h s]
    funext r
    cases r with
    | inl i => simp
    | inr i => simp
  · intro ι _ _ T t L M H_sys S_int q uB h s hT hL hM_psd hLs g dH_f dS_f dq duB
    have dH : HasDerivAt (fun τ => H_sys (q τ)) (dotProduct h (L *ᵥ h + M *ᵥ g)) t := by
      have := dH_f.comp_hasDerivAt t dq
      rwa [dotCLM_apply] at this
    have dS : HasDerivAt (fun τ => S_int (q τ)) (dotProduct s (L *ᵥ h + M *ᵥ g)) t := by
      have := dS_f.comp_hasDerivAt t dq
      rwa [dotCLM_apply] at this
    have hLhh : dotProduct h (L *ᵥ h) = 0 := skew_quad_zero hL h
    have hLsh : dotProduct s (L *ᵥ h) = 0 := by
      have h1 : dotProduct s (L *ᵥ h) = dotProduct (Lᵀ *ᵥ s) h := by
        rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
      rw [hL, Matrix.neg_mulVec, hLs, neg_zero, zero_dotProduct] at h1
      exact h1
    have hvq_h : dotProduct h (L *ᵥ h + M *ᵥ g) = dotProduct h (M *ᵥ g) := by
      rw [dotProduct_add, hLhh, zero_add]
    have hvq_s : dotProduct s (L *ᵥ h + M *ᵥ g) = dotProduct s (M *ᵥ g) := by
      rw [dotProduct_add, hLsh, zero_add]
    have hE : HasDerivAt (fun τ => H_sys (q τ) + uB τ) 0 t := by
      have := dH.add duB
      refine this.congr_deriv ?_
      rw [hvq_h]; ring
    have hF : HasDerivAt (fun τ => T * S_int (q τ) - H_sys (q τ)) (dotProduct g (M *ᵥ g)) t := by
      have := (dS.const_mul T).sub dH
      refine this.congr_deriv ?_
      rw [hvq_s, hvq_h]
      dsimp only [g]
      rw [sub_dotProduct, smul_dotProduct, smul_eq_mul]
    have hS : HasDerivAt (fun τ => S_int (q τ) + uB τ / T) (T⁻¹ * dotProduct g (M *ᵥ g)) t := by
      have := dS.add (duB.div_const T)
      refine this.congr_deriv ?_
      rw [hvq_s]
      dsimp only [g]
      rw [sub_dotProduct, smul_dotProduct, smul_eq_mul]
      field_simp [hT.ne']
      ring
    refine ⟨hE, hS, hF, ?_⟩
    rw [hF.deriv]; exact hM_psd g
  · intro ι _ _ T a b L M F_dr lam W dF_dlam lamdot q h s v_ext hall
    have hdiff : ∀ τ ∈ Set.Icc a b,
        HasDerivAt (fun u => F_dr (lam u, q u) - W u)
          (dotProduct (T • s τ - h τ) (M τ *ᵥ (T • s τ - h τ))) τ := by
      intro τ hτ
      obtain ⟨hL, _, hLs, dF, dlam, dq, dW⟩ := hall τ hτ
      have hbal := hdriven_pt T τ (dF_dlam τ) (lamdot τ) (L τ) (M τ) F_dr lam q (h τ) (s τ) (v_ext τ)
        hL hLs dF dlam dq
      refine (hbal.sub dW).congr_deriv ?_; ring
    refine monotoneOn_of_deriv_nonneg (convex_Icc a b)
      (fun τ hτ => (hdiff τ hτ).continuousAt.continuousWithinAt)
      (fun τ hτ => (hdiff τ (interior_subset hτ)).differentiableAt.differentiableWithinAt)
      fun τ hτ => ?_
    have hmem := interior_subset hτ
    rw [(hdiff τ hmem).deriv]
    exact (hall τ hmem).2.1 (T • s τ - h τ)
  · intro D N m g k Rlink x e₀ hRsym he₀ Kmat
    unfold motherEnergy
    congr 1
    have hbond : ∀ i j : Fin N,
        (Matrix.trace ((rankOneMat (x i) e₀)ᴴ * realToComplexMat (Rlink i j) *
          rankOneMat (x j) e₀)).re = dotProduct (x i) (Rlink i j *ᵥ x j) :=
      fun i j => rankOneMat_bond_eq_dot (Rlink i j) (x i) (x j) e₀ he₀
    simp_rw [hbond]
    dsimp only [Kmat]
    have hsym : ∀ i j : Fin N,
        dotProduct (x j) (Rlink j i *ᵥ x i) = dotProduct (x i) (Rlink i j *ᵥ x j) := fun i j => by
      rw [hRsym i j, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.transpose_transpose,
        dotProduct_comm]
    have hswap :
        ∑ i : Fin N, ∑ j : Fin N,
          ((1 / 2 : ℝ) * ∑ e : Fin m,
            ((if g.src e = i ∧ g.dst e = j then k e else 0) +
             (if g.dst e = i ∧ g.src e = j then k e else 0))) *
            dotProduct (x i) (Rlink i j *ᵥ x j) =
        ∑ e : Fin m, (1 / 2 : ℝ) * (k e * dotProduct (x (g.src e)) (Rlink (g.src e) (g.dst e) *ᵥ x (g.dst e)) +
          k e * dotProduct (x (g.dst e)) (Rlink (g.dst e) (g.src e) *ᵥ x (g.src e))) := by
      have h1 : ∀ i j : Fin N,
          ((1 / 2 : ℝ) * ∑ e : Fin m,
            ((if g.src e = i ∧ g.dst e = j then k e else 0) +
             (if g.dst e = i ∧ g.src e = j then k e else 0))) *
            dotProduct (x i) (Rlink i j *ᵥ x j) =
          ∑ e : Fin m, (1 / 2 : ℝ) *
            ((if g.src e = i ∧ g.dst e = j then k e * dotProduct (x i) (Rlink i j *ᵥ x j) else 0) +
             (if g.dst e = i ∧ g.src e = j then k e * dotProduct (x i) (Rlink i j *ᵥ x j) else 0)) := by
        intro i j
        rw [mul_assoc, Finset.sum_mul, Finset.mul_sum]
        refine Finset.sum_congr rfl fun e _ => ?_
        split_ifs <;> ring
      simp_rw [h1]
      calc
        ∑ i : Fin N, ∑ j : Fin N, ∑ e : Fin m,
            (1 / 2 : ℝ) *
              ((if g.src e = i ∧ g.dst e = j then k e * dotProduct (x i) (Rlink i j *ᵥ x j) else 0) +
               (if g.dst e = i ∧ g.src e = j then k e * dotProduct (x i) (Rlink i j *ᵥ x j) else 0))
            = ∑ i : Fin N, ∑ e : Fin m, ∑ j : Fin N,
                (1 / 2 : ℝ) *
                  ((if g.src e = i ∧ g.dst e = j then k e * dotProduct (x i) (Rlink i j *ᵥ x j) else 0) +
                   (if g.dst e = i ∧ g.src e = j then k e * dotProduct (x i) (Rlink i j *ᵥ x j) else 0)) :=
              Finset.sum_congr rfl fun _ _ => Finset.sum_comm
        _ = ∑ e : Fin m, ∑ i : Fin N, ∑ j : Fin N,
              (1 / 2 : ℝ) *
                ((if g.src e = i ∧ g.dst e = j then k e * dotProduct (x i) (Rlink i j *ᵥ x j) else 0) +
                 (if g.dst e = i ∧ g.src e = j then k e * dotProduct (x i) (Rlink i j *ᵥ x j) else 0)) :=
              Finset.sum_comm
        _ = ∑ e : Fin m, (1 / 2 : ℝ) *
              (k e * dotProduct (x (g.src e)) (Rlink (g.src e) (g.dst e) *ᵥ x (g.dst e)) +
               k e * dotProduct (x (g.dst e)) (Rlink (g.dst e) (g.src e) *ᵥ x (g.src e))) := by
              refine Finset.sum_congr rfl fun e _ => ?_
              simp_rw [mul_add, Finset.sum_add_distrib]
              congr 1
              · rw [Finset.sum_eq_single (g.src e)]
                · rw [Finset.sum_eq_single (g.dst e)]
                  · simp
                  · intro j _ hne; simp [Ne.symm hne]
                  · intro h; exact absurd (Finset.mem_univ _) h
                · intro i _ hne
                  exact Finset.sum_eq_zero fun j _ => by simp [Ne.symm hne]
                · intro h; exact absurd (Finset.mem_univ _) h
              · rw [Finset.sum_eq_single (g.dst e)]
                · rw [Finset.sum_eq_single (g.src e)]
                  · simp
                  · intro j _ hne; simp [Ne.symm hne]
                  · intro h; exact absurd (Finset.mem_univ _) h
                · intro i _ hne
                  exact Finset.sum_eq_zero fun j _ => by simp [Ne.symm hne]
                · intro h; exact absurd (Finset.mem_univ _) h
    rw [hswap]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [hsym (g.src e) (g.dst e)]
    ring

private lemma llgClrSysL_skew {n m : ℕ} (γ : Fin n → ℝ) (x : Fin n → Fin 3 → ℝ) :
    (llgClrSysL (m := m) γ x)ᵀ = -llgClrSysL (m := m) γ x := by
  ext r c
  cases r with
  | inl p =>
    rcases p with ⟨i, a⟩
    cases c with
    | inl q =>
      rcases q with ⟨j, b⟩
      simp only [Matrix.transpose_apply, Matrix.neg_apply, llgClrSysL, Matrix.of_apply]
      by_cases h : j = i
      · subst h
        have hsk : crossMat3 (x j) b a = -crossMat3 (x j) a b := by
          fin_cases a <;> fin_cases b <;> simp [crossMat3]
        simp [hsk]
      · simp [h, Ne.symm h]
    | inr e => simp [llgClrSysL]
  | inr e =>
    cases c with
    | inl p => simp [llgClrSysL]
    | inr e' => simp [llgClrSysL]

private lemma llgClrSysM_symm_psd (P : CLRProfile) {n m : ℕ} {α : ℝ} {η : Fin m → ℝ}
    {x : Fin n → Fin 3 → ℝ} {k : Fin m → ℝ}
    (hα : 0 ≤ α) (hη : ∀ e, 0 ≤ η e) (hx : ∀ i, vecNormSq (x i) = 1) (hk : ∀ e, 0 < k e) :
    (llgClrSysM P α η x k)ᵀ = llgClrSysM P α η x k ∧
    (∀ w, 0 ≤ dotProduct w (llgClrSysM P α η x k *ᵥ w)) := by
  constructor
  · ext r c
    cases r with
    | inl p =>
      rcases p with ⟨i, a⟩
      cases c with
      | inl q =>
        rcases q with ⟨j, b⟩
        simp only [Matrix.transpose_apply, llgClrSysM, Matrix.of_apply]
        by_cases h : j = i
        · subst h
          have hsym : (1 - Matrix.vecMulVec (x j) (x j)) b a =
              (1 - Matrix.vecMulVec (x j) (x j)) a b := by
            simp only [Matrix.sub_apply, Matrix.one_apply, Matrix.vecMulVec, Matrix.of_apply,
              eq_comm, mul_comm]
          simp [hsym]
        · simp [h, Ne.symm h]
      | inr e => simp [llgClrSysM]
    | inr e =>
      cases c with
      | inl p => simp [llgClrSysM]
      | inr e' =>
        simp only [Matrix.transpose_apply, llgClrSysM, Matrix.of_apply]
        by_cases h : e' = e
        · subst h; simp
        · simp [h, Ne.symm h]
  · intro w
    have hsplit : dotProduct w (llgClrSysM P α η x k *ᵥ w) =
        α * ∑ i : Fin n, vecNormSq (tangentProjVec (x i) (fun a => w (Sum.inl (i, a)))) +
        ∑ e : Fin m, η e * P.R (k e) * (w (Sum.inr e)) ^ 2 := by
      simp only [Matrix.mulVec, dotProduct]
      rw [Fintype.sum_sum_type]
      congr 1
      · rw [Fintype.sum_prod_type, Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        set wi : Fin 3 → ℝ := fun a => w (Sum.inl (i, a))
        have hrow : ∀ a : Fin 3,
            (∑ c : (Fin n × Fin 3) ⊕ Fin m, llgClrSysM P α η x k (Sum.inl (i, a)) c * w c) =
              α * tangentProjVec (x i) wi a := by
          intro a
          rw [Fintype.sum_sum_type, Fintype.sum_prod_type]
          simp only [llgClrSysM, Matrix.of_apply, zero_mul, Finset.sum_const_zero, add_zero]
          rw [Finset.sum_eq_single i]
          · simp only [if_true, Matrix.sub_apply, Matrix.one_apply, Matrix.vecMulVec,
              Matrix.of_apply, tangentProjVec, Pi.sub_apply, Pi.smul_apply, smul_eq_mul,
              dotProduct, wi]
            rw [Fin.sum_univ_three, Fin.sum_univ_three]
            fin_cases a <;> simp <;> ring
          · intro j _ hji; exact Finset.sum_eq_zero fun b _ => by simp [Ne.symm hji]
          · intro hi; exact absurd (Finset.mem_univ i) hi
        simp_rw [hrow]
        have hproj_sq : ∑ a : Fin 3, wi a * (α * tangentProjVec (x i) wi a) =
            α * vecNormSq (tangentProjVec (x i) wi) := by
          have hm : x i 0 * x i 0 + x i 1 * x i 1 + x i 2 * x i 2 = 1 := by
            have := hx i; unfold vecNormSq dotProduct at this; rwa [Fin.sum_univ_three] at this
          unfold vecNormSq tangentProjVec
          simp only [dotProduct, Fin.sum_univ_three, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, wi]
          linear_combination
            α * (x i 0 * w (Sum.inl (i, 0)) + x i 1 * w (Sum.inl (i, 1)) +
              x i 2 * w (Sum.inl (i, 2))) ^ 2 * (-hm)
        exact hproj_sq
      · refine Finset.sum_congr rfl fun e _ => ?_
        rw [Fintype.sum_sum_type]
        simp only [llgClrSysM, Matrix.of_apply, zero_mul, Finset.sum_const_zero, zero_add]
        rw [Finset.sum_eq_single e]
        · simp; ring
        · intro e' _ hne; simp [Ne.symm hne]
        · intro he; exact absurd (Finset.mem_univ e) he
    rw [hsplit]
    have h1 : 0 ≤ α * ∑ i : Fin n, vecNormSq (tangentProjVec (x i) (fun a => w (Sum.inl (i, a)))) :=
      mul_nonneg hα (Finset.sum_nonneg fun i _ => by
        unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun a _ => mul_self_nonneg _)
    have h2 : 0 ≤ ∑ e : Fin m, η e * P.R (k e) * (w (Sum.inr e)) ^ 2 :=
      Finset.sum_nonneg fun e _ => mul_nonneg (mul_nonneg (hη e) (P.pos_on_pos (hk e)).le) (sq_nonneg _)
    linarith

private lemma llgClr_generic_velocity (P : CLRProfile) {n m : ℕ} (g : BondGraph n m)
    (r T α : ℝ) (h : Fin n → Fin 3 → ℝ) (γ : Fin n → ℝ) (η : Fin m → ℝ)
    (x : Fin n → Fin 3 → ℝ) (k : Fin m → ℝ)
    (hr : 0 < r) (hT : 0 < T) (hx : ∀ i, vecNormSq (x i) = 1) (hk : ∀ e, 0 < k e) :
    let L := llgClrSysL (m := m) γ x
    let M := llgClrSysM P α η x k
    let gradF := llgClrGradF P g r h x k
    let rate :=
      α * ∑ i : Fin n, vecNormSq (tangentProjVec (x i) (effField g k h x i)) +
      ∑ e : Fin m, η e * P.R (k e) *
        (dotProduct (x (g.src e)) (x (g.dst e)) - profileCostSlope P r (k e)) ^ 2
    bathL L *ᵥ bathGradE (-gradF) + bathM T M (-gradF) *ᵥ bathGradS 0 T =
      Sum.elim
        (Sum.elim
          (fun p => llgRHS (γ p.1) α (x p.1) (effField g k h x p.1) p.2)
          (fun e => vecProfileClr P (η e) r (x (g.src e)) (x (g.dst e)) (k e)))
        (fun _ => rate) := by
  intro L M gradF rate
  have hsum : bathL L *ᵥ bathGradE (-gradF) + bathM T M (-gradF) *ᵥ bathGradS 0 T =
      Sum.elim (L *ᵥ (-gradF) + M *ᵥ gradF) (fun _ => dotProduct gradF (M *ᵥ gradF)) := by
    unfold bathGradE
    rw [bathL_mulVec_sumElim, bathM_mulVec_gradS hT.ne' M (-gradF) 0]
    simp only [smul_zero, zero_sub, neg_neg, neg_dotProduct]
    funext r
    cases r with
    | inl i => simp
    | inr i => simp
  rw [hsum]
  have h_inl : L *ᵥ (-gradF) + M *ᵥ gradF =
      Sum.elim
        (fun p => llgRHS (γ p.1) α (x p.1) (effField g k h x p.1) p.2)
        (fun e => vecProfileClr P (η e) r (x (g.src e)) (x (g.dst e)) (k e)) := by
    funext q
    cases q with
    | inl p =>
      rcases p with ⟨i, a⟩
      have hL_row : (L *ᵥ (-gradF)) (Sum.inl (i, a)) = -(γ i • cross3 (x i) (effField g k h x i)) a := by
        simp only [L, llgClrSysL, gradF, llgClrGradF, Matrix.mulVec, dotProduct, Fintype.sum_sum_type,
          Fintype.sum_prod_type, Matrix.of_apply, zero_mul, Finset.sum_const_zero, add_zero,
          Pi.neg_apply, Sum.elim_inl]
        rw [Finset.sum_eq_single i]
        · simp only [if_true, Fin.sum_univ_three, crossMat3, cross3, Matrix.of_apply,
            Pi.smul_apply, smul_eq_mul]
          fin_cases a <;> simp <;> ring
        · intro j _ hji; exact Finset.sum_eq_zero fun b _ => by simp [Ne.symm hji]
        · intro hi; exact absurd (Finset.mem_univ i) hi
      have hM_row : (M *ᵥ gradF) (Sum.inl (i, a)) =
          -(α • cross3 (x i) (cross3 (x i) (effField g k h x i))) a := by
        have hm : x i 0 * x i 0 + x i 1 * x i 1 + x i 2 * x i 2 = 1 := by
          have := hx i; unfold vecNormSq dotProduct at this; rwa [Fin.sum_univ_three] at this
        simp only [M, llgClrSysM, gradF, llgClrGradF, Matrix.mulVec, dotProduct, Fintype.sum_sum_type,
          Fintype.sum_prod_type, Matrix.of_apply, zero_mul, Finset.sum_const_zero, add_zero,
          Sum.elim_inl]
        rw [Finset.sum_eq_single i]
        · simp only [if_true, Fin.sum_univ_three, Matrix.sub_apply, Matrix.one_apply,
            Matrix.vecMulVec, Matrix.of_apply, cross3, Pi.smul_apply, smul_eq_mul]
          fin_cases a
          · simp; linear_combination α * effField g k h x i 0 * (-hm)
          · simp; linear_combination α * effField g k h x i 1 * (-hm)
          · simp; linear_combination α * effField g k h x i 2 * (-hm)
        · intro j _ hji; exact Finset.sum_eq_zero fun b _ => by simp [Ne.symm hji]
        · intro hi; exact absurd (Finset.mem_univ i) hi
      simp only [Pi.add_apply, Sum.elim_inl, hL_row, hM_row, llgRHS, Pi.sub_apply, Pi.smul_apply,
        smul_eq_mul]
      ring
    | inr e =>
      have hL_row : (L *ᵥ (-gradF)) (Sum.inr e) = 0 := by
        simp [L, llgClrSysL, Matrix.mulVec, dotProduct]
      have hM_row : (M *ᵥ gradF) (Sum.inr e) =
          vecProfileClr P (η e) r (x (g.src e)) (x (g.dst e)) (k e) := by
        have hdot_le : |dotProduct (x (g.src e)) (x (g.dst e))| ≤ 1 := by
          have hcs : (dotProduct (x (g.src e)) (x (g.dst e))) ^ 2 ≤
              vecNormSq (x (g.src e)) * vecNormSq (x (g.dst e)) := by
            unfold vecNormSq dotProduct
            simpa only [sq] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (x (g.src e)) (x (g.dst e))
          rw [hx (g.src e), hx (g.dst e), mul_one] at hcs
          have hsq := Real.sqrt_le_sqrt hcs
          rwa [Real.sqrt_sq_eq_abs, Real.sqrt_one] at hsq
        have hcos : Real.cos (vecBondAngle (x (g.src e)) (x (g.dst e))) =
            dotProduct (x (g.src e)) (x (g.dst e)) :=
          Real.cos_arccos (abs_le.mp hdot_le).1 (abs_le.mp hdot_le).2
        simp only [M, llgClrSysM, gradF, llgClrGradF, Matrix.mulVec, dotProduct, Fintype.sum_sum_type,
          Matrix.of_apply, zero_mul, Finset.sum_const_zero, zero_add, Sum.elim_inr]
        rw [Finset.sum_eq_single e]
        · simp only [if_true]
          unfold vecProfileClr profileClr profileCostSlope
          rw [hcos]
          have hRne : P.R (k e) ≠ 0 := (P.pos_on_pos (hk e)).ne'
          simp only [dotProduct]
          field_simp [hr.ne', hRne]
        · intro e' _ hne; simp [Ne.symm hne]
        · intro he; exact absurd (Finset.mem_univ e) he
      simp [Pi.add_apply, hL_row, hM_row]
  have h_inr : dotProduct gradF (M *ᵥ gradF) = rate := by
    simp only [Matrix.mulVec, dotProduct]
    rw [Fintype.sum_sum_type]
    congr 1
    · rw [Fintype.sum_prod_type, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      have hm : x i 0 * x i 0 + x i 1 * x i 1 + x i 2 * x i 2 = 1 := by
        have := hx i; unfold vecNormSq dotProduct at this; rwa [Fin.sum_univ_three] at this
      have hrow : ∀ a : Fin 3,
          (∑ c : (Fin n × Fin 3) ⊕ Fin m, M (Sum.inl (i, a)) c * gradF c) =
            α * tangentProjVec (x i) (effField g k h x i) a := by
        intro a
        rw [Fintype.sum_sum_type, Fintype.sum_prod_type]
        simp only [M, llgClrSysM, gradF, llgClrGradF, Matrix.of_apply, zero_mul,
          Finset.sum_const_zero, add_zero, Sum.elim_inl]
        rw [Finset.sum_eq_single i]
        · simp only [if_true, Matrix.sub_apply, Matrix.one_apply, Matrix.vecMulVec, Matrix.of_apply,
            tangentProjVec, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, dotProduct]
          rw [Fin.sum_univ_three, Fin.sum_univ_three]
          fin_cases a <;> simp <;> ring
        · intro j _ hji; exact Finset.sum_eq_zero fun b _ => by simp [Ne.symm hji]
        · intro hi; exact absurd (Finset.mem_univ i) hi
      simp_rw [hrow]
      unfold gradF llgClrGradF vecNormSq tangentProjVec
      simp only [Sum.elim_inl, dotProduct, Fin.sum_univ_three, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination
        α * (x i 0 * effField g k h x i 0 + x i 1 * effField g k h x i 1 +
          x i 2 * effField g k h x i 2) ^ 2 * (-hm)
    · refine Finset.sum_congr rfl fun e _ => ?_
      rw [Fintype.sum_sum_type]
      simp only [M, llgClrSysM, gradF, llgClrGradF, Matrix.of_apply, zero_mul,
        Finset.sum_const_zero, zero_add, Sum.elim_inr]
      rw [Finset.sum_eq_single e]
      · simp; ring
      · intro e' _ hne; simp [Ne.symm hne]
      · intro he; exact absurd (Finset.mem_univ e) he
  rw [h_inl, h_inr]

/-- **Node 2 (`maxwell_bath_lift_rooted_spine_coherence_ascent`, `.rooted`, `spine_law_strict`):**
Instantiates the Bath-Augmented GENERIC Lift (Node 1) directly onto Foundation's spine free capitals
(`s2NetworkFreeCap` rooted in `SpineSU2.su2Energy`, `networkFreeCap` rooted in `Spine.energy`,
and `JointCoherenceAscent.freeCapital` / `DrivenCoherenceAscent.circle`), with every top-level
conjunct strictly anchored to approved `spineLawObjects`:
1. Explicit `(bathL (llgClrSysL γ x), bathM T (llgClrSysM P α η x k) (-gradF))` realization of
   Living LLG + `vecProfileClr` (`L̂ᵀ = -L̂`, `M̂ᵀ = M̂ ⪰ 0`, `M̂ ∇E = 0`, `L̂ ∇S = 0`, and exact
   projected GENERIC velocity `(llgRHS, vecProfileClr, +rate)`), paired directly with the First Law
   (`d(-s2NetworkFreeCap + u_B)/dt = 0`) and Second Law / Free-Capital Ascent
   (`d(s2NetworkFreeCap)/dt = T · d(u_B / T)/dt = rate ≥ 0`) for `P = r0Profile ∨ P = gwwProfile`.
2. Exact equatorial `S¹ ⊂ S²` identification between `s2NetworkFreeCap` (`SpineSU2.su2Energy`) and
   `networkFreeCap` (`Spine.energy`) for **every** `CLRProfile P` and nonnegative `k`.
3. Exact driven external-work compensated ascent directly on `JointCoherenceAscent.freeCapital`
   (matching `DrivenCoherenceAscent.capital g DrivenCoherenceAscent.circle`). -/
theorem maxwell_bath_lift_rooted_spine_coherence_ascent :
    (∀ (P : CLRProfile), (P = r0Profile ∨ P = gwwProfile) →
      ∀ {n m : ℕ} (g : BondGraph n m) (r T α : ℝ) (h : Fin n → Fin 3 → ℝ)
        (γ : Fin n → ℝ) (η : Fin m → ℝ)
        (x : ℝ → Fin n → Fin 3 → ℝ) (hx : ∀ s i, vecNormSq (x s i) = 1)
        (k : ℝ → Fin m → ℝ) (uB : ℝ → ℝ) (t : ℝ),
        0 < r → 0 < T → 0 ≤ α → (∀ e, 0 ≤ η e) → (∀ e, 0 < k t e) →
        (∀ i, HasDerivAt (fun s => x s i)
          (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i)) t) →
        (∀ e, HasDerivAt (fun s => k s e)
          (vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t) →
        let L := llgClrSysL (m := m) γ (x t)
        let M := llgClrSysM P α η (x t) (k t)
        let gradF := llgClrGradF P g r h (x t) (k t)
        let rate :=
          α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) +
          ∑ e : Fin m, η e * P.R (k t e) *
            (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope P r (k t e)) ^ 2
        HasDerivAt uB rate t →
        (bathL L)ᵀ = -bathL L ∧
        (bathM T M (-gradF))ᵀ = bathM T M (-gradF) ∧
        (∀ v, 0 ≤ dotProduct v (bathM T M (-gradF) *ᵥ v)) ∧
        bathM T M (-gradF) *ᵥ bathGradE (-gradF) = 0 ∧
        bathL L *ᵥ bathGradS 0 T = 0 ∧
        bathL L *ᵥ bathGradE (-gradF) + bathM T M (-gradF) *ᵥ bathGradS 0 T =
          Sum.elim
            (Sum.elim
              (fun p => llgRHS (γ p.1) α (x t p.1) (effField g (k t) h (x t) p.1) p.2)
              (fun e => vecProfileClr P (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)))
            (fun _ => rate) ∧
        HasDerivAt (fun s => -s2NetworkFreeCap P g r h (x s) (hx s) (k s) + uB s) 0 t ∧
        HasDerivAt (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (k s)) rate t ∧
        HasDerivAt (fun s => uB s / T) (T⁻¹ * rate) t ∧
        0 ≤ deriv (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (k s)) t) ∧
    (∀ (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
      (φ : Fin n → ℝ) (k : Fin m → ℝ), (∀ e, 0 ≤ k e) →
      ∀ (hx : ∀ i, vecNormSq (eqSpin (φ i)) = 1),
      s2NetworkFreeCap P g r (fun _ => 0) (fun i => eqSpin (φ i)) hx k =
        networkFreeCap P g r φ k) ∧
    (∀ {n m : ℕ} (g : BondGraph n m) (η r : ℝ) (x y : ℝ → Fin n → ℝ) (k : ℝ → Fin m → ℝ)
      (J : ℝ → ℝ) (A B : ℝ → Fin n → ℝ) (l u : ℝ),
      (∀ s ∈ Set.Icc l u, DrivenCoherenceAscent.AtTime g DrivenCoherenceAscent.circle η r x y k s (A s) (B s)) →
      (∀ s ∈ Set.Icc l u, HasDerivAt J (DrivenCoherenceAscent.work g (x s) (y s) (k s) (A s) (B s)) s) →
      0 < r → 0 ≤ η →
      (∀ s, DrivenCoherenceAscent.capital g DrivenCoherenceAscent.circle r (x s) (y s) (k s) =
        JointCoherenceAscent.freeCapital g r (x s - y s) (k s)) ∧
      MonotoneOn (fun s => JointCoherenceAscent.freeCapital g r (x s - y s) (k s) - J s)
        (Set.Icc l u)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro P hP n m g r T α h γ η x hx k uB t hr hT hα hη hk dx dk L M gradF rate duB
    have hM := llgClrSysM_symm_psd P hα hη (hx t) hk
    have hgen := bath_generic_lift_degeneracy_and_energy_entropy_balance.1
      T L M (-gradF) 0 hT (llgClrSysL_skew γ (x t)) hM.1 hM.2
    have hL0 : bathL L *ᵥ bathGradS 0 T = 0 := hgen.2.2.2.2.1.mpr (Matrix.mulVec_zero L)
    have hvel := llgClr_generic_velocity P g r T α h γ η (x t) (k t) hr hT (hx t) hk
    have hllg := gyrotropic_living_llg_free_capital_ascent_and_zero_precession_cost.1
      P hP g r α h γ η x hx k (fun _ => k t) t hr hα hη hk (fun _ => rfl) dx dk
      (fun e => hasDerivAt_const t (k t e))
    have hdF : HasDerivAt (fun s => s2NetworkFreeCap P g r h (x s) (hx s) (k s)) rate t := hllg.2.2.1
    have hE : HasDerivAt (fun s => -s2NetworkFreeCap P g r h (x s) (hx s) (k s) + uB s) 0 t := by
      have := hdF.neg.add duB
      refine this.congr_deriv ?_; ring
    have hS : HasDerivAt (fun s => uB s / T) (T⁻¹ * rate) t := by
      have := duB.div_const T
      refine this.congr_deriv ?_; field_simp [hT.ne']
    exact ⟨hgen.1, hgen.2.1, hgen.2.2.1, hgen.2.2.2.1, hL0, hvel, hE, hdF, hS, hllg.2.2.2.1⟩
  · intro P n m g r φ k hk hx
    rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_all P g r (fun _ => 0) (fun i => eqSpin (φ i)) hx k hk]
    unfold sdNetworkFreeCap networkFreeCap
    rw [SpineCoherenceAscent.energy_unit_eq_bondEnergy]
    unfold JointCoherenceAscent.energy bondDiff
    simp only [zero_dotProduct, Finset.sum_const_zero, add_zero, neg_neg]
    congr 1
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Real.coe_toNNReal (k e) (hk e)]
    congr 1
    unfold eqSpin dotProduct
    rw [Fin.sum_univ_three, Real.cos_sub]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
    ring
  · intro n m g η r x y k J A B l u ht hj hr hη
    have hcap : ∀ s, DrivenCoherenceAscent.capital g DrivenCoherenceAscent.circle r (x s) (y s) (k s) =
        JointCoherenceAscent.freeCapital g r (x s - y s) (k s) :=
      fun s => DrivenCoherenceAscent.circle_capital g r (x s) (y s) (k s)
    refine ⟨hcap, ?_⟩
    have hmono := DrivenCoherenceAscent.compensated g J A B ht hj hr hη
    have hfn : (fun s => JointCoherenceAscent.freeCapital g r (x s - y s) (k s) - J s) =
        (fun s => DrivenCoherenceAscent.capital g DrivenCoherenceAscent.circle r (x s) (y s) (k s) - J s) := by
      funext s; rw [hcap s]
    rwa [hfn]

end BathGenericLift

/-! ## Section 2 — Episode-Plane Lie–Poisson Realization & Higher-D Obstructions -/

section EpisodePlaneLiePoisson

/-- Rank-2 oriented plane matrix `Ω(a, b) = b aᵀ - a bᵀ` on `ℝ^D`. -/
def planeMat {D : ℕ} (a b : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  Matrix.vecMulVec b a - Matrix.vecMulVec a b

/-- Squared area `‖a‖² ‖b‖² - (a · b)²` of the oriented plane spanned by `(a, b)`. -/
def planeAreaSq {D : ℕ} (a b : Fin D → ℝ) : ℝ :=
  dotProduct a a * dotProduct b b - dotProduct a b ^ 2

/-- Matrix-free closed-form plane Cayley turn matching `U10Gyro.turn`. -/
def planeTurn {D : ℕ} (a b : Fin D → ℝ) (t : ℝ) (x : Fin D → ℝ) : Fin D → ℝ :=
  let Ω := planeMat a b
  x + (2 * t / (1 + t ^ 2 * planeAreaSq a b)) • (Ω *ᵥ x + t • (Ω *ᵥ (Ω *ᵥ x)))

/-- Exact continuous-time plane rotation flow `x(τ)` solving `ẋ = ω Ω x` with `ω = 2 arctan(t λ)/λ`
and `x(1) = cayleyStep (planeMat a b) (2 * t) x` for any non-degenerate plane (`0 < lam`,
`lam^2 = planeAreaSq a b`). -/
def planeFlow {D : ℕ} (a b : Fin D → ℝ) (lam t τ : ℝ) (x : Fin D → ℝ) : Fin D → ℝ :=
  let Ω := planeMat a b
  let θ := 2 * Real.arctan (t * lam) * τ
  x + (Real.sin θ / lam) • (Ω *ᵥ x) + ((1 - Real.cos θ) / lam ^ 2) • (Ω *ᵥ (Ω *ᵥ x))

/-- Arbitrary-dimensional episode-plane Lie–Poisson tensor:
`Π_{n, Ω}(x) = (n · x) Ω + n (Ω x)ᵀ - (Ω x) nᵀ`. -/
def episodeBracket {D : ℕ} (n : Fin D → ℝ) (Ω : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  dotProduct n x • Ω + Matrix.vecMulVec n (Ω *ᵥ x) - Matrix.vecMulVec (Ω *ᵥ x) n

/-- Coordinate partial derivative `∂_{x_l} (episodeBracket n Ω x)_{j, k}`. -/
def episodeBracketDeriv {D : ℕ} (n : Fin D → ℝ) (Ω : Matrix (Fin D) (Fin D) ℝ)
    (l j k : Fin D) : ℝ :=
  n l * Ω j k + n j * Ω k l - Ω j l * n k

/-- Coordinate Jacobiator `∑_l (Π_{i l} ∂_l Π_{j k} + cyc.)` of `episodeBracket n Ω`. -/
def episodeBracketJac {D : ℕ} (n : Fin D → ℝ) (Ω : Matrix (Fin D) (Fin D) ℝ)
    (x : Fin D → ℝ) (i j k : Fin D) : ℝ :=
  ∑ l : Fin D,
    (episodeBracket n Ω x i l * episodeBracketDeriv n Ω l j k +
     episodeBracket n Ω x j l * episodeBracketDeriv n Ω l k i +
     episodeBracket n Ω x k l * episodeBracketDeriv n Ω l i j)

/-- Sphere-projected bivector `P_x B P_x` on `ℝ^D`. -/
def projSkew {D : ℕ} (B : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  (1 - Matrix.vecMulVec x x) * B * (1 - Matrix.vecMulVec x x)

/-- Coordinate partial derivative `∂_{x_l} (B + x (Bx)ᵀ - (Bx) xᵀ)_{j, k}` of `projSkew B`. -/
def projSkewDeriv {D : ℕ} (B : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ)
    (l j k : Fin D) : ℝ :=
  (if j = l then (B *ᵥ x) k else 0) + x j * B k l - B j l * x k -
    (if k = l then (B *ᵥ x) j else 0)

/-- Full coordinate Jacobiator `∑_l (Π_{i l} ∂_l Π_{j k} + cyc.)` of `projSkew B`. -/
def projSkewCoordJac {D : ℕ} (B : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ)
    (i j k : Fin D) : ℝ :=
  ∑ l : Fin D,
    (projSkew B x i l * projSkewDeriv B x l j k +
     projSkew B x j l * projSkewDeriv B x l k i +
     projSkew B x k l * projSkewDeriv B x l i j)

/-- Closed-form coordinate Jacobiator `2 (B_{ij} (Bx)_k + B_{jk} (Bx)_i + B_{ki} (Bx)_j)`. -/
def projSkewJac {D : ℕ} (B : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ) (i j k : Fin D) : ℝ :=
  2 * (B i j * (B *ᵥ x) k + B j k * (B *ᵥ x) i + B k i * (B *ᵥ x) j)

/-- Rank-4 skew-symmetric counterexample matrix `E₀₁ + E₂₃` in `so(4)`. -/
def rank4Skew4 : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, 1, 0, 0; -1, 0, 0, 0; 0, 0, 0, 1; 0, 0, -1, 0]

/-- Standard basis vector `e_i` in `Fin D → ℝ`. -/
def stdVec {D : ℕ} (i : Fin D) : Fin D → ℝ := Pi.single i (1 : ℝ)

/-- Householder reflection `I - 2 u uᵀ` across `u^⊥` for unit `u`. -/
def householder {D : ℕ} (u : Fin D → ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  1 - (2 : ℝ) • Matrix.vecMulVec u u

/-- Canonical 5D unit basis vector `axis5 i` matching `U10Gyro.axis`. -/
def axis5 (i : Fin 5) : Fin 5 → ℝ := stdVec i

/-- Orthogonal projection of `x` onto `H^⊥` (`asideVec H x`). -/
def asideVec {D : ℕ} (H x : Fin D → ℝ) : Fin D → ℝ :=
  x - (dotProduct x H / dotProduct H H) • H

/-- Transported plane direction in `H^⊥` matching `U10Gyro.carryPlane`. -/
def carryPlaneVec {D : ℕ} (H key val : Fin D → ℝ) (u : ℝ) (x : Fin D → ℝ) : Fin D → ℝ :=
  cayleyStep (planeMat (asideVec H key) (asideVec H val)) (2 * u) (asideVec H x)

/-- Transported episode-plane Cayley step matching `U10Gyro.drivenTurn`. -/
def drivenCayleyVec {D : ℕ} (H start key val : Fin D → ℝ) (u t : ℝ) (m : Fin D → ℝ) : Fin D → ℝ :=
  cayleyStep (planeMat (carryPlaneVec H key val u start) (carryPlaneVec H key val u key)) (2 * t) m

/-- Two-event 5D sequence witness matching `U10Gyro.orderedSpin` (`4/5` vs `12/25`). -/
def orderedSpin5 (u t : ℝ) (a b : Fin 5) : Fin 5 → ℝ :=
  let step := fun v => drivenCayleyVec (axis5 0) (axis5 1) (axis5 2) (axis5 v) u t
  step b (step a (axis5 1))

/-- Canonical `z`-axis unit vector `(0, 0, 1)` in `ℝ³`. -/
def eZ3 : Fin 3 → ℝ := ![0, 0, 1]

private lemma planeMat_skew {D : ℕ} (a b : Fin D → ℝ) : (planeMat a b)ᵀ = -planeMat a b := by
  ext i j
  simp [planeMat, Matrix.vecMulVec, mul_comm]

private lemma planeMat_mulVec {D : ℕ} (a b x : Fin D → ℝ) :
    planeMat a b *ᵥ x = dotProduct a x • b - dotProduct b x • a := by
  rw [planeMat, Matrix.sub_mulVec]
  funext i
  simp only [Matrix.mulVec, Matrix.vecMulVec, Matrix.of_apply, dotProduct, Pi.sub_apply,
    Pi.smul_apply, smul_eq_mul, Finset.sum_mul]
  congr 1 <;> refine Finset.sum_congr rfl fun j _ => by ring

private lemma planeMat_cubic {D : ℕ} (a b x : Fin D → ℝ) :
    planeMat a b *ᵥ (planeMat a b *ᵥ (planeMat a b *ᵥ x)) =
      -(planeAreaSq a b) • (planeMat a b *ᵥ x) := by
  funext i
  simp only [planeMat_mulVec, planeAreaSq, dotProduct_sub, dotProduct_smul, Pi.sub_apply,
    Pi.smul_apply, smul_eq_mul, dotProduct_comm b a]
  ring

private lemma planeAreaSq_nonneg {D : ℕ} (a b : Fin D → ℝ) : 0 ≤ planeAreaSq a b := by
  unfold planeAreaSq dotProduct
  apply sub_nonneg.mpr
  simpa only [sq] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ a b

private lemma skew_one_sub_det_isUnit {D : ℕ} {Ω : Matrix (Fin D) (Fin D) ℝ} (hΩ : Ωᵀ = -Ω)
    (c : ℝ) : IsUnit (1 - c • Ω).det := by
  apply isUnit_iff_ne_zero.mpr
  intro hdet
  obtain ⟨v, hv_ne, hv0⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr hdet
  have hq : dotProduct v ((1 - c • Ω) *ᵥ v) = 0 := by rw [hv0, dotProduct_zero]
  rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec, dotProduct_sub, dotProduct_smul,
    smul_eq_mul, skew_quad_zero hΩ v, mul_zero, sub_zero] at hq
  exact hv_ne (dotProduct_self_eq_zero.mp hq)

private lemma cayleyStep_eq_of_midpoint {D : ℕ} {Ω : Matrix (Fin D) (Fin D) ℝ} (hΩ : Ωᵀ = -Ω)
    (t : ℝ) {x y : Fin D → ℝ} (hmid : (1 - t • Ω) *ᵥ y = (1 + t • Ω) *ᵥ x) :
    cayleyStep Ω (2 * t) x = y := by
  unfold cayleyStep
  rw [show 2 * t / 2 = t by ring, ← hmid, Matrix.mulVec_mulVec,
    Matrix.nonsing_inv_mul _ (skew_one_sub_det_isUnit hΩ t), Matrix.one_mulVec]

private lemma cayleyStep_midpoint {D : ℕ} {Ω : Matrix (Fin D) (Fin D) ℝ} (hΩ : Ωᵀ = -Ω)
    (t : ℝ) (x : Fin D → ℝ) :
    (1 - t • Ω) *ᵥ cayleyStep Ω (2 * t) x = (1 + t • Ω) *ᵥ x := by
  unfold cayleyStep
  rw [show 2 * t / 2 = t by ring, Matrix.mulVec_mulVec,
    Matrix.mul_nonsing_inv _ (skew_one_sub_det_isUnit hΩ t), Matrix.one_mulVec]

private lemma planeTurn_eq_cayleyStep {D : ℕ} (a b : Fin D → ℝ) (t : ℝ) (x : Fin D → ℝ) :
    planeTurn a b t x = cayleyStep (planeMat a b) (2 * t) x := by
  symm
  refine cayleyStep_eq_of_midpoint (planeMat_skew a b) t ?_
  have hden : 0 < 1 + t ^ 2 * planeAreaSq a b := by
    have := planeAreaSq_nonneg a b; positivity
  rw [Matrix.sub_mulVec, Matrix.add_mulVec, Matrix.one_mulVec, Matrix.one_mulVec,
    Matrix.smul_mulVec, Matrix.smul_mulVec]
  unfold planeTurn
  rw [Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_add, Matrix.mulVec_smul,
    planeMat_cubic]
  funext i
  simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  field_simp [hden.ne']
  ring

private lemma planeFlow_zero {D : ℕ} (a b : Fin D → ℝ) (lam t : ℝ) (x : Fin D → ℝ) :
    planeFlow a b lam t 0 x = x := by
  unfold planeFlow
  simp

private lemma planeFlow_hasDerivAt {D : ℕ} (a b : Fin D → ℝ) {lam : ℝ} (hlam : 0 < lam)
    (harea : planeAreaSq a b = lam ^ 2) (t τ : ℝ) (x : Fin D → ℝ) (i : Fin D) :
    let ω := 2 * Real.arctan (t * lam) / lam
    HasDerivAt (fun s => planeFlow a b lam t s x i)
      ((ω • (planeMat a b *ᵥ planeFlow a b lam t τ x)) i) τ := by
  intro ω
  set Ω := planeMat a b
  set α := 2 * Real.arctan (t * lam)
  have hθ : HasDerivAt (fun s => α * s) α τ := by
    simpa using (hasDerivAt_id τ).const_mul α
  have hsin : HasDerivAt (fun s => Real.sin (α * s) / lam) (Real.cos (α * τ) * α / lam) τ :=
    (hθ.sin).div_const lam
  have hcos : HasDerivAt (fun s => (1 - Real.cos (α * s)) / lam ^ 2)
      ((Real.sin (α * τ) * α) / lam ^ 2) τ := by
    have h1 := ((hasDerivAt_const τ (1 : ℝ)).sub hθ.cos).div_const (lam ^ 2)
    refine h1.congr_deriv ?_; ring
  have hd : HasDerivAt (fun s => x i + (Real.sin (α * s) / lam) * (Ω *ᵥ x) i +
        ((1 - Real.cos (α * s)) / lam ^ 2) * (Ω *ᵥ (Ω *ᵥ x)) i)
      ((Real.cos (α * τ) * α / lam) * (Ω *ᵥ x) i +
        (Real.sin (α * τ) * α / lam ^ 2) * (Ω *ᵥ (Ω *ᵥ x)) i) τ := by
    have hA := (hasDerivAt_const τ (x i)).add (hsin.mul_const ((Ω *ᵥ x) i))
    have hB := hA.add (hcos.mul_const ((Ω *ᵥ (Ω *ᵥ x)) i))
    refine hB.congr_deriv ?_; ring
  have hfun : (fun s => planeFlow a b lam t s x i) =
      fun s => x i + (Real.sin (α * s) / lam) * (Ω *ᵥ x) i +
        ((1 - Real.cos (α * s)) / lam ^ 2) * (Ω *ᵥ (Ω *ᵥ x)) i := by
    funext s; rfl
  rw [hfun]
  refine hd.congr_deriv ?_
  have hcub : (Ω *ᵥ (Ω *ᵥ (Ω *ᵥ x))) i = -(lam ^ 2) * (Ω *ᵥ x) i := by
    have hc := congrFun (planeMat_cubic a b x) i
    rw [harea] at hc
    simpa [Ω, Pi.smul_apply, smul_eq_mul] using hc
  unfold planeFlow
  simp only [Matrix.mulVec_add, Matrix.mulVec_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
    hcub, ω, α, Ω]
  field_simp [hlam.ne']
  ring

private lemma planeFlow_one_eq_cayleyStep {D : ℕ} (a b : Fin D → ℝ) {lam : ℝ} (hlam : 0 < lam)
    (harea : planeAreaSq a b = lam ^ 2) (t : ℝ) (x : Fin D → ℝ) :
    planeFlow a b lam t 1 x = cayleyStep (planeMat a b) (2 * t) x := by
  rw [← planeTurn_eq_cayleyStep]
  unfold planeFlow planeTurn
  set u := t * lam
  have hden : 0 < 1 + u ^ 2 := by positivity
  have hsq : Real.sqrt (1 + u ^ 2) ≠ 0 := (Real.sqrt_pos.mpr hden).ne'
  have hsin2 : Real.sin (2 * Real.arctan u * 1) = 2 * u / (1 + u ^ 2) := by
    rw [mul_one, Real.sin_two_mul, Real.sin_arctan, Real.cos_arctan]
    have h1 : (Real.sqrt (1 + u ^ 2)) ^ 2 = 1 + u ^ 2 := Real.sq_sqrt hden.le
    field_simp [hsq]
    rw [h1]
  have hcos2 : 1 - Real.cos (2 * Real.arctan u * 1) = 2 * u ^ 2 / (1 + u ^ 2) := by
    rw [mul_one, Real.cos_two_mul, Real.cos_arctan]
    have h1 : (Real.sqrt (1 + u ^ 2)) ^ 2 = 1 + u ^ 2 := Real.sq_sqrt hden.le
    rw [div_pow, one_pow, h1]
    field_simp [hden.ne']
    ring
  dsimp only
  rw [hsin2, hcos2, harea]
  funext i
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, u]
  have hden' : 1 + t ^ 2 * lam ^ 2 ≠ 0 := by positivity
  have hden'' : 1 + (t * lam) ^ 2 ≠ 0 := by positivity
  field_simp [hlam.ne', hden', hden'']
  ring

private lemma episodeBracket_skew {D : ℕ} (n : Fin D → ℝ) {Ω : Matrix (Fin D) (Fin D) ℝ}
    (hΩ : Ωᵀ = -Ω) (x : Fin D → ℝ) :
    (episodeBracket n Ω x)ᵀ = -episodeBracket n Ω x := by
  ext i j
  have hΩij : Ω j i = -Ω i j := by
    have := congr_fun (congr_fun hΩ i) j
    simpa [Matrix.transpose_apply] using this
  simp only [episodeBracket, Matrix.transpose_apply, Matrix.sub_apply, Matrix.add_apply,
    Matrix.smul_apply, Matrix.vecMulVec, Matrix.of_apply, Matrix.neg_apply, smul_eq_mul, hΩij]
  ring

private lemma episodeBracket_casimir {D : ℕ} (n : Fin D → ℝ) {Ω : Matrix (Fin D) (Fin D) ℝ}
    (hΩ : Ωᵀ = -Ω) (x : Fin D → ℝ) :
    episodeBracket n Ω x *ᵥ x = 0 := by
  have hxΩx : dotProduct (Ω *ᵥ x) x = 0 := by
    rw [dotProduct_comm]; exact skew_quad_zero hΩ x
  have hvv : ∀ u v : Fin D → ℝ, (Matrix.vecMulVec u v *ᵥ x) = dotProduct v x • u := by
    intro u v; funext i
    simp only [Matrix.mulVec, dotProduct, Matrix.vecMulVec, Matrix.of_apply, Pi.smul_apply,
      smul_eq_mul, Finset.sum_mul]
    refine Finset.sum_congr rfl fun j _ => by ring
  unfold episodeBracket
  rw [Matrix.sub_mulVec, Matrix.add_mulVec, Matrix.smul_mulVec, hvv n (Ω *ᵥ x), hvv (Ω *ᵥ x) n,
    hxΩx, zero_smul, add_zero, sub_self]

private lemma episodeBracket_velocity {D : ℕ} {n : Fin D → ℝ} (hn : vecNormSq n = 1)
    {Ω : Matrix (Fin D) (Fin D) ℝ} (hΩ : Ωᵀ = -Ω) (hΩn : Ω *ᵥ n = 0) (s : ℝ) (x : Fin D → ℝ) :
    episodeBracket n Ω x *ᵥ (-(s • n)) = s • (Ω *ᵥ x) := by
  have hnΩx : dotProduct (Ω *ᵥ x) n = 0 := by
    rw [dotProduct_comm, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, hΩ,
      Matrix.neg_mulVec, hΩn, neg_zero, zero_dotProduct]
  have h1 : ∀ u v : Fin D → ℝ, (Matrix.vecMulVec u v *ᵥ n) = dotProduct v n • u := by
    intro u v; funext i
    simp only [Matrix.mulVec, dotProduct, Matrix.vecMulVec, Matrix.of_apply, Pi.smul_apply,
      smul_eq_mul, Finset.sum_mul]
    refine Finset.sum_congr rfl fun j _ => by ring
  rw [Matrix.mulVec_neg, Matrix.mulVec_smul]
  unfold episodeBracket
  rw [Matrix.sub_mulVec, Matrix.add_mulVec, Matrix.smul_mulVec, hΩn, smul_zero, zero_add,
    h1 n (Ω *ᵥ x), h1 (Ω *ᵥ x) n, hnΩx, zero_smul, zero_sub]
  have hnn : dotProduct n n = 1 := hn
  rw [hnn, one_smul, smul_neg, neg_neg]

private lemma episodeBracket_adapted_3d (lam : ℝ) (x : Fin 3 → ℝ) :
    episodeBracket eZ3 (lam • crossMat3 eZ3) x = lam • crossMat3 x := by
  ext i j
  simp only [episodeBracket, eZ3, crossMat3, Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply,
    Matrix.vecMulVec, Matrix.of_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_three, smul_eq_mul]
  fin_cases i <;> fin_cases j <;>
    (simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]; ring)

private lemma episodeBracket_cov {D : ℕ} {Q : Matrix (Fin D) (Fin D) ℝ} (hQ : Qᵀ * Q = 1)
    (n : Fin D → ℝ) (Ω : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ) :
    episodeBracket (Q *ᵥ n) (Q * Ω * Qᵀ) (Q *ᵥ x) = Q * episodeBracket n Ω x * Qᵀ := by
  have hdot : dotProduct (Q *ᵥ n) (Q *ᵥ x) = dotProduct n x := by
    rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hQ,
      Matrix.one_mulVec]
  have hΩx : (Q * Ω * Qᵀ) *ᵥ (Q *ᵥ x) = Q *ᵥ (Ω *ᵥ x) := by
    rw [Matrix.mulVec_mulVec, Matrix.mul_assoc (Q * Ω) Qᵀ Q, hQ, Matrix.mul_one, ← Matrix.mulVec_mulVec]
  have hvv : ∀ u v : Fin D → ℝ,
      Matrix.vecMulVec (Q *ᵥ u) (Q *ᵥ v) = Q * Matrix.vecMulVec u v * Qᵀ := fun u v => by
    rw [Matrix.mul_vecMulVec, Matrix.vecMulVec_mul, ← Matrix.mulVec_transpose,
      Matrix.transpose_transpose]
  unfold episodeBracket
  rw [hdot, hΩx, hvv n (Ω *ᵥ x), hvv (Ω *ᵥ x) n]
  simp only [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_add, Matrix.add_mul,
    Matrix.mul_smul, Matrix.smul_mul]

/-- Exact coordinate Jacobi identity for `episodeBracket n (planeMat a b)` whenever `a, b ⊥ n` and
`‖n‖² = 1`, holding identically in EVERY dimension `D : ℕ`. -/
private lemma episodeBracket_plane_jacobi {D : ℕ} {n a b : Fin D → ℝ}
    (hn : vecNormSq n = 1) (ha : dotProduct a n = 0) (hb : dotProduct b n = 0)
    (x : Fin D → ℝ) (i j k : Fin D) :
    episodeBracketJac n (planeMat a b) x i j k = 0 := by
  set Ω := planeMat a b with hΩdef
  set v := Ω *ᵥ x
  have hΩ_skew : Ωᵀ = -Ω := planeMat_skew a b
  have hΩn : Ω *ᵥ n = 0 := by rw [hΩdef, planeMat_mulVec, ha, hb, zero_smul, zero_smul, sub_self]
  have hvn : dotProduct v n = 0 := by
    rw [dotProduct_comm, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, hΩ_skew,
      Matrix.neg_mulVec, hΩn, neg_zero, zero_dotProduct]
  have hnn : dotProduct n n = 1 := hn
  -- Define symmetric S p q = ∑ l, Ω p l * Ω q l
  let S : Fin D → Fin D → ℝ := fun p q => ∑ l : Fin D, Ω p l * Ω q l
  have hS_sym : ∀ p q, S p q = S q p := fun p q =>
    Finset.sum_congr rfl fun l _ => mul_comm _ _
  have hsum_Ωn : ∀ p : Fin D, ∑ l : Fin D, Ω p l * n l = 0 := fun p => congrFun hΩn p
  have hsum_nΩ : ∀ p : Fin D, ∑ l : Fin D, n l * Ω p l = 0 := fun p => by
    have := hsum_Ωn p
    simpa only [mul_comm] using this
  have hsum_vΩ : ∀ p : Fin D, ∑ l : Fin D, v l * Ω p l = (Ω *ᵥ v) p := fun p => by
    simp only [Matrix.mulVec, dotProduct]
    exact Finset.sum_congr rfl fun l _ => mul_comm _ _
  -- Compute a single cyclic summand `∑ l, Π_{p l} ∂_l Π_{q r}` cleanly.
  have hcyc : ∀ p q r : Fin D,
      ∑ l : Fin D, episodeBracket n Ω x p l * episodeBracketDeriv n Ω l q r =
        dotProduct n x * (n q * S p r - n r * S p q) +
        (n p * n q * (Ω *ᵥ v) r - n p * n r * (Ω *ᵥ v) q) -
        v p * Ω q r := by
    intro p q r
    have hpt : ∀ l : Fin D,
        episodeBracket n Ω x p l * episodeBracketDeriv n Ω l q r =
          (dotProduct n x * Ω q r) * (Ω p l * n l) +
          (dotProduct n x * n q) * (Ω p l * Ω r l) -
          (dotProduct n x * n r) * (Ω p l * Ω q l) +
          (n p * Ω q r) * (v l * n l) +
          (n p * n q) * (v l * Ω r l) -
          (n p * n r) * (v l * Ω q l) -
          (v p * Ω q r) * (n l * n l) -
          (v p * n q) * (n l * Ω r l) +
          (v p * n r) * (n l * Ω q l) := by
      intro l
      simp only [episodeBracket, episodeBracketDeriv, Matrix.sub_apply, Matrix.add_apply,
        Matrix.smul_apply, Matrix.vecMulVec, Matrix.of_apply, smul_eq_mul, v]
      ring
    simp_rw [hpt]
    simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
    have hS_pr : ∑ l : Fin D, Ω p l * Ω r l = S p r := rfl
    have hS_pq : ∑ l : Fin D, Ω p l * Ω q l = S p q := rfl
    have hvn' : ∑ l : Fin D, v l * n l = 0 := hvn
    have hnn' : ∑ l : Fin D, n l * n l = 1 := hnn
    rw [hsum_Ωn p, hS_pr, hS_pq, hvn', hsum_vΩ r, hsum_vΩ q, hnn', hsum_nΩ r, hsum_nΩ q]
    ring
  unfold episodeBracketJac
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, hcyc i j k, hcyc j k i, hcyc k i j]
  have hv_exp : ∀ p : Fin D, v p = dotProduct a x * b p - dotProduct b x * a p := fun p => by
    have := congrFun (planeMat_mulVec a b x) p
    simpa [v, hΩdef, Pi.sub_apply, Pi.smul_apply, smul_eq_mul] using this
  have hΩ_exp : ∀ p q : Fin D, Ω p q = b p * a q - a p * b q := fun p q => by
    simp [hΩdef, planeMat, Matrix.vecMulVec]
  rw [hS_sym j i, hS_sym k i, hS_sym k j, hv_exp i, hv_exp j, hv_exp k,
    hΩ_exp j k, hΩ_exp k i, hΩ_exp i j]
  ring

private lemma projSkew_eq_expand {D : ℕ} {B : Matrix (Fin D) (Fin D) ℝ} (hB : Bᵀ = -B)
    (x : Fin D → ℝ) :
    projSkew B x = B + Matrix.vecMulVec x (B *ᵥ x) - Matrix.vecMulVec (B *ᵥ x) x := by
  have hxBx : dotProduct x (B *ᵥ x) = 0 := skew_quad_zero hB x
  have hBtx : Bᵀ *ᵥ x = -(B *ᵥ x) := by rw [hB, Matrix.neg_mulVec]
  ext i j
  have h1 : (Matrix.vecMulVec x x * B) i j = -(x i * (B *ᵥ x) j) := by
    simp only [Matrix.mul_apply, Matrix.vecMulVec, Matrix.of_apply]
    have hrow : ∑ k : Fin D, x i * x k * B k j = x i * (Bᵀ *ᵥ x) j := by
      simp only [Matrix.mulVec, dotProduct, Matrix.transpose_apply, Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => by ring
    rw [hrow, hBtx, Pi.neg_apply]; ring
  have h2 : (B * Matrix.vecMulVec x x) i j = (B *ᵥ x) i * x j := by
    simp only [Matrix.mul_apply, Matrix.vecMulVec, Matrix.of_apply, Matrix.mulVec, dotProduct,
      Finset.sum_mul]
    refine Finset.sum_congr rfl fun k _ => by ring
  have h3 : (Matrix.vecMulVec x x * B * Matrix.vecMulVec x x) i j = 0 := by
    simp only [Matrix.mul_apply, Matrix.vecMulVec, Matrix.of_apply]
    have hmid : ∀ k : Fin D, (∑ l : Fin D, x i * x l * B l k) * (x k * x j) =
        x i * x j * ((B *ᵥ x) k * (-x k)) := by
      intro k
      have hinner : ∑ l : Fin D, x i * x l * B l k = x i * (Bᵀ *ᵥ x) k := by
        simp only [Matrix.mulVec, dotProduct, Matrix.transpose_apply, Finset.mul_sum]
        refine Finset.sum_congr rfl fun l _ => by ring
      rw [hinner, hBtx, Pi.neg_apply]; ring
    simp_rw [hmid, ← Finset.mul_sum]
    have hz : ∑ k : Fin D, (B *ᵥ x) k * -x k = 0 := by
      have : ∑ k : Fin D, (B *ᵥ x) k * -x k = -dotProduct x (B *ᵥ x) := by
        unfold dotProduct; rw [← Finset.sum_neg_distrib]
        refine Finset.sum_congr rfl fun k _ => by ring
      rw [this, hxBx, neg_zero]
    rw [hz, mul_zero]
  unfold projSkew
  rw [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_sub, Matrix.mul_one, Matrix.sub_mul]
  simp only [Matrix.sub_apply, Matrix.add_apply]
  rw [h1, h2, h3]
  simp only [Matrix.vecMulVec, Matrix.of_apply]
  ring

private lemma projSkew_skew_and_casimir {D : ℕ} {B : Matrix (Fin D) (Fin D) ℝ} (hB : Bᵀ = -B)
    {x : Fin D → ℝ} (hx : vecNormSq x = 1) :
    (projSkew B x)ᵀ = -projSkew B x ∧ projSkew B x *ᵥ x = 0 := by
  have hP : (1 - Matrix.vecMulVec x x)ᵀ = 1 - Matrix.vecMulVec x x := by
    rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_vecMulVec]
  have hPx : (1 - Matrix.vecMulVec x x) *ᵥ x = 0 := by
    rw [Matrix.sub_mulVec, Matrix.one_mulVec]
    funext i
    simp only [Matrix.mulVec, Matrix.vecMulVec, Matrix.of_apply, dotProduct, Pi.sub_apply,
      Pi.zero_apply]
    have h1 : ∑ j : Fin D, x i * x j * x j = x i * vecNormSq x := by
      unfold vecNormSq dotProduct; rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    rw [h1, hx, mul_one, sub_self]
  constructor
  · unfold projSkew
    rw [Matrix.transpose_mul, Matrix.transpose_mul, hP, hB, Matrix.neg_mul, Matrix.mul_neg,
      Matrix.mul_assoc]
  · unfold projSkew
    rw [← Matrix.mulVec_mulVec, hPx, Matrix.mulVec_zero]

private lemma projSkew_dim2_zero {B : Matrix (Fin 2) (Fin 2) ℝ} (hB : Bᵀ = -B)
    {x : Fin 2 → ℝ} (hx : vecNormSq x = 1) :
    projSkew B x = 0 := by
  rw [projSkew_eq_expand hB x]
  have h00 : B 0 0 = 0 := by
    have := congr_fun (congr_fun hB 0) 0; simp at this; linarith
  have h11 : B 1 1 = 0 := by
    have := congr_fun (congr_fun hB 1) 1; simp at this; linarith
  have h10 : B 1 0 = -B 0 1 := by
    have := congr_fun (congr_fun hB 0) 1; simpa using this
  have hx' : x 0 * x 0 + x 1 * x 1 = 1 := by
    unfold vecNormSq dotProduct at hx; rwa [Fin.sum_univ_two] at hx
  ext i j
  fin_cases i <;> fin_cases j
  · simp only [Fin.zero_eta, Matrix.sub_apply, Matrix.add_apply, Matrix.vecMulVec,
      Matrix.of_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.zero_apply, h00]
    ring
  · simp only [Fin.zero_eta, Fin.mk_one, Matrix.sub_apply, Matrix.add_apply, Matrix.vecMulVec,
      Matrix.of_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.zero_apply, h00, h11, h10]
    linear_combination (-B 0 1) * hx'
  · simp only [Fin.zero_eta, Fin.mk_one, Matrix.sub_apply, Matrix.add_apply, Matrix.vecMulVec,
      Matrix.of_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.zero_apply, h00, h11, h10]
    linear_combination (B 0 1) * hx'
  · simp only [Fin.mk_one, Matrix.sub_apply, Matrix.add_apply, Matrix.vecMulVec,
      Matrix.of_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.zero_apply, h11, h10]
    ring

/-- Exact analytical coordinate Jacobiator identity for `projSkew B x = P_x B P_x` on `S^{D-1}`
in EVERY dimension `D`: `∑_l (Π_{il} ∂_l Π_{jk} + cyc.) = 2 (B_{ij}(Bx)_k + B_{jk}(Bx)_i + B_{ki}(Bx)_j)`. -/
private lemma projSkewCoordJac_eq {D : ℕ} {B : Matrix (Fin D) (Fin D) ℝ} (hB : Bᵀ = -B)
    (x : Fin D → ℝ) (i j k : Fin D) :
    projSkewCoordJac B x i j k = projSkewJac B x i j k := by
  set Pmat := projSkew B x
  have hP_exp : ∀ p q : Fin D, Pmat p q = B p q + x p * (B *ᵥ x) q - (B *ᵥ x) p * x q := by
    intro p q
    have := congr_fun (congr_fun (projSkew_eq_expand hB x) p) q
    simpa [Pmat, Matrix.sub_apply, Matrix.add_apply, Matrix.vecMulVec, Matrix.of_apply] using this
  let S : Fin D → Fin D → ℝ := fun p q => ∑ l : Fin D, B p l * B q l
  have hS_sym : ∀ p q, S p q = S q p := fun p q =>
    Finset.sum_congr rfl fun l _ => mul_comm _ _
  have hPBt : ∀ p q : Fin D,
      ∑ l : Fin D, Pmat p l * B q l = S p q + x p * (B *ᵥ (B *ᵥ x)) q - (B *ᵥ x) p * (B *ᵥ x) q := by
    intro p q
    have hpt : ∀ l : Fin D,
        Pmat p l * B q l = B p l * B q l + x p * (B q l * (B *ᵥ x) l) - (B *ᵥ x) p * (B q l * x l) := by
      intro l; rw [hP_exp p l]; ring
    simp_rw [hpt, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
    rfl
  have hcyc : ∀ p q r : Fin D,
      ∑ l : Fin D, Pmat p l * projSkewDeriv B x l q r =
        Pmat p q * (B *ᵥ x) r - Pmat p r * (B *ᵥ x) q +
        x q * (S p r + x p * (B *ᵥ (B *ᵥ x)) r - (B *ᵥ x) p * (B *ᵥ x) r) -
        x r * (S p q + x p * (B *ᵥ (B *ᵥ x)) q - (B *ᵥ x) p * (B *ᵥ x) q) := by
    intro p q r
    have hpt : ∀ l : Fin D,
        Pmat p l * projSkewDeriv B x l q r =
          (if q = l then Pmat p l * (B *ᵥ x) r else 0) +
          x q * (Pmat p l * B r l) -
          x r * (Pmat p l * B q l) -
          (if r = l then Pmat p l * (B *ᵥ x) q else 0) := by
      intro l
      unfold projSkewDeriv
      split_ifs <;> ring
    simp_rw [hpt]
    simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
      Finset.sum_ite_eq, Finset.mem_univ, if_true, hPBt]
    ring
  unfold projSkewCoordJac projSkewJac
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
  change (∑ l, Pmat i l * projSkewDeriv B x l j k) +
      (∑ l, Pmat j l * projSkewDeriv B x l k i) +
      (∑ l, Pmat k l * projSkewDeriv B x l i j) = _
  rw [hcyc i j k, hcyc j k i, hcyc k i j]
  have hP_skew : ∀ p q : Fin D, Pmat q p = -Pmat p q := by
    intro p q
    have hBq : B q p = -B p q := by
      have := congr_fun (congr_fun hB p) q; simpa using this
    rw [hP_exp q p, hP_exp p q, hBq]; ring
  rw [hS_sym j i, hS_sym k i, hS_sym k j, hP_skew k i, hP_skew i j, hP_skew j k,
    hP_exp i j, hP_exp j k, hP_exp k i]
  ring

private lemma rank4Skew4_skew : rank4Skew4ᵀ = -rank4Skew4 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [rank4Skew4]

private lemma projSkewJac_rank4_witness :
    projSkewJac rank4Skew4 (stdVec 3) 0 1 2 = 2 := by
  unfold projSkewJac rank4Skew4 stdVec
  simp [Matrix.mulVec, dotProduct, Fin.sum_univ_four]

private lemma projSkewJac_planeMat_zero {D : ℕ} (a b x : Fin D → ℝ) (i j k : Fin D) :
    projSkewJac (planeMat a b) x i j k = 0 := by
  unfold projSkewJac
  have hB : ∀ p q : Fin D, planeMat a b p q = b p * a q - a p * b q := fun p q => by
    simp [planeMat, Matrix.vecMulVec]
  have hBx : ∀ p : Fin D, (planeMat a b *ᵥ x) p = dotProduct a x * b p - dotProduct b x * a p := by
    intro p
    have := congrFun (planeMat_mulVec a b x) p
    simpa [Pi.sub_apply, Pi.smul_apply, smul_eq_mul] using this
  rw [hB i j, hB j k, hB k i, hBx i, hBx j, hBx k]
  ring

private lemma householder_orth_and_mulVec {D : ℕ} {u : Fin D → ℝ} (hu : vecNormSq u = 1) :
    (householder u)ᵀ = householder u ∧
    (householder u)ᵀ * householder u = 1 ∧
    (∀ w : Fin D → ℝ, householder u *ᵥ w = w - (2 * dotProduct u w) • u) := by
  have hsym : (householder u)ᵀ = householder u := by
    unfold householder
    rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_smul, Matrix.transpose_vecMulVec]
  have hmv : ∀ w : Fin D → ℝ, householder u *ᵥ w = w - (2 * dotProduct u w) • u := by
    intro w
    unfold householder
    rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec]
    funext i
    simp only [Matrix.mulVec, Matrix.vecMulVec, Matrix.of_apply, dotProduct, Pi.sub_apply,
      Pi.smul_apply, smul_eq_mul, Finset.mul_sum, Finset.sum_mul]
    congr 1
    refine Finset.sum_congr rfl fun j _ => by ring
  have horth : (householder u)ᵀ * householder u = 1 := by
    rw [hsym]
    apply Matrix.ext_of_mulVec_single
    intro j
    rw [← Matrix.mulVec_mulVec, Matrix.one_mulVec, hmv, hmv, dotProduct_sub, dotProduct_smul,
      smul_eq_mul]
    have huu : dotProduct u u = 1 := hu
    rw [huu]
    funext i
    simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    ring
  exact ⟨hsym, horth, hmv⟩

private lemma householder_det_eq_neg_one {D : ℕ} {u : Fin D → ℝ} (hu : vecNormSq u = 1) :
    (householder u).det = -1 := by
  have hD : 0 < D := by
    by_contra h0
    have hDz : D = 0 := by omega
    subst hDz
    simp [vecNormSq, dotProduct] at hu
  let e0 : Fin D → ℝ := stdVec ⟨0, hD⟩
  have he0_norm : vecNormSq e0 = 1 := by
    unfold vecNormSq dotProduct e0 stdVec
    rw [Finset.sum_eq_single ⟨0, hD⟩]
    · simp
    · intro j _ hj; simp [Pi.single_eq_of_ne hj]
    · intro h; exact absurd (Finset.mem_univ _) h
  have href : householder e0 = reflectFirst D := by
    ext i j
    unfold householder reflectFirst e0 stdVec
    by_cases hij : i = j
    · subst hij
      by_cases hi : i.val = 0
      · have hie : i = ⟨0, hD⟩ := Fin.ext hi
        subst hie
        simp [Matrix.vecMulVec]
        norm_num
      · have hie : i ≠ ⟨0, hD⟩ := fun h => hi (congrArg Fin.val h)
        simp [Matrix.vecMulVec, hi, Pi.single_eq_of_ne hie]
    · simp only [Matrix.sub_apply, Matrix.one_apply_ne hij, Matrix.smul_apply,
        Matrix.vecMulVec, Matrix.of_apply, smul_eq_mul, Matrix.diagonal_apply_ne _ hij]
      by_cases hi : i = ⟨0, hD⟩
      · subst hi
        simp [Pi.single_eq_of_ne (Ne.symm hij)]
      · simp [Pi.single_eq_of_ne hi]
  by_cases hue : u = e0
  · rw [hue, href]
    exact reflectFirst_det hD
  · let w : Fin D → ℝ := u - e0
    have hw_ne : w ≠ 0 := sub_ne_zero.mpr hue
    have hw_pos : 0 < vecNormSq w := by
      have hnn : 0 ≤ vecNormSq w := by
        unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun i _ => mul_self_nonneg (w i)
      refine lt_of_le_of_ne hnn (Ne.symm fun hz => hw_ne (dotProduct_self_eq_zero.mp hz))
    let v : Fin D → ℝ := (1 / Real.sqrt (vecNormSq w)) • w
    have hv_norm : vecNormSq v = 1 := by
      unfold vecNormSq dotProduct v
      simp only [Pi.smul_apply, smul_eq_mul]
      have h1 : ∑ i : Fin D, (1 / Real.sqrt (vecNormSq w) * w i) * (1 / Real.sqrt (vecNormSq w) * w i) =
          (1 / (Real.sqrt (vecNormSq w) * Real.sqrt (vecNormSq w))) * vecNormSq w := by
        unfold vecNormSq dotProduct; rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => by ring
      rw [h1, Real.mul_self_sqrt hw_pos.le, one_div, inv_mul_cancel₀ hw_pos.ne']
    have hHve0 : householder v *ᵥ e0 = u := by
      rw [(householder_orth_and_mulVec hv_norm).2.2 e0]
      have hwnorm : vecNormSq w = 2 - 2 * dotProduct u e0 := by
        unfold vecNormSq dotProduct w
        simp only [Pi.sub_apply]
        have hpt : ∀ i, (u i - e0 i) * (u i - e0 i) = u i * u i - 2 * (u i * e0 i) + e0 i * e0 i :=
          fun i => by ring
        simp_rw [hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
        change vecNormSq u - 2 * dotProduct u e0 + vecNormSq e0 = 2 - 2 * dotProduct u e0
        rw [hu, he0_norm]; ring
      have hdot : dotProduct v e0 = (dotProduct u e0 - 1) / Real.sqrt (vecNormSq w) := by
        unfold v w
        rw [smul_dotProduct, sub_dotProduct, smul_eq_mul]
        have he0e0 : dotProduct e0 e0 = 1 := he0_norm
        rw [he0e0]; ring
      funext i
      have hsq : (Real.sqrt (vecNormSq w)) ^ 2 = 2 - 2 * dotProduct u e0 := by
        rw [Real.sq_sqrt hw_pos.le, hwnorm]
      have hsq_ne : Real.sqrt (vecNormSq w) ≠ 0 := (Real.sqrt_pos.mpr hw_pos).ne'
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, hdot, v]
      have hwi : w i = u i - e0 i := rfl
      rw [hwi]
      field_simp [hsq_ne]
      linear_combination (e0 i - u i) * hsq
    have hconj : householder v * householder e0 * householder v = householder u := by
      have hv_sym := (householder_orth_and_mulVec hv_norm).1
      have hv_sq : householder v * householder v = 1 := by
        have := (householder_orth_and_mulVec hv_norm).2.1
        rwa [hv_sym] at this
      have hvv : householder v * Matrix.vecMulVec e0 e0 * householder v = Matrix.vecMulVec u u := by
        calc householder v * Matrix.vecMulVec e0 e0 * householder v
            = householder v * Matrix.vecMulVec e0 e0 * (householder v)ᵀ := by rw [hv_sym]
          _ = Matrix.vecMulVec (householder v *ᵥ e0) (householder v *ᵥ e0) := by
              rw [Matrix.mul_vecMulVec, Matrix.vecMulVec_mul, ← Matrix.mulVec_transpose,
                Matrix.transpose_transpose]
          _ = Matrix.vecMulVec u u := by rw [hHve0]
      change householder v * (1 - (2 : ℝ) • Matrix.vecMulVec e0 e0) * householder v =
        1 - (2 : ℝ) • Matrix.vecMulVec u u
      rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, hv_sq, Matrix.mul_smul, Matrix.smul_mul]
      exact congrArg (fun M => 1 - (2 : ℝ) • M) hvv
    have hv_det_sq : (householder v).det * (householder v).det = 1 := by
      have hv_sq : householder v * householder v = 1 := by
        have h1 := (householder_orth_and_mulVec hv_norm).1
        have h2 := (householder_orth_and_mulVec hv_norm).2.1
        rwa [h1] at h2
      rw [← Matrix.det_mul, hv_sq, Matrix.det_one]
    rw [← hconj, Matrix.det_mul, Matrix.det_mul, href, reflectFirst_det hD]
    nlinarith [hv_det_sq]

private lemma linear_skew_orth_carrier_zero {D : ℕ} (J : Matrix (Fin D) (Fin D) ℝ)
    (hJ : Jᵀ = -J) (h : Fin D → ℝ) (hh : h ≠ 0)
    (hker : ∀ F : Fin D → ℝ, dotProduct F h = 0 → J *ᵥ F = 0) :
    J = 0 := by
  have hh_pos : dotProduct h h ≠ 0 := fun hz => hh (dotProduct_self_eq_zero.mp hz)
  have hJ_formula : ∀ y : Fin D → ℝ, J *ᵥ y = (dotProduct y h / dotProduct h h) • (J *ᵥ h) := by
    intro y
    let yperp : Fin D → ℝ := y - (dotProduct y h / dotProduct h h) • h
    have hyperp : dotProduct yperp h = 0 := by
      unfold yperp
      rw [sub_dotProduct, smul_dotProduct, smul_eq_mul, div_mul_cancel₀ _ hh_pos, sub_self]
    have h0 := hker yperp hyperp
    unfold yperp at h0
    rw [Matrix.mulVec_sub, Matrix.mulVec_smul, sub_eq_zero] at h0
    exact h0
  have hJh0 : J *ᵥ h = 0 := by
    have hnorm : dotProduct (J *ᵥ h) (J *ᵥ h) = 0 := by
      have h1 : dotProduct (J *ᵥ h) (J *ᵥ h) = dotProduct h (Jᵀ *ᵥ (J *ᵥ h)) := by
        rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, dotProduct_comm]
      rw [hJ, Matrix.neg_mulVec, dotProduct_neg, hJ_formula (J *ᵥ h), dotProduct_smul,
        smul_eq_mul, skew_quad_zero hJ h, mul_zero, neg_zero] at h1
      exact h1
    exact dotProduct_self_eq_zero.mp hnorm
  apply Matrix.ext_of_mulVec_single
  intro j
  rw [hJ_formula (Pi.single j 1), hJh0, smul_zero, Matrix.zero_mulVec]

private lemma orderedSpin5_witness :
    dotProduct (axis5 3) (orderedSpin5 1 (1 / 2) 3 4) = 4 / 5 ∧
    dotProduct (axis5 3) (orderedSpin5 1 (1 / 2) 4 3) = 12 / 25 ∧
    orderedSpin5 1 (1 / 2) 3 4 ≠ orderedSpin5 1 (1 / 2) 4 3 ∧
    (∀ (P : CLRProfile) (r : ℝ),
      let m0 := axis5 1
      let mA := drivenCayleyVec (axis5 0) (axis5 1) (axis5 2) (axis5 3) 1 (1 / 2) m0
      let mAB := orderedSpin5 1 (1 / 2) 3 4
      let mB := drivenCayleyVec (axis5 0) (axis5 1) (axis5 2) (axis5 4) 1 (1 / 2) m0
      let mBA := orderedSpin5 1 (1 / 2) 4 3
      let F5 := fun m : Fin 5 → ℝ =>
        sdNetworkFreeCap P singleSiteGraph r ![axis5 0] ![m] Fin.elim0
      F5 mA = F5 m0 ∧ F5 mAB = F5 mA ∧ F5 mB = F5 m0 ∧ F5 mBA = F5 mB) := by
  have hdot : ∀ i j : Fin 5, dotProduct (axis5 i) (axis5 j) = if i = j then 1 else 0 := by
    intro i j; simp [axis5, stdVec, Pi.single_apply, eq_comm]
  have haside : ∀ i j : Fin 5, i ≠ j → asideVec (axis5 j) (axis5 i) = axis5 i := by
    intro i j hij; simp [asideVec, hdot, hij]
  have hturn : ∀ a b : Fin 5 → ℝ, ∀ t x, cayleyStep (planeMat a b) (2 * t) x = planeTurn a b t x :=
    fun a b t x => (planeTurn_eq_cayleyStep a b t x).symm
  have hq : ∀ i j : Fin 5, i ≠ j → planeTurn (axis5 i) (axis5 j) 1 (axis5 i) = axis5 j := by
    intro i j hij
    norm_num [planeTurn, planeMat_mulVec, planeAreaSq, hdot, hij, hij.symm,
      dotProduct_sub, dotProduct_smul]
  have hst : ∀ i j k : Fin 5, i ≠ k → j ≠ k → ∀ t, planeTurn (axis5 i) (axis5 j) t (axis5 k) = axis5 k := by
    intro i j k hik hjk t
    simp [planeTurn, planeMat_mulVec, hdot, hik, hjk]
  have hdrv : ∀ v : Fin 5, (v = 3 ∨ v = 4) → ∀ t m,
      drivenCayleyVec (axis5 0) (axis5 1) (axis5 2) (axis5 v) 1 t m =
        planeTurn (axis5 1) (axis5 v) t m := by
    intro v hv t m
    unfold drivenCayleyVec carryPlaneVec
    rw [hturn, hturn, hturn, haside 2 0 (by decide), haside v 0 (by omega),
      haside 1 0 (by decide), hst 2 v 1 (by decide) (by omega), hq 2 v (by omega)]
  have hA : dotProduct (axis5 3) (orderedSpin5 1 (1 / 2) 3 4) = 4 / 5 := by
    simp only [orderedSpin5, hdrv 3 (Or.inl rfl), hdrv 4 (Or.inr rfl)]
    simp +decide [planeTurn, planeMat_mulVec, planeAreaSq, dotProduct_add, dotProduct_smul, hdot]
    norm_num
  have hB : dotProduct (axis5 3) (orderedSpin5 1 (1 / 2) 4 3) = 12 / 25 := by
    simp only [orderedSpin5, hdrv 3 (Or.inl rfl), hdrv 4 (Or.inr rfl)]
    simp +decide [planeTurn, planeMat_mulVec, planeAreaSq, dotProduct_add, dotProduct_smul, hdot]
    norm_num
  have hF5_zero : ∀ m : Fin 5 → ℝ, dotProduct (axis5 0) m = 0 →
      ∀ (P : CLRProfile) (r : ℝ), sdNetworkFreeCap P singleSiteGraph r ![axis5 0] ![m] Fin.elim0 = 0 := by
    intro m hm P r
    simp [sdNetworkFreeCap, hm]
  have hd0_turn : ∀ v : Fin 5, (v = 3 ∨ v = 4) → ∀ t m,
      dotProduct (axis5 0) m = 0 →
      dotProduct (axis5 0) (drivenCayleyVec (axis5 0) (axis5 1) (axis5 2) (axis5 v) 1 t m) = 0 := by
    intro v hv t m hm
    rw [hdrv v hv t m]
    have hv0 : v ≠ 0 := by omega
    simp only [planeTurn, planeMat_mulVec, dotProduct_add, dotProduct_sub, dotProduct_smul,
      dotProduct_comm (axis5 0) (axis5 1), dotProduct_comm (axis5 0) (axis5 v), hm, hdot,
      hv0, if_false, smul_zero]
    norm_num [hdot, hv0]
  have h01 : dotProduct (axis5 0) (axis5 1) = 0 := by simp [hdot]
  refine ⟨hA, hB, fun heq => ?_, ?_⟩
  · rw [heq, hB] at hA
    norm_num at hA
  · intro P r m0 mA mAB mB mBA F5
    have hm0 : dotProduct (axis5 0) m0 = 0 := h01
    have hmA : dotProduct (axis5 0) mA = 0 := hd0_turn 3 (Or.inl rfl) (1 / 2) m0 hm0
    have hmAB : dotProduct (axis5 0) mAB = 0 := hd0_turn 4 (Or.inr rfl) (1 / 2) mA hmA
    have hmB : dotProduct (axis5 0) mB = 0 := hd0_turn 4 (Or.inr rfl) (1 / 2) m0 hm0
    have hmBA : dotProduct (axis5 0) mBA = 0 := hd0_turn 3 (Or.inl rfl) (1 / 2) mB hmB
    dsimp only [F5]
    rw [hF5_zero m0 hm0, hF5_zero mA hmA, hF5_zero mAB hmAB, hF5_zero mB hmB, hF5_zero mBA hmBA]
    exact ⟨rfl, rfl, rfl, rfl⟩

/-- **Node 3 (`episode_plane_lie_poisson_order_and_jacobi_obstructions`, `.mathematics`):**
Complete arbitrary-dimensional episode-plane Lie–Poisson unification and all three higher-D
precession obstructions (Theorems 2.1–2.4 of `docs/MAXWELL_UNIFIED_DERIVATION.md`):
1. **Arbitrary-$D$ Episode-Plane Lie–Poisson Bracket `Π_{n, Ω}` (Theorem 2.1):**
   Skew-symmetry, sphere Casimir `Π x = 0`, exact Hamiltonian velocity `Π(-s n) = s (Ω x)`,
   adapted 3D `+λ [x]×` sign match, exact coordinate Jacobi identity in EVERY dimension `D` for
   every plane `Ω = planeMat a b` (`a, b ⊥ n`, `‖n‖² = 1`), full `O(D)` covariance, exact midpoint
   match to `cayleyStep Ω (2*t)`, exact continuous flow `planeFlow` solving `ẋ = ω Ω x` with
   `x(1) = cayleyStep Ω (2*t) x`, AND exact 5D `4/5` vs `12/25` order separation witness.
2. **Projected Bivector `P_x B P_x` Classification (Theorem 2.2):**
   Skew-symmetry, sphere Casimir, `D = 2` identical vanishing on `S¹`, exact analytical coordinate
   Jacobiator identity `projSkewCoordJac B x = projSkewJac B x` for every `D`, explicit `D = 4`
   rank-4 counterexample (`projSkewJac rank4Skew4 (stdVec 3) 0 1 2 = 2 ≠ 0`), and exact rank-2
   Jacobiator vanishing for every `planeMat a b`.
3. **Local-Field Equivariance No-Go & Linear-Skew Carrier-Gate Obstruction (Theorems 2.3–2.4):**
   Every `O(D)`-equivariant (`∀ D`) or `SO(D)`-equivariant (`∀ D ≥ 4`) map `v(x, H) ⊥ x, H`
   vanishes identically, AND every skew-symmetric matrix `J` annihilating `h^⊥` (`h ≠ 0`) is `0`. -/
theorem episode_plane_lie_poisson_order_and_jacobi_obstructions :
    ((∀ {D : ℕ} (n a b x : Fin D → ℝ) (s t : ℝ) (Q : Matrix (Fin D) (Fin D) ℝ),
      vecNormSq n = 1 → dotProduct a n = 0 → dotProduct b n = 0 → Qᵀ * Q = 1 →
      let Ω := planeMat a b
      (episodeBracket n Ω x)ᵀ = -episodeBracket n Ω x ∧
      episodeBracket n Ω x *ᵥ x = 0 ∧
      episodeBracket n Ω x *ᵥ (-(s • n)) = s • (Ω *ᵥ x) ∧
      (∀ i j k, episodeBracketJac n Ω x i j k = 0) ∧
      episodeBracket (Q *ᵥ n) (Q * Ω * Qᵀ) (Q *ᵥ x) = Q * episodeBracket n Ω x * Qᵀ ∧
      (1 - t • Ω) *ᵥ cayleyStep Ω (2 * t) x = (1 + t • Ω) *ᵥ x) ∧
     (∀ (lam : ℝ) (x : Fin 3 → ℝ),
      episodeBracket eZ3 (lam • crossMat3 eZ3) x = lam • crossMat3 x) ∧
     (∀ {D : ℕ} (a b x : Fin D → ℝ) (lam t τ : ℝ),
      0 < lam → planeAreaSq a b = lam ^ 2 →
      planeFlow a b lam t 0 x = x ∧
      (∀ i, HasDerivAt (fun s => planeFlow a b lam t s x i)
        (((2 * Real.arctan (t * lam) / lam) • (planeMat a b *ᵥ planeFlow a b lam t τ x)) i) τ) ∧
      planeFlow a b lam t 1 x = cayleyStep (planeMat a b) (2 * t) x) ∧
     (dotProduct (axis5 3) (orderedSpin5 1 (1 / 2) 3 4) = 4 / 5 ∧
      dotProduct (axis5 3) (orderedSpin5 1 (1 / 2) 4 3) = 12 / 25 ∧
      orderedSpin5 1 (1 / 2) 3 4 ≠ orderedSpin5 1 (1 / 2) 4 3 ∧
      (∀ (P : CLRProfile) (r : ℝ),
        let m0 := axis5 1
        let mA := drivenCayleyVec (axis5 0) (axis5 1) (axis5 2) (axis5 3) 1 (1 / 2) m0
        let mAB := orderedSpin5 1 (1 / 2) 3 4
        let mB := drivenCayleyVec (axis5 0) (axis5 1) (axis5 2) (axis5 4) 1 (1 / 2) m0
        let mBA := orderedSpin5 1 (1 / 2) 4 3
        let F5 := fun m : Fin 5 → ℝ =>
          sdNetworkFreeCap P singleSiteGraph r ![axis5 0] ![m] Fin.elim0
        F5 mA = F5 m0 ∧ F5 mAB = F5 mA ∧ F5 mB = F5 m0 ∧ F5 mBA = F5 mB))) ∧
    ((∀ {D : ℕ} (B : Matrix (Fin D) (Fin D) ℝ) (x : Fin D → ℝ),
      Bᵀ = -B → vecNormSq x = 1 →
      (projSkew B x)ᵀ = -projSkew B x ∧
      projSkew B x *ᵥ x = 0 ∧
      (∀ i j k, projSkewCoordJac B x i j k = projSkewJac B x i j k)) ∧
     (∀ (B : Matrix (Fin 2) (Fin 2) ℝ) (x : Fin 2 → ℝ),
      Bᵀ = -B → vecNormSq x = 1 → projSkew B x = 0) ∧
     (rank4Skew4ᵀ = -rank4Skew4 ∧ projSkewJac rank4Skew4 (stdVec 3) 0 1 2 = 2) ∧
     (∀ {D : ℕ} (a b x : Fin D → ℝ) (i j k : Fin D),
      projSkewJac (planeMat a b) x i j k = 0)) ∧
    ((∀ {D : ℕ} (f : (Fin D → ℝ) → (Fin D → ℝ) → (Fin D → ℝ)),
      (∀ x H, dotProduct (f x H) x = 0 ∧ dotProduct (f x H) H = 0) →
      (∀ Q : Matrix (Fin D) (Fin D) ℝ, Qᵀ * Q = 1 → ∀ x H, f (Q *ᵥ x) (Q *ᵥ H) = Q *ᵥ f x H) →
      ∀ x H, f x H = 0) ∧
     (∀ {D : ℕ} (_hD : 4 ≤ D) (f : (Fin D → ℝ) → (Fin D → ℝ) → (Fin D → ℝ)),
      (∀ x H, dotProduct (f x H) x = 0 ∧ dotProduct (f x H) H = 0) →
      (∀ Q : Matrix (Fin D) (Fin D) ℝ, Qᵀ * Q = 1 → Q.det = 1 →
        ∀ x H, f (Q *ᵥ x) (Q *ᵥ H) = Q *ᵥ f x H) →
      ∀ x H, f x H = 0) ∧
     (∀ {D : ℕ} (J : Matrix (Fin D) (Fin D) ℝ) (h : Fin D → ℝ),
      Jᵀ = -J → h ≠ 0 → (∀ F, dotProduct F h = 0 → J *ᵥ F = 0) → J = 0)) := by
  refine ⟨⟨?_, episodeBracket_adapted_3d, ?_, orderedSpin5_witness⟩,
    ⟨?_, fun B x hB hx => projSkew_dim2_zero hB hx, ⟨rank4Skew4_skew, projSkewJac_rank4_witness⟩,
      fun a b x i j k => projSkewJac_planeMat_zero a b x i j k⟩,
    ⟨?_, ?_, fun J h hJ hh hker => linear_skew_orth_carrier_zero J hJ h hh hker⟩⟩
  · intro D n a b x s t Q hn ha hb hQ Ω
    have hΩ : Ωᵀ = -Ω := planeMat_skew a b
    have hΩn : Ω *ᵥ n = 0 := by rw [planeMat_mulVec, ha, hb, zero_smul, zero_smul, sub_self]
    exact ⟨episodeBracket_skew n hΩ x, episodeBracket_casimir n hΩ x,
      episodeBracket_velocity hn hΩ hΩn s x,
      fun i j k => episodeBracket_plane_jacobi hn ha hb x i j k,
      episodeBracket_cov hQ n Ω x, cayleyStep_midpoint hΩ t x⟩
  · intro D a b x lam t τ hlam harea
    exact ⟨planeFlow_zero a b lam t x,
      fun i => planeFlow_hasDerivAt a b hlam harea t τ x i,
      planeFlow_one_eq_cayleyStep a b hlam harea t x⟩
  · intro D B x hB hx
    exact ⟨(projSkew_skew_and_casimir hB hx).1, (projSkew_skew_and_casimir hB hx).2,
      fun i j k => projSkewCoordJac_eq hB x i j k⟩
  · intro D f horth heq x H
    by_contra hv_ne
    set v := f x H
    have hv_pos : 0 < vecNormSq v := by
      have hnn : 0 ≤ vecNormSq v := by
        unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)
      exact lt_of_le_of_ne hnn (Ne.symm fun hz => hv_ne (dotProduct_self_eq_zero.mp hz))
    let u : Fin D → ℝ := (1 / Real.sqrt (vecNormSq v)) • v
    have hu_norm : vecNormSq u = 1 := by
      unfold vecNormSq dotProduct u
      simp only [Pi.smul_apply, smul_eq_mul]
      have h1 : ∑ i : Fin D, (1 / Real.sqrt (vecNormSq v) * v i) * (1 / Real.sqrt (vecNormSq v) * v i) =
          (1 / (Real.sqrt (vecNormSq v) * Real.sqrt (vecNormSq v))) * vecNormSq v := by
        unfold vecNormSq dotProduct; rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => by ring
      rw [h1, Real.mul_self_sqrt hv_pos.le, one_div, inv_mul_cancel₀ hv_pos.ne']
    have hH := householder_orth_and_mulVec hu_norm
    have hux : dotProduct u x = 0 := by
      unfold u; rw [smul_dotProduct, (horth x H).1, smul_zero]
    have huH : dotProduct u H = 0 := by
      unfold u; rw [smul_dotProduct, (horth x H).2, smul_zero]
    have hQx : householder u *ᵥ x = x := by rw [hH.2.2 x, hux, mul_zero, zero_smul, sub_zero]
    have hQH : householder u *ᵥ H = H := by rw [hH.2.2 H, huH, mul_zero, zero_smul, sub_zero]
    have hQv : householder u *ᵥ v = -v := by
      rw [hH.2.2 v]
      have huv : dotProduct u v = Real.sqrt (vecNormSq v) := by
        unfold u; rw [smul_dotProduct, smul_eq_mul]
        change 1 / Real.sqrt (vecNormSq v) * vecNormSq v = Real.sqrt (vecNormSq v)
        have hsq : (Real.sqrt (vecNormSq v)) ^ 2 = vecNormSq v :=
          Real.sq_sqrt hv_pos.le
        have hne : Real.sqrt (vecNormSq v) ≠ 0 := (Real.sqrt_pos.mpr hv_pos).ne'
        field_simp [hne]; exact hsq.symm
      funext i
      simp only [Pi.sub_apply, Pi.smul_apply, Pi.neg_apply, smul_eq_mul, huv, u]
      have hne : Real.sqrt (vecNormSq v) ≠ 0 := (Real.sqrt_pos.mpr hv_pos).ne'
      field_simp [hne]; ring
    have hfix := heq (householder u) hH.2.1 x H
    rw [hQx, hQH, hQv] at hfix
    have hzero : (2 : ℝ) • v = 0 := by
      funext i
      have hi := congrFun hfix i
      simp only [Pi.smul_apply, Pi.zero_apply, Pi.neg_apply, smul_eq_mul] at hi ⊢
      linarith
    exact hv_ne (by
      funext i
      have hi := congrFun hzero i
      simp only [Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at hi ⊢
      linarith)
  · intro D hD f horth heq x H
    by_contra hv_ne
    set v := f x H
    have hv_pos : 0 < vecNormSq v := by
      have hnn : 0 ≤ vecNormSq v := by
        unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun i _ => mul_self_nonneg (v i)
      exact lt_of_le_of_ne hnn (Ne.symm fun hz => hv_ne (dotProduct_self_eq_zero.mp hz))
    let u₁ : Fin D → ℝ := (1 / Real.sqrt (vecNormSq v)) • v
    have hu₁_norm : vecNormSq u₁ = 1 := by
      unfold vecNormSq dotProduct u₁
      simp only [Pi.smul_apply, smul_eq_mul]
      have h1 : ∑ i : Fin D, (1 / Real.sqrt (vecNormSq v) * v i) * (1 / Real.sqrt (vecNormSq v) * v i) =
          (1 / (Real.sqrt (vecNormSq v) * Real.sqrt (vecNormSq v))) * vecNormSq v := by
        unfold vecNormSq dotProduct; rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => by ring
      rw [h1, Real.mul_self_sqrt hv_pos.le, one_div, inv_mul_cancel₀ hv_pos.ne']
    -- Find a nonzero vector `w` orthogonal to `{x, H, u₁}` via rank-nullity (`3 < D`).
    let φ : (Fin D → ℝ) →ₗ[ℝ] (Fin 3 → ℝ) :=
      { toFun := fun z => ![dotProduct x z, dotProduct H z, dotProduct u₁ z]
        map_add' := fun z₁ z₂ => by
          ext i; fin_cases i <;> simp [dotProduct_add]
        map_smul' := fun c z => by
          ext i; fin_cases i <;> simp [dotProduct_smul] }
    have hlt : Module.finrank ℝ (Fin 3 → ℝ) < Module.finrank ℝ (Fin D → ℝ) := by
      simp only [Module.finrank_fin_fun]; omega
    have hker_ne : LinearMap.ker φ ≠ ⊥ := by
      intro hbot
      have hinj : Function.Injective φ := LinearMap.ker_eq_bot.mp hbot
      have hle := LinearMap.finrank_le_finrank_of_injective hinj
      omega
    obtain ⟨w, hw_mem, hw_ne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hker_ne
    have hwx : dotProduct x w = 0 := by simpa [φ] using congrFun hw_mem 0
    have hwH : dotProduct H w = 0 := by simpa [φ] using congrFun hw_mem 1
    have hwu₁ : dotProduct u₁ w = 0 := by simpa [φ] using congrFun hw_mem 2
    have hw_pos : 0 < vecNormSq w := by
      have hnn : 0 ≤ vecNormSq w := by
        unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun i _ => mul_self_nonneg (w i)
      exact lt_of_le_of_ne hnn (Ne.symm fun hz => hw_ne (dotProduct_self_eq_zero.mp hz))
    let u₂ : Fin D → ℝ := (1 / Real.sqrt (vecNormSq w)) • w
    have hu₂_norm : vecNormSq u₂ = 1 := by
      unfold vecNormSq dotProduct u₂
      simp only [Pi.smul_apply, smul_eq_mul]
      have h1 : ∑ i : Fin D, (1 / Real.sqrt (vecNormSq w) * w i) * (1 / Real.sqrt (vecNormSq w) * w i) =
          (1 / (Real.sqrt (vecNormSq w) * Real.sqrt (vecNormSq w))) * vecNormSq w := by
        unfold vecNormSq dotProduct; rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => by ring
      rw [h1, Real.mul_self_sqrt hw_pos.le, one_div, inv_mul_cancel₀ hw_pos.ne']
    have hH1 := householder_orth_and_mulVec hu₁_norm
    have hH2 := householder_orth_and_mulVec hu₂_norm
    let Q := householder u₁ * householder u₂
    have hQ_orth : Qᵀ * Q = 1 := by
      unfold Q
      rw [Matrix.transpose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc (householder u₁)ᵀ,
        hH1.2.1, Matrix.one_mul, hH2.2.1]
    have hQ_det : Q.det = 1 := by
      unfold Q
      rw [Matrix.det_mul, householder_det_eq_neg_one hu₁_norm,
        householder_det_eq_neg_one hu₂_norm]
      norm_num
    have hu₁x : dotProduct u₁ x = 0 := by unfold u₁; rw [smul_dotProduct, (horth x H).1, smul_zero]
    have hu₁H : dotProduct u₁ H = 0 := by unfold u₁; rw [smul_dotProduct, (horth x H).2, smul_zero]
    have hu₂x : dotProduct u₂ x = 0 := by
      unfold u₂; rw [smul_dotProduct, dotProduct_comm, hwx, smul_zero]
    have hu₂H : dotProduct u₂ H = 0 := by
      unfold u₂; rw [smul_dotProduct, dotProduct_comm, hwH, smul_zero]
    have hu₂v : dotProduct u₂ v = 0 := by
      have hvw : dotProduct v w = 0 := by
        have h1 : (1 / Real.sqrt (vecNormSq v)) * dotProduct v w = 0 := by
          simpa [u₁, smul_dotProduct, smul_eq_mul] using hwu₁
        have hne : (1 / Real.sqrt (vecNormSq v)) ≠ 0 :=
          div_ne_zero one_ne_zero (Real.sqrt_pos.mpr hv_pos).ne'
        exact (mul_eq_zero.mp h1).resolve_left hne
      unfold u₂; rw [smul_dotProduct, dotProduct_comm, hvw, smul_zero]
    have hQx : Q *ᵥ x = x := by
      unfold Q; rw [← Matrix.mulVec_mulVec, hH2.2.2 x, hu₂x, mul_zero, zero_smul, sub_zero,
        hH1.2.2 x, hu₁x, mul_zero, zero_smul, sub_zero]
    have hQH : Q *ᵥ H = H := by
      unfold Q; rw [← Matrix.mulVec_mulVec, hH2.2.2 H, hu₂H, mul_zero, zero_smul, sub_zero,
        hH1.2.2 H, hu₁H, mul_zero, zero_smul, sub_zero]
    have hQv : Q *ᵥ v = -v := by
      unfold Q; rw [← Matrix.mulVec_mulVec, hH2.2.2 v, hu₂v, mul_zero, zero_smul, sub_zero,
        hH1.2.2 v]
      have huv : dotProduct u₁ v = Real.sqrt (vecNormSq v) := by
        unfold u₁; rw [smul_dotProduct, smul_eq_mul]
        change 1 / Real.sqrt (vecNormSq v) * vecNormSq v = Real.sqrt (vecNormSq v)
        have hsq : (Real.sqrt (vecNormSq v)) ^ 2 = vecNormSq v :=
          Real.sq_sqrt hv_pos.le
        have hne : Real.sqrt (vecNormSq v) ≠ 0 := (Real.sqrt_pos.mpr hv_pos).ne'
        field_simp [hne]; exact hsq.symm
      funext i
      simp only [Pi.sub_apply, Pi.smul_apply, Pi.neg_apply, smul_eq_mul, huv, u₁]
      have hne : Real.sqrt (vecNormSq v) ≠ 0 := (Real.sqrt_pos.mpr hv_pos).ne'
      field_simp [hne]; ring
    have hfix := heq Q hQ_orth hQ_det x H
    rw [hQx, hQH, hQv] at hfix
    have hzero : (2 : ℝ) • v = 0 := by
      funext i
      have hi := congrFun hfix i
      simp only [Pi.smul_apply, Pi.zero_apply, Pi.neg_apply, smul_eq_mul] at hi ⊢
      linarith
    exact hv_ne (by
      funext i
      have hi := congrFun hzero i
      simp only [Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at hi ⊢
      linarith)

private lemma eX3_unit : vecNormSq eX3 = 1 := by
  norm_num [vecNormSq, dotProduct, eX3, Fin.sum_univ_succ]

private lemma eY3_unit : vecNormSq eY3 = 1 := by
  norm_num [vecNormSq, dotProduct, eY3, Fin.sum_univ_succ]

private lemma neg_eY3_unit : vecNormSq (-eY3) = 1 := by
  norm_num [vecNormSq, dotProduct, eY3, Fin.sum_univ_succ]

private lemma eZ3_unit : vecNormSq eZ3 = 1 := by
  norm_num [vecNormSq, dotProduct, eZ3, Fin.sum_univ_succ]

private lemma crossMat3_skew (H : Fin 3 → ℝ) : (crossMat3 H)ᵀ = -crossMat3 H := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [crossMat3]

/-- **Node 4 (`episode_plane_cayley_zero_spine_capital_cost_and_cycle_witness`, `.rooted`,
`spine_law_strict`):**
Specializes the Episode-Plane Lie–Poisson Cayley turn directly onto Foundation's spine capital
`s2NetworkFreeCap` (`SpineSU2.su2Energy`), with approved spine anchors in every top-level conjunct:
1. On any **loopless** `BondGraph n m` (`∀ e, g.src e ≠ g.dst e`) and nonnegative bonds `k`, any
   single-site episode-plane Cayley step `cayleyStep (planeMat a b) (2*t)` orthogonal to the live
   local field `effField g k h x i` preserves unit norm, local field alignment, and exact whole-network
   `s2NetworkFreeCap` (`ΔF = 0`).
2. **Closed-Cycle Zero-Cost, Zero-Switching-Work Order-Separation Witness (`0 → eX3 → eY3 → 0`):**
   Starting at `eZ3` on `singleSiteGraph`, both quarter-turn schedules (`rodriguesAboutField` at
   `π/2` = `cayleyStep (crossMat3 ·) 2`) incur **zero** `s2NetworkFreeCap` change on every held leg
   and **zero** net switching work around the closed cycle, yet end at `-eY3` vs `eX3` with exact
   squared separation `vecNormSq (-eY3 - eX3) = 2` (`-eY3 ≠ eX3`)! -/
theorem episode_plane_cayley_zero_spine_capital_cost_and_cycle_witness :
    (∀ (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
      (h : Fin n → Fin 3 → ℝ) (k : Fin m → ℝ) (x : Fin n → Fin 3 → ℝ)
      (hx : ∀ j, vecNormSq (x j) = 1) (i : Fin n) (a b : Fin 3 → ℝ) (t : ℝ),
      (∀ e, g.src e ≠ g.dst e) → (∀ e, 0 ≤ k e) →
      dotProduct a (effField g k h x i) = 0 → dotProduct b (effField g k h x i) = 0 →
      let x' := Function.update x i (cayleyStep (planeMat a b) (2 * t) (x i))
      ∃ hx' : ∀ j, vecNormSq (x' j) = 1,
        s2NetworkFreeCap P g r h x' hx' k = s2NetworkFreeCap P g r h x hx k ∧
        dotProduct (x' i) (effField g k h x i) = dotProduct (x i) (effField g k h x i)) ∧
    (∀ (P : CLRProfile) (r : ℝ),
      let stepX := fun m => cayleyStep (crossMat3 eX3) 2 m
      let stepY := fun m => cayleyStep (crossMat3 eY3) 2 m
      let mA := stepX eZ3
      let mAB := stepY mA
      let mB := stepY eZ3
      let mBA := stepX mB
      let F := fun (hv mv : Fin 3 → ℝ) (hm : vecNormSq mv = 1) =>
        s2NetworkFreeCap P singleSiteGraph r ![hv] (fun _ => mv) (fun _ => hm) Fin.elim0
      mA = -eY3 ∧ mAB = -eY3 ∧ mB = eX3 ∧ mBA = eX3 ∧
      mA = rodriguesAboutField eX3 (Real.pi / 2) eZ3 ∧
      mAB = rodriguesAboutField eY3 (Real.pi / 2) mA ∧
      mB = rodriguesAboutField eY3 (Real.pi / 2) eZ3 ∧
      mBA = rodriguesAboutField eX3 (Real.pi / 2) mB ∧
      vecNormSq (mAB - mBA) = 2 ∧ mAB ≠ mBA ∧
      ∃ (hmA_u : vecNormSq mA = 1) (hmAB_u : vecNormSq mAB = 1)
        (hmB_u : vecNormSq mB = 1) (hmBA_u : vecNormSq mBA = 1),
        F eX3 mA hmA_u = F eX3 eZ3 eZ3_unit ∧
        F eY3 mAB hmAB_u = F eY3 mA hmA_u ∧
        F eY3 mB hmB_u = F eY3 eZ3 eZ3_unit ∧
        F eX3 mBA hmBA_u = F eX3 mB hmB_u ∧
        ((F eX3 eZ3 eZ3_unit - F 0 eZ3 eZ3_unit) +
         (F eY3 mA hmA_u - F eX3 mA hmA_u) +
         (F 0 mAB hmAB_u - F eY3 mAB hmAB_u)) = 0 ∧
        ((F eY3 eZ3 eZ3_unit - F 0 eZ3 eZ3_unit) +
         (F eX3 mB hmB_u - F eY3 mB hmB_u) +
         (F 0 mBA hmBA_u - F eX3 mBA hmBA_u)) = 0) := by
  refine ⟨?_, ?_⟩
  · intro P n m g r h k x hx i a b t hloop hk ha hb x'
    have hΩH : planeMat a b *ᵥ effField g k h x i = 0 := by
      rw [planeMat_mulVec, ha, hb, zero_smul, zero_smul, sub_self]
    have h6 := (discrete_rodrigues_cayley_precession_and_alternating_llg_free_capital_ascent.1
      P g r h k x hx i 0 [] hloop hk).2.2.2.2
      (planeMat a b) (2 * t) h x (planeMat_skew a b) hx hΩH
    have hx' : ∀ j, vecNormSq (x' j) = 1 := by
      intro j
      by_cases hji : j = i
      · subst hji; simpa [x'] using h6.2.1
      · simp [x', hji, hx j]
    refine ⟨hx', ?_, by simpa [x'] using h6.2.2.1⟩
    rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_all P g r h x' hx' k hk,
      s2NetworkFreeCap_eq_sdNetworkFreeCap_all P g r h x hx k hk]
    exact h6.2.2.2
  · intro P r stepX stepY mA mAB mB mBA F
    have hmA : mA = -eY3 := by
      dsimp only [mA, stepX]
      rw [show (2 : ℝ) = 2 * 1 by norm_num]
      refine cayleyStep_eq_of_midpoint (crossMat3_skew eX3) 1 ?_
      rw [Matrix.sub_mulVec, Matrix.add_mulVec, Matrix.one_mulVec, Matrix.one_mulVec,
        Matrix.smul_mulVec, Matrix.smul_mulVec]
      funext i; fin_cases i <;> simp [crossMat3, eX3, eY3, eZ3]
    have hmAB : mAB = -eY3 := by
      dsimp only [mAB, stepY]
      rw [hmA, show (2 : ℝ) = 2 * 1 by norm_num]
      refine cayleyStep_eq_of_midpoint (crossMat3_skew eY3) 1 ?_
      rw [Matrix.sub_mulVec, Matrix.add_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec]
      funext i; fin_cases i <;> simp [crossMat3, eY3]
    have hmB : mB = eX3 := by
      dsimp only [mB, stepY]
      rw [show (2 : ℝ) = 2 * 1 by norm_num]
      refine cayleyStep_eq_of_midpoint (crossMat3_skew eY3) 1 ?_
      rw [Matrix.sub_mulVec, Matrix.add_mulVec, Matrix.one_mulVec, Matrix.one_mulVec,
        Matrix.smul_mulVec, Matrix.smul_mulVec]
      funext i; fin_cases i <;> simp [crossMat3, eX3, eY3, eZ3]
    have hmBA : mBA = eX3 := by
      dsimp only [mBA, stepX]
      rw [hmB, show (2 : ℝ) = 2 * 1 by norm_num]
      refine cayleyStep_eq_of_midpoint (crossMat3_skew eX3) 1 ?_
      rw [Matrix.sub_mulVec, Matrix.add_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec]
      funext i; fin_cases i <;> simp [crossMat3, eX3]
    have heX3_ne : eX3 ≠ 0 := fun h => by have := congrFun h 0; norm_num [eX3] at this
    have heY3_ne : eY3 ≠ 0 := fun h => by have := congrFun h 1; norm_num [eY3] at this
    have huX : unitAxis3 eX3 = eX3 := by simp [unitAxis3, heX3_ne, eX3_unit]
    have huY : unitAxis3 eY3 = eY3 := by simp [unitAxis3, heY3_ne, eY3_unit]
    have hrodA : rodriguesAboutField eX3 (Real.pi / 2) eZ3 = -eY3 := by
      rw [rodriguesAboutField, if_neg heX3_ne, huX, rodrigues3, Real.cos_pi_div_two,
        Real.sin_pi_div_two]
      funext i; fin_cases i <;> simp [cross3, dotProduct, eX3, eY3, eZ3, Fin.sum_univ_succ]
    have hrodAB : rodriguesAboutField eY3 (Real.pi / 2) (-eY3) = -eY3 := by
      rw [rodriguesAboutField, if_neg heY3_ne, huY, rodrigues3, Real.cos_pi_div_two,
        Real.sin_pi_div_two]
      funext i; fin_cases i <;> simp [cross3, dotProduct, eY3, Fin.sum_univ_succ]
    have hrodB : rodriguesAboutField eY3 (Real.pi / 2) eZ3 = eX3 := by
      rw [rodriguesAboutField, if_neg heY3_ne, huY, rodrigues3, Real.cos_pi_div_two,
        Real.sin_pi_div_two]
      funext i; fin_cases i <;> simp [cross3, dotProduct, eX3, eY3, eZ3, Fin.sum_univ_succ]
    have hrodBA : rodriguesAboutField eX3 (Real.pi / 2) eX3 = eX3 := by
      rw [rodriguesAboutField, if_neg heX3_ne, huX, rodrigues3, Real.cos_pi_div_two,
        Real.sin_pi_div_two]
      funext i; fin_cases i <;> simp [cross3, dotProduct, eX3, Fin.sum_univ_succ]
    have hF_eval : ∀ (hv mv : Fin 3 → ℝ) (hm : vecNormSq mv = 1),
        F hv mv hm = dotProduct hv mv := by
      intro hv mv hm
      dsimp only [F]
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_all P singleSiteGraph r ![hv] (fun _ => mv)
        (fun _ => hm) Fin.elim0 (fun e => Fin.elim0 e)]
      simp [sdNetworkFreeCap]
    have hsep : vecNormSq (mAB - mBA) = 2 := by
      rw [hmAB, hmBA]
      norm_num [vecNormSq, dotProduct, eX3, eY3, Fin.sum_univ_succ]
    have hne : mAB ≠ mBA := by
      rw [hmAB, hmBA]
      intro h; have := congrFun h 0; norm_num [eX3, eY3] at this
    have hmA_u : vecNormSq mA = 1 := by rw [hmA]; exact neg_eY3_unit
    have hmAB_u : vecNormSq mAB = 1 := by rw [hmAB]; exact neg_eY3_unit
    have hmB_u : vecNormSq mB = 1 := by rw [hmB]; exact eX3_unit
    have hmBA_u : vecNormSq mBA = 1 := by rw [hmBA]; exact eX3_unit
    refine ⟨hmA, hmAB, hmB, hmBA, by rw [hmA, hrodA], by rw [hmAB, hmA, hrodAB],
      by rw [hmB, hrodB], by rw [hmBA, hmB, hrodBA], hsep, hne,
      hmA_u, hmAB_u, hmB_u, hmBA_u, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [hF_eval, hF_eval, hmA]; norm_num [dotProduct, eX3, eY3, eZ3, Fin.sum_univ_succ]
    · rw [hF_eval, hF_eval, hmAB, hmA]
    · rw [hF_eval, hF_eval, hmB]; norm_num [dotProduct, eX3, eY3, eZ3, Fin.sum_univ_succ]
    · rw [hF_eval, hF_eval, hmBA, hmB]
    · simp only [hF_eval, hmA, hmAB]; norm_num [dotProduct, eX3, eY3, eZ3, Fin.sum_univ_succ]
    · simp only [hF_eval, hmB, hmBA]; norm_num [dotProduct, eX3, eY3, eZ3, Fin.sum_univ_succ]

end EpisodePlaneLiePoisson

/-! ## Section 3 — Coordinate-Free Clifford Bivector Homomorphism & Reversion-Unit Metriplectic Lift -/

section CliffordMetriplecticLift

/-- Lie-algebra embedding `ℬ : so(n) → Cl⁺_{0,n}` defined by
`ℬ(Ω) = -(1/4) ∑_{a,b} Ω_{ab} e_a e_b` under `Q_neg n` (`e_k² = -1`). -/
def skewToBivector {n : ℕ} (Ω : Matrix (Fin n) (Fin n) ℝ) : CliffordAlgebra (Q_neg n) :=
  (-(1 / 4 : ℝ)) • ∑ a : Fin n, ∑ b : Fin n, Ω a b • (cliffGen n a * cliffGen n b)

/-- Closed-form exponential unit-bivector rotor `cos(θ/2) + sin(θ/2) B`. -/
def cliffUnitRotor {V : Type*} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}
    (B : CliffordAlgebra Q) (θ : ℝ) : CliffordAlgebra Q :=
  algebraMap ℝ (CliffordAlgebra Q) (Real.cos (θ / 2)) + Real.sin (θ / 2) • B

/-- Local effective Clifford field `ℋ_i(Ψ) = ∑_j K_{ij} R_{ij} Ψ_j + h_i`. -/
def cliffEffField {V : Type*} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}
    {ι : Type*} [Fintype ι] (K : ι → ι → ℝ) (R : ι → ι → CliffordAlgebra Q)
    (h Ψ : ι → CliffordAlgebra Q) (i : ι) : CliffordAlgebra Q :=
  (∑ j : ι, K i j • (R i j * Ψ j)) + h i

/-- Reversion-odd Lohe torque multivector `𝒯(H, Ψ) = ½ (H Ψ̃ - Ψ H̃)`. -/
def cliffTorque {V : Type*} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}
    (H Ψ : CliffordAlgebra Q) : CliffordAlgebra Q :=
  (1 / 2 : ℝ) • (H * CliffordAlgebra.reverse Ψ - Ψ * CliffordAlgebra.reverse H)

/-- Coordinate-free Clifford metriplectic velocity `½ (γ [A, 𝒯] + α 𝒯) Ψ`. -/
def cliffMetriplecticVel {V : Type*} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}
    (γ α : ℝ) (A H Ψ : CliffordAlgebra Q) : CliffordAlgebra Q :=
  let 𝒯 := cliffTorque H Ψ
  ((1 / 2 : ℝ) • (γ • (A * 𝒯 - 𝒯 * A) + α • 𝒯)) * Ψ

/-- Total Clifford Mother + external field energy
`E_Cl(Ψ) = ½ cliffordMotherEnergy T K R Ψ - ∑_i T.tr0(Ψ̃_i h_i)`. -/
def cliffTotalEnergy {V : Type*} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}
    {ι : Type*} [Fintype ι] (T : CliffordTrace Q) (K : ι → ι → ℝ)
    (R : ι → ι → CliffordAlgebra Q) (h Ψ : ι → CliffordAlgebra Q) : ℝ :=
  (1 / 2 : ℝ) * cliffordMotherEnergy T K R Ψ -
    ∑ i : ι, T.tr0 (CliffordAlgebra.reverse (Ψ i) * h i)

/-- Reversion inner product `⟨X, Y⟩_T := T.tr0 (reverse X * Y)`. -/
def cliffInner {V : Type*} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}
    (T : CliffordTrace Q) (X Y : CliffordAlgebra Q) : ℝ :=
  T.tr0 (CliffordAlgebra.reverse X * Y)

/-- Pseudoscalar `ω₃ = e₀ e₁ e₂` in `Cl_{0,3}` witnessing `⟨ω₃, ω₃⟩_{traceCl03} = -1`. -/
def pseudoscalarCl03 : CliffordAlgebra (Q_neg 3) :=
  cliffGen 3 0 * cliffGen 3 1 * cliffGen 3 2

/-- Faithful `Cl_{0,4} →ₐ[ℝ] Matrix (Fin 2) (Fin 2) ℍ` realization witnessing non-vanishing of
odd grade-3 elements (`e₀ e₁ e₃ ≠ 0`) in `Cl_{0,4}`. -/
def cl04ToMat2Quat : CliffordAlgebra (Q_neg 4) →ₐ[ℝ] Matrix (Fin 2) (Fin 2) ℍ :=
  CliffordAlgebra.lift (Q_neg 4)
    ⟨{ toFun := fun v =>
        let q : ℍ := ⟨v 0, v 1, v 2, v 3⟩
        !![0, q; -star q, 0]
       map_add' := fun v w => by
         apply Matrix.ext; intro i j
         fin_cases i <;> fin_cases j <;> (apply Quaternion.ext <;> simp [add_comm])
       map_smul' := fun r v => by
         apply Matrix.ext; intro i j
         fin_cases i <;> fin_cases j <;> (apply Quaternion.ext <;> simp) },
     fun v => by
       apply Matrix.ext; intro i j
       fin_cases i <;> fin_cases j <;>
         (apply Quaternion.ext <;>
           simp [Q_neg_apply, Fin.sum_univ_four, Matrix.mul_apply, Fin.sum_univ_two,
             Algebra.algebraMap_eq_smul_one, Quaternion.re_mul, Quaternion.imI_mul,
             Quaternion.imJ_mul, Quaternion.imK_mul] <;> ring)⟩

private lemma skewToBivector_reverse {n : ℕ} {Ω : Matrix (Fin n) (Fin n) ℝ} (hΩ : Ωᵀ = -Ω) :
    CliffordAlgebra.reverse (skewToBivector Ω) = -skewToBivector Ω := by
  unfold skewToBivector
  rw [map_smul, map_sum]
  simp_rw [map_sum, map_smul, CliffordAlgebra.reverse.map_mul, reverse_cliffGen]
  rw [Finset.sum_comm, ← smul_neg]
  congr 1
  rw [← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [← Finset.sum_neg_distrib]
  refine Finset.sum_congr rfl fun b _ => ?_
  have hΩba : Ω b a = -Ω a b := by
    have := congr_fun (congr_fun hΩ a) b; simpa using this
  rw [hΩba, neg_smul]

private lemma skewToBivector_mem_even {n : ℕ} (Ω : Matrix (Fin n) (Fin n) ℝ) :
    skewToBivector Ω ∈ CliffordAlgebra.even (Q_neg n) := by
  unfold skewToBivector
  refine Subalgebra.smul_mem _ (Subalgebra.sum_mem _ fun a _ => Subalgebra.sum_mem _ fun b _ =>
    Subalgebra.smul_mem _ ?_ _) _
  change cliffGen n a * cliffGen n b ∈ (CliffordAlgebra.even (Q_neg n)).toSubmodule
  rw [CliffordAlgebra.even_toSubmodule]
  exact CliffordAlgebra.ι_mul_ι_mem_evenOdd_zero (Q_neg n) (basisVec n a) (basisVec n b)

private lemma cliffGen_bivector_comm {n : ℕ} (a b c : Fin n) :
    (cliffGen n a * cliffGen n b) * cliffGen n c - cliffGen n c * (cliffGen n a * cliffGen n b) =
      (if a = c then (2 : ℝ) • cliffGen n b else 0) -
        (if b = c then (2 : ℝ) • cliffGen n a else 0) := by
  by_cases hab : a = b
  · subst hab
    rw [cliffGen_sq]
    by_cases hac : a = c <;> simp [hac]
  · by_cases hac : a = c
    · subst hac
      have hba : cliffGen n b * cliffGen n a = -(cliffGen n a * cliffGen n b) :=
        cliffGen_anticomm (Ne.symm hab)
      have h1 : (cliffGen n a * cliffGen n b) * cliffGen n a = cliffGen n b := by
        calc (cliffGen n a * cliffGen n b) * cliffGen n a
            = cliffGen n a * (cliffGen n b * cliffGen n a) := by rw [mul_assoc]
          _ = cliffGen n a * (-(cliffGen n a * cliffGen n b)) := by rw [hba]
          _ = -((cliffGen n a * cliffGen n a) * cliffGen n b) := by simp [mul_assoc]
          _ = cliffGen n b := by rw [cliffGen_sq]; simp
      have h2 : cliffGen n a * (cliffGen n a * cliffGen n b) = -cliffGen n b := by
        rw [← mul_assoc, cliffGen_sq]; simp
      rw [h1, h2, if_pos rfl, if_neg (Ne.symm hab), sub_zero, sub_neg_eq_add, two_smul]
    · by_cases hbc : b = c
      · subst hbc
        have hba : cliffGen n b * cliffGen n a = -(cliffGen n a * cliffGen n b) :=
          cliffGen_anticomm (Ne.symm hab)
        have h1 : (cliffGen n a * cliffGen n b) * cliffGen n b = -cliffGen n a := by
          rw [mul_assoc, cliffGen_sq]; simp
        have h2 : cliffGen n b * (cliffGen n a * cliffGen n b) = cliffGen n a := by
          calc cliffGen n b * (cliffGen n a * cliffGen n b)
              = (cliffGen n b * cliffGen n a) * cliffGen n b := by rw [← mul_assoc]
            _ = (-(cliffGen n a * cliffGen n b)) * cliffGen n b := by rw [hba]
            _ = -(cliffGen n a * (cliffGen n b * cliffGen n b)) := by simp [mul_assoc]
            _ = cliffGen n a := by rw [cliffGen_sq]; simp
        rw [h1, h2, if_neg hac, if_pos rfl, zero_sub, two_smul]
        abel
      · have hca : cliffGen n c * cliffGen n a = -(cliffGen n a * cliffGen n c) :=
          cliffGen_anticomm (Ne.symm hac)
        have hcb : cliffGen n c * cliffGen n b = -(cliffGen n b * cliffGen n c) :=
          cliffGen_anticomm (Ne.symm hbc)
        have hcomm : cliffGen n c * (cliffGen n a * cliffGen n b) =
            (cliffGen n a * cliffGen n b) * cliffGen n c := by
          calc cliffGen n c * (cliffGen n a * cliffGen n b)
              = (cliffGen n c * cliffGen n a) * cliffGen n b := by rw [← mul_assoc]
            _ = -(cliffGen n a * (cliffGen n c * cliffGen n b)) := by rw [hca]; simp [mul_assoc]
            _ = (cliffGen n a * cliffGen n b) * cliffGen n c := by rw [hcb]; simp [mul_assoc]
        rw [hcomm, sub_self, if_neg hac, if_neg hbc, sub_self]

private lemma skewToBivector_comm_gen {n : ℕ} {Ω : Matrix (Fin n) (Fin n) ℝ} (hΩ : Ωᵀ = -Ω)
    (c : Fin n) :
    skewToBivector Ω * cliffGen n c - cliffGen n c * skewToBivector Ω =
      ∑ a : Fin n, Ω a c • cliffGen n a := by
  unfold skewToBivector
  rw [smul_mul_assoc, mul_smul_comm, ← smul_sub, Finset.sum_mul, Finset.mul_sum,
    ← Finset.sum_sub_distrib]
  have hinner : ∀ a : Fin n,
      (∑ b : Fin n, Ω a b • (cliffGen n a * cliffGen n b)) * cliffGen n c -
        cliffGen n c * ∑ b : Fin n, Ω a b • (cliffGen n a * cliffGen n b) =
      ∑ b : Fin n, Ω a b • ((if a = c then (2 : ℝ) • cliffGen n b else 0) -
        (if b = c then (2 : ℝ) • cliffGen n a else 0)) := by
    intro a
    rw [Finset.sum_mul, Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [smul_mul_assoc, mul_smul_comm, ← smul_sub, cliffGen_bivector_comm]
  simp_rw [hinner, smul_sub, Finset.sum_sub_distrib]
  have h1 : ∑ a : Fin n, ∑ b : Fin n, Ω a b • (if a = c then (2 : ℝ) • cliffGen n b else 0) =
      ∑ b : Fin n, (2 * Ω c b) • cliffGen n b := by
    rw [Finset.sum_eq_single c]
    · refine Finset.sum_congr rfl fun b _ => by rw [if_pos rfl, smul_smul]; ring_nf
    · intro a _ hac; exact Finset.sum_eq_zero fun b _ => by rw [if_neg hac, smul_zero]
    · intro h; exact absurd (Finset.mem_univ c) h
  have h2 : ∑ a : Fin n, ∑ b : Fin n, Ω a b • (if b = c then (2 : ℝ) • cliffGen n a else 0) =
      ∑ a : Fin n, (2 * Ω a c) • cliffGen n a := by
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [Finset.sum_eq_single c]
    · rw [if_pos rfl, smul_smul]; ring_nf
    · intro b _ hbc; rw [if_neg hbc, smul_zero]
    · intro h; exact absurd (Finset.mem_univ c) h
  rw [h1, h2, ← Finset.sum_sub_distrib, Finset.smul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  have hΩca : Ω c a = -Ω a c := by
    have := congr_fun (congr_fun hΩ a) c; simpa using this
  rw [hΩca, ← sub_smul, smul_smul]
  congr 1; ring

private lemma skewToBivector_comm_iota {n : ℕ} {Ω : Matrix (Fin n) (Fin n) ℝ} (hΩ : Ωᵀ = -Ω)
    (v : Fin n → ℝ) :
    skewToBivector Ω * CliffordAlgebra.ι (Q_neg n) v -
      CliffordAlgebra.ι (Q_neg n) v * skewToBivector Ω =
      CliffordAlgebra.ι (Q_neg n) (Ω *ᵥ v) := by
  rw [iota_eq_sum_cliffGen v, iota_eq_sum_cliffGen (Ω *ᵥ v), Finset.mul_sum, Finset.sum_mul,
    ← Finset.sum_sub_distrib]
  have hpt : ∀ c : Fin n,
      skewToBivector Ω * (v c • cliffGen n c) - (v c • cliffGen n c) * skewToBivector Ω =
        ∑ a : Fin n, (Ω a c * v c) • cliffGen n a := by
    intro c
    rw [mul_smul_comm, smul_mul_assoc, ← smul_sub, skewToBivector_comm_gen hΩ c, Finset.smul_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [smul_smul, mul_comm]
  simp_rw [hpt]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [← Finset.sum_smul]
  rfl

private lemma skewToBivector_lie_hom {n : ℕ} {Ω₁ Ω₂ : Matrix (Fin n) (Fin n) ℝ}
    (h₁ : Ω₁ᵀ = -Ω₁) (h₂ : Ω₂ᵀ = -Ω₂) :
    skewToBivector Ω₁ * skewToBivector Ω₂ - skewToBivector Ω₂ * skewToBivector Ω₁ =
      skewToBivector (Ω₁ * Ω₂ - Ω₂ * Ω₁) := by
  set B₁ := skewToBivector Ω₁
  have hcomm_prod : ∀ c d : Fin n,
      B₁ * (cliffGen n c * cliffGen n d) - (cliffGen n c * cliffGen n d) * B₁ =
        (∑ a : Fin n, Ω₁ a c • (cliffGen n a * cliffGen n d)) +
        (∑ b : Fin n, Ω₁ b d • (cliffGen n c * cliffGen n b)) := by
    intro c d
    have hderiv : B₁ * (cliffGen n c * cliffGen n d) - (cliffGen n c * cliffGen n d) * B₁ =
        (B₁ * cliffGen n c - cliffGen n c * B₁) * cliffGen n d +
        cliffGen n c * (B₁ * cliffGen n d - cliffGen n d * B₁) := by noncomm_ring
    rw [hderiv, skewToBivector_comm_gen h₁ c, skewToBivector_comm_gen h₁ d,
      Finset.sum_mul, Finset.mul_sum]
    congr 1
    · refine Finset.sum_congr rfl fun a _ => by rw [smul_mul_assoc]
    · refine Finset.sum_congr rfl fun b _ => by rw [mul_smul_comm]
  change B₁ * skewToBivector Ω₂ - skewToBivector Ω₂ * B₁ = _
  unfold skewToBivector
  rw [mul_smul_comm, smul_mul_assoc, ← smul_sub]
  congr 1
  rw [Finset.mul_sum, Finset.sum_mul, ← Finset.sum_sub_distrib]
  have hstep : ∀ c : Fin n,
      B₁ * (∑ d : Fin n, Ω₂ c d • (cliffGen n c * cliffGen n d)) -
        (∑ d : Fin n, Ω₂ c d • (cliffGen n c * cliffGen n d)) * B₁ =
      (∑ d : Fin n, ∑ a : Fin n, (Ω₁ a c * Ω₂ c d) • (cliffGen n a * cliffGen n d)) +
      (∑ d : Fin n, ∑ b : Fin n, (Ω₂ c d * Ω₁ b d) • (cliffGen n c * cliffGen n b)) := by
    intro c
    rw [Finset.mul_sum, Finset.sum_mul, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun d _ => ?_
    rw [mul_smul_comm, smul_mul_assoc, ← smul_sub, hcomm_prod c d, smul_add,
      Finset.smul_sum, Finset.smul_sum]
    congr 1
    · refine Finset.sum_congr rfl fun a _ => by rw [smul_smul, mul_comm]
    · refine Finset.sum_congr rfl fun b _ => by rw [smul_smul]
  simp_rw [hstep, Finset.sum_add_distrib]
  have hpart1 :
      ∑ c : Fin n, ∑ d : Fin n, ∑ a : Fin n, (Ω₁ a c * Ω₂ c d) • (cliffGen n a * cliffGen n d) =
        ∑ a : Fin n, ∑ d : Fin n, (Ω₁ * Ω₂) a d • (cliffGen n a * cliffGen n d) := by
    calc
      ∑ c : Fin n, ∑ d : Fin n, ∑ a : Fin n, (Ω₁ a c * Ω₂ c d) • (cliffGen n a * cliffGen n d)
          = ∑ c : Fin n, ∑ a : Fin n, ∑ d : Fin n, (Ω₁ a c * Ω₂ c d) • (cliffGen n a * cliffGen n d) :=
            Finset.sum_congr rfl fun _ _ => Finset.sum_comm
      _ = ∑ a : Fin n, ∑ c : Fin n, ∑ d : Fin n, (Ω₁ a c * Ω₂ c d) • (cliffGen n a * cliffGen n d) :=
            Finset.sum_comm
      _ = ∑ a : Fin n, ∑ d : Fin n, ∑ c : Fin n, (Ω₁ a c * Ω₂ c d) • (cliffGen n a * cliffGen n d) :=
            Finset.sum_congr rfl fun _ _ => Finset.sum_comm
      _ = ∑ a : Fin n, ∑ d : Fin n, (Ω₁ * Ω₂) a d • (cliffGen n a * cliffGen n d) := by
            refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun d _ => ?_
            rw [← Finset.sum_smul]; rfl
  have hpart2 :
      ∑ c : Fin n, ∑ d : Fin n, ∑ b : Fin n, (Ω₂ c d * Ω₁ b d) • (cliffGen n c * cliffGen n b) =
        ∑ c : Fin n, ∑ b : Fin n, (-(Ω₂ * Ω₁) c b) • (cliffGen n c * cliffGen n b) := by
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [← Finset.sum_smul]
    congr 1
    simp only [Matrix.mul_apply, ← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun d _ => ?_
    have h1bd : Ω₁ b d = -Ω₁ d b := by
      have := congr_fun (congr_fun h₁ d) b; simpa using this
    rw [h1bd]; ring
  have _ := h₂
  rw [hpart1, hpart2, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun b _ => ?_
  rw [← add_smul, Matrix.sub_apply, sub_eq_add_neg]

private lemma skewToBivector_dim3_match (γ : ℝ) (H : Fin 3 → ℝ) :
    (2 : ℝ) • skewToBivector (γ • crossMat3 H) = γ • quatToCl03 (spinQuat H) := by
  unfold skewToBivector quatToCl03 spinQuat
  simp only [AlgHom.coe_mk, RingHom.coe_mk, MonoidHom.coe_mk, OneHom.coe_mk,
    Fin.sum_univ_three, Matrix.smul_apply, smul_eq_mul, crossMat3, Matrix.of_apply,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons,
    Matrix.tail_cons, map_zero, zero_add, add_zero, mul_zero, zero_smul]
  have h10 : cliffGen 3 1 * cliffGen 3 0 = -bk := by
    unfold bk; exact cliffGen_anticomm (by decide : (1 : Fin 3) ≠ 0)
  have h21 : cliffGen 3 2 * cliffGen 3 1 = -bi := by
    unfold bi; exact cliffGen_anticomm (by decide : (2 : Fin 3) ≠ 1)
  have h02 : cliffGen 3 0 * cliffGen 3 2 = -bj := by
    unfold bj; exact cliffGen_anticomm (by decide : (0 : Fin 3) ≠ 2)
  change (2 : ℝ) • (-(1 / 4 : ℝ)) •
      ((γ * -H 2) • bk + (γ * H 1) • (cliffGen 3 0 * cliffGen 3 2) +
       ((γ * H 2) • (cliffGen 3 1 * cliffGen 3 0) + (γ * -H 0) • bi) +
       ((γ * -H 1) • bj + (γ * H 0) • (cliffGen 3 2 * cliffGen 3 1))) =
    γ • (H 0 • bi + H 1 • bj + H 2 • bk)
  rw [h10, h21, h02]
  module

private lemma cliffUnitRotor_isSpinRotor {V : Type*} [AddCommGroup V] [Module ℝ V]
    {Q : QuadraticForm ℝ V} {B : CliffordAlgebra Q}
    (hrev : CliffordAlgebra.reverse B = -B) (hsq : B * B = -1) (θ : ℝ) :
    IsSpinRotor (cliffUnitRotor B θ) := by
  unfold IsSpinRotor cliffUnitRotor
  rw [map_add, CliffordAlgebra.reverse.commutes, map_smul, hrev]
  simp only [Algebra.algebraMap_eq_smul_one, add_mul, mul_add, smul_mul_smul_comm,
    one_mul, mul_one, neg_mul, hsq, smul_neg, neg_neg]
  have htrig : Real.cos (θ / 2) * Real.cos (θ / 2) + Real.sin (θ / 2) * Real.sin (θ / 2) = 1 := by
    simpa [pow_two] using Real.cos_sq_add_sin_sq (θ / 2)
  have hcomb :
      (Real.cos (θ / 2) * Real.cos (θ / 2)) • (1 : CliffordAlgebra Q) +
        -((Real.sin (θ / 2) * Real.cos (θ / 2)) • B) +
        ((Real.cos (θ / 2) * Real.sin (θ / 2)) • B +
          (Real.sin (θ / 2) * Real.sin (θ / 2)) • (1 : CliffordAlgebra Q)) =
      (Real.cos (θ / 2) * Real.cos (θ / 2) + Real.sin (θ / 2) * Real.sin (θ / 2)) •
        (1 : CliffordAlgebra Q) := by module
  rw [hcomb, htrig, one_smul]

private lemma cliffTorque_reverse {V : Type*} [AddCommGroup V] [Module ℝ V]
    {Q : QuadraticForm ℝ V} (H Ψ : CliffordAlgebra Q) :
    CliffordAlgebra.reverse (cliffTorque H Ψ) = -cliffTorque H Ψ := by
  unfold cliffTorque
  rw [map_smul, map_sub, CliffordAlgebra.reverse.map_mul, CliffordAlgebra.reverse.map_mul,
    CliffordAlgebra.reverse_reverse, CliffordAlgebra.reverse_reverse, ← smul_neg, neg_sub]

private lemma cliffMetriplectic_energy_rate {V : Type*} [AddCommGroup V] [Module ℝ V]
    {Q : QuadraticForm ℝ V} {ι : Type*} [Fintype ι] (T : CliffordTrace Q)
    (K : ι → ι → ℝ) (hK : ∀ i j, K j i = K i j)
    (R : ι → ι → CliffordAlgebra Q) (hR : ∀ i j, R j i = CliffordAlgebra.reverse (R i j))
    (h Ψ A : ι → CliffordAlgebra Q) (γ α : ι → ℝ)
    (hA : ∀ i, CliffordAlgebra.reverse (A i) = -A i) :
    let v : ι → CliffordAlgebra Q := fun i =>
      cliffMetriplecticVel (γ i) (α i) (A i) (cliffEffField K R h Ψ i) (Ψ i)
    HasDerivAt (fun t : ℝ => cliffTotalEnergy T K R h (fun i => Ψ i + t • v i))
      (-(1 / 2 : ℝ) * ∑ i : ι, α i *
        cliffInner T (cliffTorque (cliffEffField K R h Ψ i) (Ψ i))
          (cliffTorque (cliffEffField K R h Ψ i) (Ψ i))) 0 := by
  intro v
  have hd1 := (cliffordMotherEnergy_hasDerivAt_line T K hK R hR Ψ v).const_mul (1 / 2 : ℝ)
  have hd2 : HasDerivAt (fun t : ℝ => ∑ i : ι, T.tr0 (CliffordAlgebra.reverse (Ψ i + t • v i) * h i))
      (∑ i : ι, T.tr0 (CliffordAlgebra.reverse (v i) * h i)) 0 := by
    refine HasDerivAt.fun_sum fun i _ => ?_
    have hlin : (fun t : ℝ => T.tr0 (CliffordAlgebra.reverse (Ψ i + t • v i) * h i)) =
        fun t : ℝ => T.tr0 (CliffordAlgebra.reverse (Ψ i) * h i) +
          t * T.tr0 (CliffordAlgebra.reverse (v i) * h i) := by
      funext t
      rw [map_add, map_smul, add_mul, smul_mul_assoc, map_add, map_smul, smul_eq_mul]
    rw [hlin]
    simpa using ((hasDerivAt_id (0 : ℝ)).mul_const
      (T.tr0 (CliffordAlgebra.reverse (v i) * h i))).const_add
      (T.tr0 (CliffordAlgebra.reverse (Ψ i) * h i))
  have htot := hd1.sub hd2
  refine htot.congr_deriv ?_
  have hsum_field :
      (1 / 2 : ℝ) * (-2 * ∑ i : ι, ∑ j : ι, K i j * cliffordBond T (R i j) (v i) (Ψ j)) -
        ∑ i : ι, T.tr0 (CliffordAlgebra.reverse (v i) * h i) =
      - ∑ i : ι, T.tr0 (CliffordAlgebra.reverse (v i) * cliffEffField K R h Ψ i) := by
    have hper : ∀ i : ι,
        (∑ j : ι, K i j * cliffordBond T (R i j) (v i) (Ψ j)) +
          T.tr0 (CliffordAlgebra.reverse (v i) * h i) =
        T.tr0 (CliffordAlgebra.reverse (v i) * cliffEffField K R h Ψ i) := by
      intro i
      unfold cliffEffField cliffordBond
      rw [mul_add, map_add, Finset.mul_sum, map_sum]
      congr 1
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [mul_smul_comm, map_smul, smul_eq_mul, mul_assoc]
    rw [show (1 / 2 : ℝ) * (-2 * ∑ i : ι, ∑ j : ι, K i j * cliffordBond T (R i j) (v i) (Ψ j)) =
      -(∑ i : ι, ∑ j : ι, K i j * cliffordBond T (R i j) (v i) (Ψ j)) by ring]
    rw [sub_eq_add_neg, ← neg_add, ← Finset.sum_add_distrib]
    congr 1
    exact Finset.sum_congr rfl fun i _ => hper i
  rw [hsum_field]
  have hsite : ∀ i : ι,
      -T.tr0 (CliffordAlgebra.reverse (v i) * cliffEffField K R h Ψ i) =
        -(1 / 2 : ℝ) * (α i *
          cliffInner T (cliffTorque (cliffEffField K R h Ψ i) (Ψ i))
            (cliffTorque (cliffEffField K R h Ψ i) (Ψ i))) := by
    intro i
    set H := cliffEffField K R h Ψ i
    set 𝒯 := cliffTorque H (Ψ i)
    set W : CliffordAlgebra Q := (1 / 2 : ℝ) • (γ i • (A i * 𝒯 - 𝒯 * A i) + α i • 𝒯)
    have h𝒯rev : CliffordAlgebra.reverse 𝒯 = -𝒯 := cliffTorque_reverse H (Ψ i)
    have hWrev : CliffordAlgebra.reverse W = -W := by
      dsimp only [W]
      rw [map_smul, map_add, map_smul, map_smul, map_sub, CliffordAlgebra.reverse.map_mul,
        CliffordAlgebra.reverse.map_mul, hA i, h𝒯rev]
      simp only [neg_mul, mul_neg, neg_neg]
      module
    have hv_rev : CliffordAlgebra.reverse (v i) = -(CliffordAlgebra.reverse (Ψ i) * W) := by
      change CliffordAlgebra.reverse (W * Ψ i) = _
      rw [CliffordAlgebra.reverse.map_mul, hWrev, mul_neg]
    have htr1 : -T.tr0 (CliffordAlgebra.reverse (v i) * H) =
        T.tr0 (W * (H * CliffordAlgebra.reverse (Ψ i))) := by
      rw [hv_rev, neg_mul, map_neg, neg_neg, mul_assoc, T.tr0_mul_comm, ← mul_assoc]
    have htr2 : T.tr0 (W * (H * CliffordAlgebra.reverse (Ψ i))) =
        -T.tr0 (W * (Ψ i * CliffordAlgebra.reverse H)) := by
      rw [← T.tr0_reverse (W * (H * CliffordAlgebra.reverse (Ψ i))),
        CliffordAlgebra.reverse.map_mul, CliffordAlgebra.reverse.map_mul,
        CliffordAlgebra.reverse_reverse, hWrev, mul_neg, map_neg, T.tr0_mul_comm]
    have htrW : -T.tr0 (CliffordAlgebra.reverse (v i) * H) = T.tr0 (W * 𝒯) := by
      have havg : T.tr0 (W * 𝒯) =
          (1 / 2 : ℝ) * (T.tr0 (W * (H * CliffordAlgebra.reverse (Ψ i))) -
            T.tr0 (W * (Ψ i * CliffordAlgebra.reverse H))) := by
        dsimp only [𝒯, cliffTorque]
        rw [mul_smul_comm, map_smul, mul_sub, map_sub, smul_eq_mul]
      linarith [htr1, htr2, havg]
    have hprec0 : T.tr0 ((A i * 𝒯 - 𝒯 * A i) * 𝒯) = 0 := by
      rw [sub_mul, map_sub, T.tr0_mul_comm (𝒯 * A i) 𝒯, mul_assoc (A i),
        ← mul_assoc 𝒯 𝒯 (A i), T.tr0_mul_comm (𝒯 * 𝒯) (A i), sub_self]
    have hinner_eq : T.tr0 (𝒯 * 𝒯) = -cliffInner T 𝒯 𝒯 := by
      unfold cliffInner; rw [h𝒯rev, neg_mul, map_neg, neg_neg]
    rw [htrW]
    dsimp only [W]
    rw [smul_mul_assoc, add_mul, smul_mul_assoc, smul_mul_assoc, map_smul, map_add,
      map_smul, map_smul, hprec0, hinner_eq]
    simp only [smul_eq_mul]
    ring
  rw [← Finset.sum_neg_distrib, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => hsite i

private lemma even_cl02_inner_nonneg {x : CliffordAlgebra (Q_neg 2)}
    (hx : x ∈ CliffordAlgebra.even (Q_neg 2)) :
    0 ≤ cliffInner traceCl02 x x := by
  obtain ⟨z, rfl⟩ := (mem_even_cl02_iff x).mp hx
  unfold cliffInner
  rw [reverse_complexToCl02, ← map_mul, traceCl02_complexToCl02]
  simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]
  nlinarith [sq_nonneg z.re, sq_nonneg z.im]

private lemma even_cl03_inner_nonneg {x : CliffordAlgebra (Q_neg 3)}
    (hx : x ∈ CliffordAlgebra.even (Q_neg 3)) :
    0 ≤ cliffInner traceCl03 x x := by
  obtain ⟨q, rfl⟩ := (mem_even_cl03_iff x).mp hx
  unfold cliffInner
  rw [reverse_quatToCl03, ← map_mul, traceCl03_quatToCl03]
  simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
    Quaternion.imK_star]
  nlinarith [sq_nonneg q.re, sq_nonneg q.imI, sq_nonneg q.imJ, sq_nonneg q.imK]

private lemma pseudoscalarCl03_counterexample :
    CliffordAlgebra.reverse pseudoscalarCl03 = -pseudoscalarCl03 ∧
    cliffInner traceCl03 pseudoscalarCl03 pseudoscalarCl03 = -1 := by
  have h10 : cliffGen 3 1 * cliffGen 3 0 = -(cliffGen 3 0 * cliffGen 3 1) :=
    cliffGen_anticomm (by decide : (1 : Fin 3) ≠ 0)
  have h20 : cliffGen 3 2 * cliffGen 3 0 = -(cliffGen 3 0 * cliffGen 3 2) :=
    cliffGen_anticomm (by decide : (2 : Fin 3) ≠ 0)
  have h21 : cliffGen 3 2 * cliffGen 3 1 = -(cliffGen 3 1 * cliffGen 3 2) :=
    cliffGen_anticomm (by decide : (2 : Fin 3) ≠ 1)
  have hrev : CliffordAlgebra.reverse pseudoscalarCl03 = -pseudoscalarCl03 := by
    unfold pseudoscalarCl03
    rw [CliffordAlgebra.reverse.map_mul, CliffordAlgebra.reverse.map_mul,
      reverse_cliffGen, reverse_cliffGen, reverse_cliffGen]
    calc cliffGen 3 2 * (cliffGen 3 1 * cliffGen 3 0)
        = (cliffGen 3 2 * cliffGen 3 1) * cliffGen 3 0 := by rw [← mul_assoc]
      _ = -(cliffGen 3 1 * (cliffGen 3 2 * cliffGen 3 0)) := by rw [h21]; simp [mul_assoc]
      _ = (cliffGen 3 1 * cliffGen 3 0) * cliffGen 3 2 := by rw [h20]; simp [mul_assoc]
      _ = -(cliffGen 3 0 * cliffGen 3 1 * cliffGen 3 2) := by rw [h10]; simp [mul_assoc]
  have hsq : pseudoscalarCl03 * pseudoscalarCl03 = 1 := by
    unfold pseudoscalarCl03
    calc (cliffGen 3 0 * cliffGen 3 1 * cliffGen 3 2) * (cliffGen 3 0 * cliffGen 3 1 * cliffGen 3 2)
        = cliffGen 3 0 * cliffGen 3 1 * (cliffGen 3 2 * cliffGen 3 0) * cliffGen 3 1 * cliffGen 3 2 := by
            simp [mul_assoc]
      _ = -(cliffGen 3 0 * (cliffGen 3 1 * cliffGen 3 0) * (cliffGen 3 2 * cliffGen 3 1) * cliffGen 3 2) := by
            rw [h20]; simp [mul_assoc]
      _ = (cliffGen 3 0 * cliffGen 3 0) * (cliffGen 3 1 * (cliffGen 3 2 * cliffGen 3 1) * cliffGen 3 2) := by
            rw [h10]; simp [mul_assoc]
      _ = -((cliffGen 3 0 * cliffGen 3 0) * (cliffGen 3 1 * cliffGen 3 1) * (cliffGen 3 2 * cliffGen 3 2)) := by
            rw [h21]; simp [mul_assoc]
      _ = 1 := by rw [cliffGen_sq 3 0, cliffGen_sq 3 1, cliffGen_sq 3 2]; norm_num
  refine ⟨hrev, ?_⟩
  unfold cliffInner
  rw [hrev, neg_mul, hsq, map_neg, traceCl03_one]

private lemma cl04_odd_A_escapes_even :
    let A : CliffordAlgebra (Q_neg 4) := cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 2
    let 𝒯 : CliffordAlgebra (Q_neg 4) := cliffGen 4 2 * cliffGen 4 3
    CliffordAlgebra.reverse A = -A ∧
    CliffordAlgebra.reverse 𝒯 = -𝒯 ∧
    𝒯 ∈ CliffordAlgebra.even (Q_neg 4) ∧
    A * 𝒯 - 𝒯 * A = (-2 : ℝ) • (cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 3) ∧
    A * 𝒯 - 𝒯 * A ∉ CliffordAlgebra.even (Q_neg 4) := by
  intro A 𝒯
  have h10 : cliffGen 4 1 * cliffGen 4 0 = -(cliffGen 4 0 * cliffGen 4 1) :=
    cliffGen_anticomm (by decide : (1 : Fin 4) ≠ 0)
  have h20 : cliffGen 4 2 * cliffGen 4 0 = -(cliffGen 4 0 * cliffGen 4 2) :=
    cliffGen_anticomm (by decide : (2 : Fin 4) ≠ 0)
  have h21 : cliffGen 4 2 * cliffGen 4 1 = -(cliffGen 4 1 * cliffGen 4 2) :=
    cliffGen_anticomm (by decide : (2 : Fin 4) ≠ 1)
  have h30 : cliffGen 4 3 * cliffGen 4 0 = -(cliffGen 4 0 * cliffGen 4 3) :=
    cliffGen_anticomm (by decide : (3 : Fin 4) ≠ 0)
  have h31 : cliffGen 4 3 * cliffGen 4 1 = -(cliffGen 4 1 * cliffGen 4 3) :=
    cliffGen_anticomm (by decide : (3 : Fin 4) ≠ 1)
  have h32 : cliffGen 4 3 * cliffGen 4 2 = -(cliffGen 4 2 * cliffGen 4 3) :=
    cliffGen_anticomm (by decide : (3 : Fin 4) ≠ 2)
  have hArev : CliffordAlgebra.reverse A = -A := by
    dsimp only [A]
    rw [CliffordAlgebra.reverse.map_mul, CliffordAlgebra.reverse.map_mul,
      reverse_cliffGen, reverse_cliffGen, reverse_cliffGen]
    calc cliffGen 4 2 * (cliffGen 4 1 * cliffGen 4 0)
        = (cliffGen 4 2 * cliffGen 4 1) * cliffGen 4 0 := by rw [← mul_assoc]
      _ = -(cliffGen 4 1 * (cliffGen 4 2 * cliffGen 4 0)) := by rw [h21]; simp [mul_assoc]
      _ = (cliffGen 4 1 * cliffGen 4 0) * cliffGen 4 2 := by rw [h20]; simp [mul_assoc]
      _ = -(cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 2) := by rw [h10]; simp [mul_assoc]
  have h𝒯rev : CliffordAlgebra.reverse 𝒯 = -𝒯 := by
    dsimp only [𝒯]
    rw [CliffordAlgebra.reverse.map_mul, reverse_cliffGen, reverse_cliffGen, h32]
  have h𝒯even : 𝒯 ∈ CliffordAlgebra.even (Q_neg 4) := by
    change cliffGen 4 2 * cliffGen 4 3 ∈ (CliffordAlgebra.even (Q_neg 4)).toSubmodule
    rw [CliffordAlgebra.even_toSubmodule]
    exact CliffordAlgebra.ι_mul_ι_mem_evenOdd_zero (Q_neg 4) (basisVec 4 2) (basisVec 4 3)
  have hAT : A * 𝒯 = -(cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 3) := by
    dsimp only [A, 𝒯]
    calc cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 2 * (cliffGen 4 2 * cliffGen 4 3)
        = cliffGen 4 0 * cliffGen 4 1 * (cliffGen 4 2 * cliffGen 4 2) * cliffGen 4 3 := by
            simp [mul_assoc]
      _ = -(cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 3) := by
            rw [cliffGen_sq 4 2]; simp [mul_assoc]
  have hTA : 𝒯 * A = cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 3 := by
    dsimp only [A, 𝒯]
    calc cliffGen 4 2 * cliffGen 4 3 * (cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 2)
        = cliffGen 4 2 * (cliffGen 4 3 * cliffGen 4 0) * cliffGen 4 1 * cliffGen 4 2 := by
            simp [mul_assoc]
      _ = -(cliffGen 4 2 * cliffGen 4 0 * (cliffGen 4 3 * cliffGen 4 1) * cliffGen 4 2) := by
            rw [h30]; simp [mul_assoc]
      _ = (cliffGen 4 2 * cliffGen 4 0) * cliffGen 4 1 * (cliffGen 4 3 * cliffGen 4 2) := by
            rw [h31]; simp [mul_assoc]
      _ = cliffGen 4 0 * (cliffGen 4 2 * cliffGen 4 1) * (cliffGen 4 2 * cliffGen 4 3) := by
            rw [h20, h32]; simp [mul_assoc]
      _ = -(cliffGen 4 0 * cliffGen 4 1 * (cliffGen 4 2 * cliffGen 4 2) * cliffGen 4 3) := by
            rw [h21]; simp [mul_assoc]
      _ = cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 3 := by
            rw [cliffGen_sq 4 2]; simp [mul_assoc]
  have hcomm : A * 𝒯 - 𝒯 * A = (-2 : ℝ) • (cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 3) := by
    rw [hAT, hTA]; module
  have hnot_even : A * 𝒯 - 𝒯 * A ∉ CliffordAlgebra.even (Q_neg 4) := by
    intro hev
    have hinv_fix : CliffordAlgebra.involute (A * 𝒯 - 𝒯 * A) = A * 𝒯 - 𝒯 * A := by
      have h1 : A * 𝒯 - 𝒯 * A ∈ CliffordAlgebra.evenOdd (Q_neg 4) 0 := by
        rwa [← CliffordAlgebra.even_toSubmodule]
      exact CliffordAlgebra.involute_eq_of_mem_even h1
    have hinv_neg : CliffordAlgebra.involute (A * 𝒯 - 𝒯 * A) = -(A * 𝒯 - 𝒯 * A) := by
      rw [hcomm, map_smul, map_mul, map_mul]
      simp only [cliffGen, CliffordAlgebra.involute_ι, neg_mul, mul_neg, neg_neg, smul_neg]
    have hzero : (2 : ℝ) • (A * 𝒯 - 𝒯 * A) = 0 := by
      rw [two_smul]
      calc (A * 𝒯 - 𝒯 * A) + (A * 𝒯 - 𝒯 * A)
          = (A * 𝒯 - 𝒯 * A) + -(A * 𝒯 - 𝒯 * A) := by nth_rw 2 [← hinv_fix]; rw [hinv_neg]
        _ = 0 := add_neg_cancel _
    have hzero' : cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 3 = 0 := by
      rw [hcomm, smul_smul] at hzero
      have h4 : ((-4 : ℝ) • (cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 3)) = 0 := by
        simpa [show (2 : ℝ) * (-2 : ℝ) = -4 by norm_num] using hzero
      have hinv := congrArg (fun z => (-(1 / 4 : ℝ)) • z) h4
      simpa [smul_smul] using hinv
    have hmap := congrArg cl04ToMat2Quat hzero'
    rw [map_mul, map_mul, map_zero] at hmap
    have hg0 : cl04ToMat2Quat (cliffGen 4 0) = !![(0 : ℍ), ⟨1, 0, 0, 0⟩; ⟨-1, 0, 0, 0⟩, 0] := by
      unfold cliffGen cl04ToMat2Quat
      rw [CliffordAlgebra.lift_ι_apply]
      apply Matrix.ext; intro i j; fin_cases i <;> fin_cases j <;> (apply Quaternion.ext <;> simp [basisVec])
    have hg1 : cl04ToMat2Quat (cliffGen 4 1) = !![(0 : ℍ), ⟨0, 1, 0, 0⟩; ⟨0, 1, 0, 0⟩, 0] := by
      unfold cliffGen cl04ToMat2Quat
      rw [CliffordAlgebra.lift_ι_apply]
      apply Matrix.ext; intro i j; fin_cases i <;> fin_cases j <;> (apply Quaternion.ext <;> simp [basisVec])
    have hg3 : cl04ToMat2Quat (cliffGen 4 3) = !![(0 : ℍ), ⟨0, 0, 0, 1⟩; ⟨0, 0, 0, 1⟩, 0] := by
      unfold cliffGen cl04ToMat2Quat
      rw [CliffordAlgebra.lift_ι_apply]
      apply Matrix.ext; intro i j; fin_cases i <;> fin_cases j <;> (apply Quaternion.ext <;> simp [basisVec])
    rw [hg0, hg1, hg3] at hmap
    have hentry := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℍ => (M 0 1).imJ) hmap
    simp [Matrix.mul_apply, Fin.sum_univ_two, Quaternion.re_mul, Quaternion.imI_mul,
      Quaternion.imJ_mul, Quaternion.imK_mul] at hentry
  exact ⟨hArev, h𝒯rev, h𝒯even, hcomm, hnot_even⟩

private lemma cliff_even_closure {V : Type*} [AddCommGroup V] [Module ℝ V]
    {Q : QuadraticForm ℝ V} (γ α : ℝ) {A H Ψ : CliffordAlgebra Q}
    (hA : A ∈ CliffordAlgebra.even Q) (hH : H ∈ CliffordAlgebra.even Q)
    (hΨ : Ψ ∈ CliffordAlgebra.even Q) :
    cliffTorque H Ψ ∈ CliffordAlgebra.even Q ∧
    cliffMetriplecticVel γ α A H Ψ ∈ CliffordAlgebra.even Q := by
  have hrev : ∀ x ∈ CliffordAlgebra.even Q, CliffordAlgebra.reverse x ∈ CliffordAlgebra.even Q := by
    intro x hx
    exact (CliffordAlgebra.reverse_mem_evenOdd_iff (Q := Q) (n := 0) (x := x)).mpr hx
  have hT : cliffTorque H Ψ ∈ CliffordAlgebra.even Q := by
    unfold cliffTorque
    exact Subalgebra.smul_mem _ (sub_mem (mul_mem hH (hrev _ hΨ)) (mul_mem hΨ (hrev _ hH))) _
  refine ⟨hT, ?_⟩
  unfold cliffMetriplecticVel
  exact mul_mem
    (Subalgebra.smul_mem _ (add_mem (Subalgebra.smul_mem _ (sub_mem (mul_mem hA hT) (mul_mem hT hA)) _)
      (Subalgebra.smul_mem _ hT _)) _) hΨ

private lemma cl02_even_rev_odd_is_bivector {X : CliffordAlgebra (Q_neg 2)}
    (hev : X ∈ CliffordAlgebra.even (Q_neg 2)) (hrev : CliffordAlgebra.reverse X = -X) :
    ∃ Ω : Matrix (Fin 2) (Fin 2) ℝ, Ωᵀ = -Ω ∧ X = skewToBivector Ω := by
  obtain ⟨z, rfl⟩ := (mem_even_cl02_iff X).mp hev
  have hre0 : z.re = 0 := by
    have htr := congrArg traceCl02.tr0 hrev
    rw [reverse_complexToCl02, traceCl02_complexToCl02, map_neg, traceCl02_complexToCl02] at htr
    simp only [Complex.star_def, Complex.conj_re] at htr
    linarith
  let Ω : Matrix (Fin 2) (Fin 2) ℝ := !![0, -2 * z.im; 2 * z.im, 0]
  refine ⟨Ω, ?_, ?_⟩
  · ext i j; fin_cases i <;> fin_cases j <;> simp [Ω]
  · have h10 : cliffGen 2 1 * cliffGen 2 0 = -(cliffGen 2 0 * cliffGen 2 1) :=
      cliffGen_anticomm (by decide : (1 : Fin 2) ≠ 0)
    unfold skewToBivector complexToCl02 I_cl02
    simp only [Ω, AlgHom.coe_mk, RingHom.coe_mk, MonoidHom.coe_mk, OneHom.coe_mk,
      Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
      zero_smul, zero_add, add_zero, hre0, map_zero, h10]
    module

private lemma cl03_even_rev_odd_is_bivector {X : CliffordAlgebra (Q_neg 3)}
    (hev : X ∈ CliffordAlgebra.even (Q_neg 3)) (hrev : CliffordAlgebra.reverse X = -X) :
    ∃ Ω : Matrix (Fin 3) (Fin 3) ℝ, Ωᵀ = -Ω ∧ X = skewToBivector Ω := by
  obtain ⟨q, rfl⟩ := (mem_even_cl03_iff X).mp hev
  have hre0 : q.re = 0 := by
    have htr := congrArg traceCl03.tr0 hrev
    rw [reverse_quatToCl03, traceCl03_quatToCl03, map_neg, traceCl03_quatToCl03] at htr
    simp only [Quaternion.re_star] at htr
    linarith
  let H : Fin 3 → ℝ := ![q.imI, q.imJ, q.imK]
  let Ω : Matrix (Fin 3) (Fin 3) ℝ := (2 : ℝ) • crossMat3 H
  refine ⟨Ω, ?_, ?_⟩
  · dsimp only [Ω]; rw [Matrix.transpose_smul, crossMat3_skew, smul_neg]
  · have hq : q = spinQuat H := by
      apply Quaternion.ext <;> simp [H, spinQuat, hre0]
    have hmatch := skewToBivector_dim3_match 2 H
    have h1 : (2 : ℝ) • skewToBivector Ω = (2 : ℝ) • quatToCl03 (spinQuat H) := hmatch
    have h2 := congrArg (fun z => (1 / 2 : ℝ) • z) h1
    simp only [smul_smul] at h2
    rw [hq]
    simpa [show (1 / 2 : ℝ) * 2 = 1 by norm_num] using h2.symm

private lemma cliff_precession_trace_zero {V : Type*} [AddCommGroup V] [Module ℝ V]
    {Q : QuadraticForm ℝ V} (T : CliffordTrace Q) (A X : CliffordAlgebra Q) :
    T.tr0 ((A * X - X * A) * X) = 0 := by
  rw [sub_mul, map_sub, T.tr0_mul_comm (X * A) X, mul_assoc A,
    ← mul_assoc X X A, T.tr0_mul_comm (X * X) A, sub_self]

/-- **Node 5 (`clifford_bivector_homomorphism_and_reversion_unit_metriplectic`, `.mathematics`):**
Coordinate-free Clifford bivector Lie homomorphism and reversion-unit metriplectic lift (§2.4):
1. `ℬ(Ω) = -(1/4) ∑ Ω_{ab} e_a e_b` in `Cl⁺_{0,n}` is reversion-odd, even, acts on vectors by
   `[ℬ(Ω), ι v] = ι (Ω *ᵥ v)`, is an exact Lie-algebra homomorphism `[ℬ(Ω₁), ℬ(Ω₂)] = ℬ([Ω₁, Ω₂])`
   (giving exact arbitrary-`n` grade-2 `spin(n)` closure when `A, 𝒯 ∈ range ℬ`), matches
   `2 • ℬ(γ crossMat3 H) = γ • quatToCl03 (spinQuat H)` at `n = 3`, AND covers EVERY even
   reversion-odd element in `Cl⁺_{0,2}` and `Cl⁺_{0,3}` (automatic grade-2 `Spin` closure).
2. Closed-form unit-bivector exponential rotor `cliffUnitRotor B θ` satisfies `IsSpinRotor`
   identically (`reverse R * R = 1`) on **arbitrary** `(V, Q)`.
3. Coordinate-free reversion-unit metriplectic flow `v_i = ½ (γ_i [A_i, 𝒯_i] + α_i 𝒯_i) Ψ_i` on
   **arbitrary** `(V, Q)` and **arbitrary** `CliffordTrace Q`:
   - linear-order `IsSpinRotor` tangency (`reverse v_i * Ψ_i + reverse Ψ_i * v_i = 0`),
   - positive even-subalgebra closure (`A, H, Ψ ∈ even Q → 𝒯, v ∈ even Q`),
   - exact zero precession cost (`T.tr0 ([A_i, 𝒯_i] 𝒯_i) = 0`),
   - exact energy rate `d/dt|_{t=0} E_Cl(Ψ + t v) = -(1/2) ∑ α_i ⟨𝒯_i, 𝒯_i⟩_T`, and descent `≤ 0`
     under explicit positivity `⟨𝒯_i, 𝒯_i⟩_T ≥ 0`.
4. Positivity discharged unconditionally on `Cl⁺_{0,2}` (`traceCl02`) and `Cl⁺_{0,3}` (`traceCl03`),
   PLUS the explicit `Cl_{0,3}` odd-pseudoscalar sign-flip (`⟨e₀e₁e₂, e₀e₁e₂⟩ = -1`) and `Cl_{0,4}`
   odd-`A` non-even escape (`[e₀e₁e₂, e₂e₃] = -2 e₀e₁e₃ ∉ even (Q_neg 4)`). -/
theorem clifford_bivector_homomorphism_and_reversion_unit_metriplectic :
    ((∀ {n : ℕ} (Ω Ω₁ Ω₂ : Matrix (Fin n) (Fin n) ℝ) (v : Fin n → ℝ) (γ α : ℝ),
      Ωᵀ = -Ω → Ω₁ᵀ = -Ω₁ → Ω₂ᵀ = -Ω₂ →
      CliffordAlgebra.reverse (skewToBivector Ω) = -skewToBivector Ω ∧
      skewToBivector Ω ∈ CliffordAlgebra.even (Q_neg n) ∧
      skewToBivector Ω * CliffordAlgebra.ι (Q_neg n) v -
        CliffordAlgebra.ι (Q_neg n) v * skewToBivector Ω = CliffordAlgebra.ι (Q_neg n) (Ω *ᵥ v) ∧
      skewToBivector Ω₁ * skewToBivector Ω₂ - skewToBivector Ω₂ * skewToBivector Ω₁ =
        skewToBivector (Ω₁ * Ω₂ - Ω₂ * Ω₁) ∧
      (1 / 2 : ℝ) • (γ • (skewToBivector Ω₁ * skewToBivector Ω₂ - skewToBivector Ω₂ * skewToBivector Ω₁) +
          α • skewToBivector Ω₂) =
        skewToBivector ((1 / 2 : ℝ) • (γ • (Ω₁ * Ω₂ - Ω₂ * Ω₁) + α • Ω₂))) ∧
     (∀ (γ : ℝ) (H : Fin 3 → ℝ),
      (2 : ℝ) • skewToBivector (γ • crossMat3 H) = γ • quatToCl03 (spinQuat H)) ∧
     (∀ X ∈ CliffordAlgebra.even (Q_neg 2), CliffordAlgebra.reverse X = -X →
      ∃ Ω : Matrix (Fin 2) (Fin 2) ℝ, Ωᵀ = -Ω ∧ X = skewToBivector Ω) ∧
     (∀ X ∈ CliffordAlgebra.even (Q_neg 3), CliffordAlgebra.reverse X = -X →
      ∃ Ω : Matrix (Fin 3) (Fin 3) ℝ, Ωᵀ = -Ω ∧ X = skewToBivector Ω) ∧
     (∀ {V : Type} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}
      (B : CliffordAlgebra Q) (θ : ℝ),
      CliffordAlgebra.reverse B = -B → B * B = -1 → IsSpinRotor (cliffUnitRotor B θ))) ∧
    ((∀ {V : Type} [AddCommGroup V] [Module ℝ V] {Q : QuadraticForm ℝ V}
      {m : ℕ} (T : CliffordTrace Q)
      (K : Fin m → Fin m → ℝ) (R : Fin m → Fin m → CliffordAlgebra Q)
      (h Ψ A : Fin m → CliffordAlgebra Q) (γ α : Fin m → ℝ),
      (∀ i j, K j i = K i j) → (∀ i j, R j i = CliffordAlgebra.reverse (R i j)) →
      (∀ i, CliffordAlgebra.reverse (A i) = -A i) →
      let v : Fin m → CliffordAlgebra Q := fun i =>
        cliffMetriplecticVel (γ i) (α i) (A i) (cliffEffField K R h Ψ i) (Ψ i)
      (∀ i, CliffordAlgebra.reverse (v i) * Ψ i + CliffordAlgebra.reverse (Ψ i) * v i = 0) ∧
      (∀ i, T.tr0 ((A i * cliffTorque (cliffEffField K R h Ψ i) (Ψ i) -
        cliffTorque (cliffEffField K R h Ψ i) (Ψ i) * A i) *
        cliffTorque (cliffEffField K R h Ψ i) (Ψ i)) = 0) ∧
      ((∀ i, A i ∈ CliffordAlgebra.even Q) →
        (∀ i j, R i j ∈ CliffordAlgebra.even Q) →
        (∀ i, h i ∈ CliffordAlgebra.even Q) →
        (∀ i, Ψ i ∈ CliffordAlgebra.even Q) →
        ∀ i, cliffTorque (cliffEffField K R h Ψ i) (Ψ i) ∈ CliffordAlgebra.even Q ∧
          v i ∈ CliffordAlgebra.even Q) ∧
      HasDerivAt (fun t : ℝ => cliffTotalEnergy T K R h (fun i => Ψ i + t • v i))
        (-(1 / 2 : ℝ) * ∑ i : Fin m, α i *
          cliffInner T (cliffTorque (cliffEffField K R h Ψ i) (Ψ i))
            (cliffTorque (cliffEffField K R h Ψ i) (Ψ i))) 0 ∧
      ((∀ i, 0 ≤ α i) →
        (∀ i, 0 ≤ cliffInner T (cliffTorque (cliffEffField K R h Ψ i) (Ψ i))
          (cliffTorque (cliffEffField K R h Ψ i) (Ψ i))) →
        deriv (fun t : ℝ => cliffTotalEnergy T K R h (fun i => Ψ i + t • v i)) 0 ≤ 0)) ∧
     (∀ x ∈ CliffordAlgebra.even (Q_neg 2), 0 ≤ cliffInner traceCl02 x x) ∧
     (∀ x ∈ CliffordAlgebra.even (Q_neg 3), 0 ≤ cliffInner traceCl03 x x) ∧
     (CliffordAlgebra.reverse pseudoscalarCl03 = -pseudoscalarCl03 ∧
      cliffInner traceCl03 pseudoscalarCl03 pseudoscalarCl03 = -1) ∧
     (let A : CliffordAlgebra (Q_neg 4) := cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 2
      let 𝒯 : CliffordAlgebra (Q_neg 4) := cliffGen 4 2 * cliffGen 4 3
      CliffordAlgebra.reverse A = -A ∧ CliffordAlgebra.reverse 𝒯 = -𝒯 ∧
      𝒯 ∈ CliffordAlgebra.even (Q_neg 4) ∧
      A * 𝒯 - 𝒯 * A = (-2 : ℝ) • (cliffGen 4 0 * cliffGen 4 1 * cliffGen 4 3) ∧
      A * 𝒯 - 𝒯 * A ∉ CliffordAlgebra.even (Q_neg 4))) := by
  refine ⟨⟨?_, skewToBivector_dim3_match, fun X hev hrev => cl02_even_rev_odd_is_bivector hev hrev,
    fun X hev hrev => cl03_even_rev_odd_is_bivector hev hrev,
    fun B θ hr hsq => cliffUnitRotor_isSpinRotor hr hsq θ⟩,
    ⟨?_, fun x hx => even_cl02_inner_nonneg hx, fun x hx => even_cl03_inner_nonneg hx,
      pseudoscalarCl03_counterexample, cl04_odd_A_escapes_even⟩⟩
  · intro n Ω Ω₁ Ω₂ v γ α hΩ h₁ h₂
    have hlin_add : ∀ A B : Matrix (Fin n) (Fin n) ℝ,
        skewToBivector (A + B) = skewToBivector A + skewToBivector B := fun A B => by
      unfold skewToBivector
      rw [← smul_add]
      congr 1
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun b _ => ?_
      simp [add_smul]
    have hlin_smul : ∀ (c : ℝ) (A : Matrix (Fin n) (Fin n) ℝ),
        skewToBivector (c • A) = c • skewToBivector A := fun c A => by
      unfold skewToBivector
      rw [smul_comm]
      congr 1
      rw [Finset.smul_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.smul_sum]
      refine Finset.sum_congr rfl fun b _ => ?_
      simp [smul_smul]
    refine ⟨skewToBivector_reverse hΩ, skewToBivector_mem_even Ω,
      skewToBivector_comm_iota hΩ v, skewToBivector_lie_hom h₁ h₂, ?_⟩
    rw [skewToBivector_lie_hom h₁ h₂, hlin_smul, hlin_add, hlin_smul, hlin_smul]
  · intro V _ _ Q m T K R h Ψ A γ α hK hR hA v
    have htan : ∀ i, CliffordAlgebra.reverse (v i) * Ψ i + CliffordAlgebra.reverse (Ψ i) * v i = 0 := by
      intro i
      set 𝒯 := cliffTorque (cliffEffField K R h Ψ i) (Ψ i)
      set W := (1 / 2 : ℝ) • (γ i • (A i * 𝒯 - 𝒯 * A i) + α i • 𝒯)
      have h𝒯rev : CliffordAlgebra.reverse 𝒯 = -𝒯 := cliffTorque_reverse _ _
      have hWrev : CliffordAlgebra.reverse W = -W := by
        dsimp only [W]
        rw [map_smul, map_add, map_smul, map_smul, map_sub, CliffordAlgebra.reverse.map_mul,
          CliffordAlgebra.reverse.map_mul, hA i, h𝒯rev]
        simp only [neg_mul, mul_neg, neg_neg]
        module
      change CliffordAlgebra.reverse (W * Ψ i) * Ψ i + CliffordAlgebra.reverse (Ψ i) * (W * Ψ i) = 0
      rw [CliffordAlgebra.reverse.map_mul, hWrev, mul_neg, neg_mul, mul_assoc, neg_add_cancel]
    have heven_all :
        (∀ i, A i ∈ CliffordAlgebra.even Q) →
        (∀ i j, R i j ∈ CliffordAlgebra.even Q) →
        (∀ i, h i ∈ CliffordAlgebra.even Q) →
        (∀ i, Ψ i ∈ CliffordAlgebra.even Q) →
        ∀ i, cliffTorque (cliffEffField K R h Ψ i) (Ψ i) ∈ CliffordAlgebra.even Q ∧
          v i ∈ CliffordAlgebra.even Q := by
      intro hAe hRe hhe hΨe i
      have hHi : cliffEffField K R h Ψ i ∈ CliffordAlgebra.even Q := by
        unfold cliffEffField
        exact add_mem (Subalgebra.sum_mem _ fun j _ =>
          Subalgebra.smul_mem _ (mul_mem (hRe i j) (hΨe j)) _) (hhe i)
      exact cliff_even_closure (γ i) (α i) (hAe i) hHi (hΨe i)
    have hderiv := cliffMetriplectic_energy_rate T K hK R hR h Ψ A γ α hA
    refine ⟨htan, fun i => cliff_precession_trace_zero T (A i) _, heven_all, hderiv, ?_⟩
    intro hα hpos
    rw [hderiv.deriv]
    have hsum_nn : 0 ≤ ∑ i : Fin m, α i *
        cliffInner T (cliffTorque (cliffEffField K R h Ψ i) (Ψ i))
          (cliffTorque (cliffEffField K R h Ψ i) (Ψ i)) :=
      Finset.sum_nonneg fun i _ => mul_nonneg (hα i) (hpos i)
    linarith

end CliffordMetriplecticLift

/-! ## Section 4 — `U10` Transport Affine-Projection Gradient Flow, Contraction & Halmos Dilation -/

section TransportGradientAndHalmos

/-- Frobenius inner product `⟨A, B⟩_F = ∑_{i, j} A_{ij} B_{ij}`. -/
def frobInner {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  ∑ i : Fin D, ∑ j : Fin D, A i j * B i j

/-- Self-adjoint orthogonal projector `Π_{f,t}(G) = G - (I - t tᵀ) G (I - f fᵀ)`. -/
def transProj {D : ℕ} (f t : Fin D → ℝ) (G : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  G - (1 - Matrix.vecMulVec t t) * G * (1 - Matrix.vecMulVec f f)

/-- `U10` affine projection target `𝒯_{f,t}(A) = (I - t tᵀ) A (I - f fᵀ) + t fᵀ`. -/
def transTarget {D : ℕ} (f t : Fin D → ℝ) (A : Matrix (Fin D) (Fin D) ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  (1 - Matrix.vecMulVec t t) * A * (1 - Matrix.vecMulVec f f) + Matrix.vecMulVec t f

/-- Mother-bond + quadratic upkeep transport potential `Φ_trans(A; f, t) = ½ ‖A - t fᵀ‖_F²`. -/
def phiTrans {D : ℕ} (f t : Fin D → ℝ) (A : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  (1 / 2 : ℝ) * frobNormSq (A - Matrix.vecMulVec t f)

/-- Residual transport potential `Φ_res(A; f, t) = ½ ‖A - 𝒯_{f,t}(A)‖_F²`. -/
def phiRes {D : ℕ} (f t : Fin D → ℝ) (A : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  (1 / 2 : ℝ) * frobNormSq (A - transTarget f t A)

/-- Exact closed-form continuous exponential transport flow matching `U10` at `s = 1 - e^{-μ τ}`. -/
def transFlow {D : ℕ} (f t : Fin D → ℝ) (μ : ℝ) (A₀ : Matrix (Fin D) (Fin D) ℝ) (τ : ℝ) :
    Matrix (Fin D) (Fin D) ℝ :=
  Real.exp (-(μ * τ)) • A₀ + (1 - Real.exp (-(μ * τ))) • transTarget f t A₀

/-- Constant-`Φ_trans` 2D skew-rotated contraction counterexample `diag(1 - cos θ, sin θ)`. -/
def constPhiTransCurve (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![1 - Real.cos θ, 0; 0, Real.sin θ]

private lemma orthProj_idem {D : ℕ} {u : Fin D → ℝ} (hu : vecNormSq u = 1) :
    (1 - Matrix.vecMulVec u u) * (1 - Matrix.vecMulVec u u) = 1 - Matrix.vecMulVec u u := by
  have hvv : Matrix.vecMulVec u u * Matrix.vecMulVec u u = Matrix.vecMulVec u u := by
    ext i j
    simp only [Matrix.mul_apply, Matrix.vecMulVec, Matrix.of_apply]
    have h1 : ∑ k : Fin D, u i * u k * (u k * u j) = u i * u j * vecNormSq u := by
      unfold vecNormSq dotProduct; rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun k _ => by ring
    rw [h1, hu, mul_one]
  rw [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_sub, Matrix.mul_one, hvv]
  abel

private lemma orthProj_mul_vecMulVec_zero {D : ℕ} {u v : Fin D → ℝ} (hu : vecNormSq u = 1) :
    (1 - Matrix.vecMulVec u u) * Matrix.vecMulVec u v = 0 := by
  rw [Matrix.sub_mul, Matrix.one_mul]
  ext i j
  simp only [Matrix.sub_apply, Matrix.mul_apply, Matrix.vecMulVec, Matrix.of_apply,
    Matrix.zero_apply]
  have h1 : ∑ k : Fin D, u i * u k * (u k * v j) = u i * v j * vecNormSq u := by
    unfold vecNormSq dotProduct; rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => by ring
  rw [h1, hu, mul_one, sub_self]

private lemma vecMulVec_mul_orthProj_zero {D : ℕ} {u v : Fin D → ℝ} (hv : vecNormSq v = 1) :
    Matrix.vecMulVec u v * (1 - Matrix.vecMulVec v v) = 0 := by
  rw [Matrix.mul_sub, Matrix.mul_one]
  ext i j
  simp only [Matrix.sub_apply, Matrix.mul_apply, Matrix.vecMulVec, Matrix.of_apply,
    Matrix.zero_apply]
  have h1 : ∑ k : Fin D, u i * v k * (v k * v j) = u i * v j * vecNormSq v := by
    unfold vecNormSq dotProduct; rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun k _ => by ring
  rw [h1, hv, mul_one, sub_self]

private lemma frobInner_symm_proj {D : ℕ} {P Q : Matrix (Fin D) (Fin D) ℝ}
    (hP : Pᵀ = P) (hQ : Qᵀ = Q) (G₁ G₂ : Matrix (Fin D) (Fin D) ℝ) :
    frobInner (P * G₁ * Q) G₂ = frobInner G₁ (P * G₂ * Q) := by
  have htr : ∀ A B : Matrix (Fin D) (Fin D) ℝ, frobInner A B = Matrix.trace (Aᵀ * B) := by
    intro A B
    unfold frobInner
    simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.transpose_apply]
    rw [Finset.sum_comm]
  rw [htr, htr, Matrix.transpose_mul, Matrix.transpose_mul, hP, hQ, Matrix.mul_assoc,
    Matrix.trace_mul_comm Q]
  simp only [Matrix.mul_assoc]

private lemma frobInner_self_eq_normSq {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) :
    frobInner A A = frobNormSq A := by
  unfold frobInner frobNormSq
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

private lemma phiTrans_mother_identity {D : ℕ} {f t : Fin D → ℝ}
    (hf : vecNormSq f = 1) (ht : vecNormSq t = 1) (A : Matrix (Fin D) (Fin D) ℝ) :
    phiTrans f t A = -dotProduct t (A *ᵥ f) + (1 / 2 : ℝ) * frobNormSq A + 1 / 2 := by
  unfold phiTrans frobNormSq
  have htf : ∑ i : Fin D, ∑ j : Fin D, (t i * f j) ^ 2 = 1 := by
    have h1 : ∑ i : Fin D, ∑ j : Fin D, (t i * f j) ^ 2 = vecNormSq t * vecNormSq f := by
      unfold vecNormSq dotProduct
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    rw [h1, ht, hf, mul_one]
  have hcross : ∑ i : Fin D, ∑ j : Fin D, A i j * (t i * f j) = dotProduct t (A *ᵥ f) := by
    simp only [dotProduct, Matrix.mulVec]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  have hexp : ∑ i : Fin D, ∑ j : Fin D, (A i j - t i * f j) ^ 2 =
      (∑ i : Fin D, ∑ j : Fin D, A i j ^ 2) - 2 * (∑ i : Fin D, ∑ j : Fin D, A i j * (t i * f j)) +
      (∑ i : Fin D, ∑ j : Fin D, (t i * f j) ^ 2) := by
    simp_rw [sub_sq, Finset.sum_add_distrib, Finset.sum_sub_distrib]
    congr 1; congr 1
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  simp only [Matrix.sub_apply, Matrix.vecMulVec, Matrix.of_apply]
  rw [hexp, hcross, htf]
  ring

private lemma transProj_props {D : ℕ} {f t : Fin D → ℝ}
    (hf : vecNormSq f = 1) (ht : vecNormSq t = 1) :
    (∀ G, transProj f t (transProj f t G) = transProj f t G) ∧
    (∀ G₁ G₂, frobInner (transProj f t G₁) G₂ = frobInner G₁ (transProj f t G₂)) ∧
    (∀ G, 0 ≤ frobInner G (transProj f t G)) ∧
    (∀ A, -transProj f t (A - Matrix.vecMulVec t f) = transTarget f t A - A) := by
  set Pt := 1 - Matrix.vecMulVec t t
  set Pf := 1 - Matrix.vecMulVec f f
  have hPt_id : Pt * Pt = Pt := orthProj_idem ht
  have hPf_id : Pf * Pf = Pf := orthProj_idem hf
  have hPt_sym : Ptᵀ = Pt := by
    dsimp only [Pt]; rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_vecMulVec]
  have hPf_sym : Pfᵀ = Pf := by
    dsimp only [Pf]; rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_vecMulVec]
  have hidem_gen : ∀ (P Q G : Matrix (Fin D) (Fin D) ℝ),
      P * P = P → Q * Q = Q → G - P * G * Q - P * (G - P * G * Q) * Q = G - P * G * Q := by
    intro P Q G hP hQ
    have hnest : P * (P * G * Q) * Q = P * G * Q := by
      calc P * (P * G * Q) * Q = (P * P) * G * (Q * Q) := by simp only [Matrix.mul_assoc]
        _ = P * G * Q := by rw [hP, hQ]
    rw [Matrix.mul_sub, Matrix.sub_mul, hnest]; abel
  have hidem : ∀ G, transProj f t (transProj f t G) = transProj f t G :=
    fun G => hidem_gen Pt Pf G hPt_id hPf_id
  have hsym : ∀ G₁ G₂, frobInner (transProj f t G₁) G₂ = frobInner G₁ (transProj f t G₂) := by
    intro G₁ G₂; unfold transProj
    have hsub1 : frobInner (G₁ - Pt * G₁ * Pf) G₂ = frobInner G₁ G₂ - frobInner (Pt * G₁ * Pf) G₂ := by
      unfold frobInner
      simp only [Matrix.sub_apply, sub_mul, Finset.sum_sub_distrib]
    have hsub2 : frobInner G₁ (G₂ - Pt * G₂ * Pf) = frobInner G₁ G₂ - frobInner G₁ (Pt * G₂ * Pf) := by
      unfold frobInner
      simp only [Matrix.sub_apply, mul_sub, Finset.sum_sub_distrib]
    rw [hsub1, hsub2, frobInner_symm_proj hPt_sym hPf_sym]
  have hpsd : ∀ G, 0 ≤ frobInner G (transProj f t G) := by
    intro G
    rw [← hidem G, ← hsym G (transProj f t G), frobInner_self_eq_normSq]
    unfold frobNormSq
    exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _
  have hgrad_gen : ∀ (P Q A B : Matrix (Fin D) (Fin D) ℝ),
      P * B = 0 → -(A - B - P * (A - B) * Q) = P * A * Q + B - A := by
    intro P Q A B hPB
    rw [Matrix.mul_sub, hPB, sub_zero]; abel
  have hgrad : ∀ A, -transProj f t (A - Matrix.vecMulVec t f) = transTarget f t A - A :=
    fun A => hgrad_gen Pt Pf A (Matrix.vecMulVec t f) (orthProj_mul_vecMulVec_zero ht)
  exact ⟨hidem, hsym, hpsd, hgrad⟩

private lemma transTarget_idem {D : ℕ} {f t : Fin D → ℝ}
    (hf : vecNormSq f = 1) (ht : vecNormSq t = 1) (A : Matrix (Fin D) (Fin D) ℝ) :
    transTarget f t (transTarget f t A) = transTarget f t A := by
  set Pt := (1 : Matrix (Fin D) (Fin D) ℝ) - Matrix.vecMulVec t t
  set Pf := (1 : Matrix (Fin D) (Fin D) ℝ) - Matrix.vecMulVec f f
  have hPt_id : Pt * Pt = Pt := orthProj_idem ht
  have hPf_id : Pf * Pf = Pf := orthProj_idem hf
  have hPtf : Pt * Matrix.vecMulVec t f = 0 := orthProj_mul_vecMulVec_zero ht
  unfold transTarget
  change Pt * (Pt * A * Pf + Matrix.vecMulVec t f) * Pf + Matrix.vecMulVec t f =
    Pt * A * Pf + Matrix.vecMulVec t f
  have hnest : Pt * (Pt * A * Pf) * Pf = Pt * A * Pf := by
    calc Pt * (Pt * A * Pf) * Pf
        = (Pt * Pt) * A * (Pf * Pf) := by simp only [Matrix.mul_assoc]
      _ = Pt * A * Pf := by rw [hPt_id, hPf_id]
  rw [Matrix.mul_add, hPtf, add_zero, hnest]

private lemma phiRes_hasDerivAt_line {D : ℕ} {f t : Fin D → ℝ}
    (hf : vecNormSq f = 1) (ht : vecNormSq t = 1) (A H : Matrix (Fin D) (Fin D) ℝ) :
    HasDerivAt (fun ε : ℝ => phiRes f t (A + ε • H))
      (frobInner (A - transTarget f t A) H) 0 := by
  have hdiff : ∀ ε : ℝ, (A + ε • H) - transTarget f t (A + ε • H) =
      (A - transTarget f t A) + ε • transProj f t H := by
    intro ε; unfold transTarget transProj
    rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul]
    module
  have hpoly : ∀ ε : ℝ, phiRes f t (A + ε • H) =
      phiRes f t A + ε * frobInner (A - transTarget f t A) (transProj f t H) +
        ε ^ 2 * ((1 / 2 : ℝ) * frobNormSq (transProj f t H)) := by
    intro ε
    unfold phiRes
    rw [hdiff ε]
    unfold frobNormSq frobInner
    have hpt : ∀ i j : Fin D,
        ((A - transTarget f t A) i j + ε * transProj f t H i j) ^ 2 =
          (A - transTarget f t A) i j ^ 2 +
            2 * (ε * ((A - transTarget f t A) i j * transProj f t H i j)) +
            ε ^ 2 * (transProj f t H i j) ^ 2 := fun i j => by ring
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    simp_rw [hpt, Finset.sum_add_distrib, ← Finset.mul_sum]
    ring
  have hinner_eq : frobInner (A - transTarget f t A) (transProj f t H) =
      frobInner (A - transTarget f t A) H := by
    rw [← (transProj_props hf ht).2.1]
    have hfix : transProj f t (A - transTarget f t A) = A - transTarget f t A := by
      have h1 : A - transTarget f t A = transProj f t (A - Matrix.vecMulVec t f) := by
        have := (transProj_props hf ht).2.2.2 A
        calc A - transTarget f t A = -(transTarget f t A - A) := by abel
          _ = -(-transProj f t (A - Matrix.vecMulVec t f)) := by rw [← this]
          _ = transProj f t (A - Matrix.vecMulVec t f) := neg_neg _
      rw [h1, (transProj_props hf ht).1]
    rw [hfix]
  have hfun : (fun ε : ℝ => phiRes f t (A + ε • H)) =
      fun ε : ℝ => phiRes f t A + ε * frobInner (A - transTarget f t A) H +
        ε ^ 2 * ((1 / 2 : ℝ) * frobNormSq (transProj f t H)) := by
    funext ε; rw [hpoly ε, hinner_eq]
  rw [hfun]
  have hd := (((hasDerivAt_id (0 : ℝ)).mul_const (frobInner (A - transTarget f t A) H)).const_add
    (phiRes f t A)).add ((hasDerivAt_pow 2 (0 : ℝ)).mul_const ((1 / 2 : ℝ) * frobNormSq (transProj f t H)))
  refine hd.congr_deriv ?_; simp

private lemma transTarget_contraction {D : ℕ} {f t : Fin D → ℝ}
    (hf : vecNormSq f = 1) (ht : vecNormSq t = 1) {A : Matrix (Fin D) (Fin D) ℝ}
    (hA : ∀ y : Fin D → ℝ, vecNormSq (A *ᵥ y) ≤ vecNormSq y) (y : Fin D → ℝ) :
    vecNormSq (transTarget f t A *ᵥ y) ≤ vecNormSq y := by
  let yperp : Fin D → ℝ := (1 - Matrix.vecMulVec f f) *ᵥ y
  have hy_split : y = dotProduct f y • f + yperp := by
    dsimp only [yperp]
    rw [Matrix.sub_mulVec, Matrix.one_mulVec]
    funext i
    simp only [Matrix.mulVec, Matrix.vecMulVec, Matrix.of_apply, dotProduct, Pi.add_apply,
      Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
    have h1 : ∑ j : Fin D, f i * f j * y j = f i * ∑ j : Fin D, f j * y j := by
      rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun j _ => by ring
    rw [h1]; ring
  have hyperp_orth : dotProduct f yperp = 0 := by
    dsimp only [yperp]
    rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.transpose_sub,
      Matrix.transpose_one, Matrix.transpose_vecMulVec]
    have hf0 : (1 - Matrix.vecMulVec f f) *ᵥ f = 0 := by
      rw [Matrix.sub_mulVec, Matrix.one_mulVec]
      funext i
      simp only [Matrix.mulVec, Matrix.vecMulVec, Matrix.of_apply, dotProduct, Pi.sub_apply,
        Pi.zero_apply]
      have h1 : ∑ j : Fin D, f i * f j * f j = f i * vecNormSq f := by
        unfold vecNormSq dotProduct; rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [h1, hf, mul_one, sub_self]
    rw [hf0, zero_dotProduct]
  have hy_pyth : vecNormSq y = (dotProduct f y) ^ 2 + vecNormSq yperp := by
    conv_lhs => rw [hy_split]
    unfold vecNormSq
    rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
      smul_dotProduct, dotProduct_smul, dotProduct_comm yperp f, hyperp_orth]
    simp only [smul_eq_mul, mul_zero, add_zero, zero_add]
    have hff : dotProduct f f = 1 := hf
    rw [hff]; ring
  let z : Fin D → ℝ := (1 - Matrix.vecMulVec t t) *ᵥ (A *ᵥ yperp)
  have hz_orth : dotProduct t z = 0 := by
    dsimp only [z]
    rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.transpose_sub,
      Matrix.transpose_one, Matrix.transpose_vecMulVec]
    have ht0 : (1 - Matrix.vecMulVec t t) *ᵥ t = 0 := by
      rw [Matrix.sub_mulVec, Matrix.one_mulVec]
      funext i
      simp only [Matrix.mulVec, Matrix.vecMulVec, Matrix.of_apply, dotProduct, Pi.sub_apply,
        Pi.zero_apply]
      have h1 : ∑ j : Fin D, t i * t j * t j = t i * vecNormSq t := by
        unfold vecNormSq dotProduct; rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => by ring
      rw [h1, ht, mul_one, sub_self]
    rw [ht0, zero_dotProduct]
  have hTy : transTarget f t A *ᵥ y = z + dotProduct f y • t := by
    unfold transTarget
    rw [Matrix.add_mulVec, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
    congr 1
    funext i
    simp only [Matrix.mulVec, Matrix.vecMulVec, Matrix.of_apply, dotProduct, Pi.smul_apply,
      smul_eq_mul]
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun j _ => by ring
  have hTy_norm : vecNormSq (transTarget f t A *ᵥ y) = vecNormSq z + (dotProduct f y) ^ 2 := by
    rw [hTy]
    unfold vecNormSq
    rw [add_dotProduct, dotProduct_add, dotProduct_add, dotProduct_smul, smul_dotProduct,
      dotProduct_smul, smul_dotProduct, dotProduct_comm z t, hz_orth]
    simp only [smul_eq_mul, mul_zero, add_zero, zero_add]
    have htt : dotProduct t t = 1 := ht
    rw [htt]; ring
  have hz_le : vecNormSq z ≤ vecNormSq (A *ᵥ yperp) := by
    have hproj_split : ∀ (u v : Fin D → ℝ), v = dotProduct u v • u + (1 - Matrix.vecMulVec u u) *ᵥ v := by
      intro u v
      rw [Matrix.sub_mulVec, Matrix.one_mulVec]
      funext i
      simp only [Matrix.mulVec, Matrix.vecMulVec, Matrix.of_apply, dotProduct, Pi.add_apply,
        Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      have h1 : ∑ j : Fin D, u i * u j * v j = u i * ∑ j : Fin D, u j * v j := by
        rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun j _ => by ring
      rw [h1]; ring
    set w := A *ᵥ yperp
    have hsplit : w = dotProduct t w • t + z := hproj_split t w
    have hw_pyth : vecNormSq w = (dotProduct t w) ^ 2 + vecNormSq z := by
      conv_lhs => rw [hsplit]
      unfold vecNormSq
      rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
        smul_dotProduct, dotProduct_smul, dotProduct_comm z t, hz_orth]
      simp only [smul_eq_mul, mul_zero, add_zero, zero_add]
      have htt : dotProduct t t = 1 := ht
      rw [htt]; ring
    nlinarith [sq_nonneg (dotProduct t w), hw_pyth]
  linarith [hA yperp, hz_le, hTy_norm, hy_pyth]

private lemma convex_combo_contraction {D : ℕ} {A B : Matrix (Fin D) (Fin D) ℝ}
    (hA : ∀ y, vecNormSq (A *ᵥ y) ≤ vecNormSq y)
    (hB : ∀ y, vecNormSq (B *ᵥ y) ≤ vecNormSq y)
    {s : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (y : Fin D → ℝ) :
    vecNormSq (((1 - s) • A + s • B) *ᵥ y) ≤ vecNormSq y := by
  rw [Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.smul_mulVec]
  set u := A *ᵥ y
  set v := B *ᵥ y
  have hcs : dotProduct u v ≤ Real.sqrt (vecNormSq u * vecNormSq v) := by
    have hsq : (dotProduct u v) ^ 2 ≤ vecNormSq u * vecNormSq v := by
      unfold vecNormSq dotProduct
      simpa only [sq] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ u v
    have h1 := Real.sqrt_le_sqrt hsq
    rw [Real.sqrt_sq_eq_abs] at h1
    exact le_trans (le_abs_self _) h1
  have hprod : Real.sqrt (vecNormSq u * vecNormSq v) ≤ vecNormSq y := by
    have hnn : 0 ≤ vecNormSq y := by
      unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun i _ => mul_self_nonneg _
    have hle : vecNormSq u * vecNormSq v ≤ vecNormSq y * vecNormSq y :=
      mul_le_mul (hA y) (hB y)
        (by unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun i _ => mul_self_nonneg _) hnn
    calc Real.sqrt (vecNormSq u * vecNormSq v)
        ≤ Real.sqrt (vecNormSq y * vecNormSq y) := Real.sqrt_le_sqrt hle
      _ = vecNormSq y := Real.sqrt_mul_self hnn
  have hexp : vecNormSq ((1 - s) • u + s • v) =
      (1 - s) ^ 2 * vecNormSq u + 2 * (1 - s) * s * dotProduct u v + s ^ 2 * vecNormSq v := by
    unfold vecNormSq
    rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul, smul_dotProduct,
      dotProduct_smul, dotProduct_comm v u]
    simp only [smul_eq_mul]; ring
  rw [hexp]
  have hmix : 2 * (1 - s) * s * dotProduct u v ≤ 2 * (1 - s) * s * vecNormSq y :=
    mul_le_mul_of_nonneg_left (le_trans hcs hprod) (mul_nonneg (mul_nonneg (by norm_num) (by linarith)) hs0)
  nlinarith [hA y, hB y, sq_nonneg (1 - s), sq_nonneg s, hmix]

private lemma halmos_dilation_exists {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ)
    (hA : ∀ y : Fin D → ℝ, vecNormSq (A *ᵥ y) ≤ vecNormSq y) :
    ∃ (DL DR : Matrix (Fin D) (Fin D) ℝ),
      DLᵀ = DL ∧ DRᵀ = DR ∧
      (∀ x, 0 ≤ dotProduct x (DL *ᵥ x)) ∧
      (∀ x, 0 ≤ dotProduct x (DR *ᵥ x)) ∧
      DL * DL = 1 - A * Aᵀ ∧
      DR * DR = 1 - Aᵀ * A ∧
      Aᵀ * DL = DR * Aᵀ ∧
      let U : Matrix (Fin D ⊕ Fin D) (Fin D ⊕ Fin D) ℝ := Matrix.fromBlocks A DL (-DR) Aᵀ
      Uᵀ * U = 1 ∧ U * Uᵀ = 1 := by
  obtain ⟨r, _, ⟨svd⟩⟩ := (jordanWielandt_coherenceCapital_half_recovers_balanced_factors A).1
  have hσ_le : ∀ k : Fin r, svd.σ k ≤ 1 := by
    intro k
    let vk : Fin D → ℝ := fun i => svd.V i k
    have hvk_norm : vecNormSq vk = 1 := by
      have h1 := congr_fun (congr_fun svd.V_orth k) k
      simpa [vk, vecNormSq, dotProduct, Matrix.mul_apply, Matrix.transpose_apply] using h1
    have hAvk : A *ᵥ vk = svd.σ k • fun i => svd.U i k := by
      conv_lhs => rw [← svd.decomp]
      have hVtk : svd.Vᵀ *ᵥ vk = Pi.single k 1 := by
        funext j
        have h1 := congr_fun (congr_fun svd.V_orth j) k
        simpa [vk, Matrix.mulVec, dotProduct, Matrix.mul_apply, Matrix.transpose_apply,
          Matrix.one_apply, Pi.single_apply, eq_comm] using h1
      rw [← Matrix.mulVec_mulVec, hVtk, ← Matrix.mulVec_mulVec]
      funext i
      simp only [Matrix.mulVec, dotProduct, Matrix.diagonal_apply, Pi.single_apply, Pi.smul_apply,
        smul_eq_mul]
      rw [Finset.sum_eq_single k]
      · simp [mul_comm]
      · intro j _ hjk; simp [hjk]
      · intro h; exact absurd (Finset.mem_univ k) h
    have huk_norm : vecNormSq (fun i => svd.U i k) = 1 := by
      have h1 := congr_fun (congr_fun svd.U_orth k) k
      simpa [vecNormSq, dotProduct, Matrix.mul_apply, Matrix.transpose_apply] using h1
    have hle := hA vk
    rw [hAvk, hvk_norm] at hle
    have hnorm_smul : vecNormSq (svd.σ k • fun i => svd.U i k) = (svd.σ k) ^ 2 := by
      unfold vecNormSq dotProduct
      simp only [Pi.smul_apply, smul_eq_mul]
      have h1 : ∑ i : Fin D, svd.σ k * svd.U i k * (svd.σ k * svd.U i k) =
          (svd.σ k) ^ 2 * vecNormSq (fun i => svd.U i k) := by
        unfold vecNormSq dotProduct; rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => by ring
      rw [h1, huk_norm, mul_one]
    rw [hnorm_smul] at hle
    nlinarith [svd.σ_pos k]
  let c : Fin r → ℝ := fun k => Real.sqrt (1 - (svd.σ k) ^ 2)
  have hc_nn : ∀ k, 0 ≤ c k := fun k => Real.sqrt_nonneg _
  have hc_sq : ∀ k, c k * c k = 1 - (svd.σ k) ^ 2 := fun k => by
    have hnn : 0 ≤ 1 - (svd.σ k) ^ 2 := by nlinarith [svd.σ_pos k, hσ_le k]
    exact Real.mul_self_sqrt hnn
  let DL : Matrix (Fin D) (Fin D) ℝ :=
    1 - svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ
  let DR : Matrix (Fin D) (Fin D) ℝ :=
    1 - svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ
  have hDL_sym : DLᵀ = DL := by
    dsimp only [DL]
    rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_mul, Matrix.transpose_mul,
      Matrix.transpose_transpose, Matrix.diagonal_transpose, Matrix.mul_assoc]
  have hDR_sym : DRᵀ = DR := by
    dsimp only [DR]
    rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_mul, Matrix.transpose_mul,
      Matrix.transpose_transpose, Matrix.diagonal_transpose, Matrix.mul_assoc]
  have hUU_psd : ∀ (W : Matrix (Fin D) (Fin r) ℝ), Wᵀ * W = 1 →
      ∀ x : Fin D → ℝ,
        0 ≤ dotProduct x ((1 - W * Matrix.diagonal (fun k => 1 - c k) * Wᵀ) *ᵥ x) := by
    intro W hW x
    have hP : (1 - W * Wᵀ) * (1 - W * Wᵀ) = 1 - W * Wᵀ := by
      rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one,
        Matrix.mul_assoc W Wᵀ (W * Wᵀ), ← Matrix.mul_assoc Wᵀ W, hW, Matrix.one_mul,
        Matrix.one_mul]
      abel
    have hPsym : (1 - W * Wᵀ)ᵀ = 1 - W * Wᵀ := by
      rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.transpose_mul, Matrix.transpose_transpose]
    have hdecomp : 1 - W * Matrix.diagonal (fun k => 1 - c k) * Wᵀ =
        (1 - W * Wᵀ) + W * Matrix.diagonal c * Wᵀ := by
      have hd : Matrix.diagonal (fun k => 1 - c k) = 1 - Matrix.diagonal c := by
        ext i j; by_cases hij : i = j <;> simp [hij]
      rw [hd, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one]; abel
    rw [hdecomp, Matrix.add_mulVec, dotProduct_add]
    have h1 : 0 ≤ dotProduct x ((1 - W * Wᵀ) *ᵥ x) := by
      rw [← hP, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, hPsym]
      unfold dotProduct; exact Finset.sum_nonneg fun i _ => mul_self_nonneg _
    have h2 : 0 ≤ dotProduct x ((W * Matrix.diagonal c * Wᵀ) *ᵥ x) := by
      rw [Matrix.mul_assoc, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec,
        ← Matrix.mulVec_transpose, ← Matrix.mulVec_mulVec]
      set y := Wᵀ *ᵥ x
      have hy : dotProduct y (Matrix.diagonal c *ᵥ y) = ∑ k : Fin r, c k * (y k * y k) := by
        simp only [dotProduct, Matrix.mulVec_diagonal]
        refine Finset.sum_congr rfl fun k _ => by ring
      rw [hy]
      exact Finset.sum_nonneg fun k _ => mul_nonneg (hc_nn k) (mul_self_nonneg _)
    linarith
  have hDL_sq : DL * DL = 1 - A * Aᵀ := by
    have hAAt : A * Aᵀ = svd.U * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Uᵀ := by
      conv_lhs => rw [← svd.decomp]
      rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose,
        Matrix.diagonal_transpose]
      calc
        svd.U * Matrix.diagonal svd.σ * svd.Vᵀ * (svd.V * (Matrix.diagonal svd.σ * svd.Uᵀ))
            = svd.U * Matrix.diagonal svd.σ * (svd.Vᵀ * svd.V) * Matrix.diagonal svd.σ * svd.Uᵀ := by
                simp only [Matrix.mul_assoc]
        _ = svd.U * (Matrix.diagonal svd.σ * Matrix.diagonal svd.σ) * svd.Uᵀ := by
                rw [svd.V_orth, Matrix.mul_one]; simp only [Matrix.mul_assoc]
        _ = svd.U * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Uᵀ := by
                rw [Matrix.diagonal_mul_diagonal]
                congr 3; ext k; ring
    dsimp only [DL]
    rw [hAAt, Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, Matrix.one_mul, Matrix.one_mul,
      Matrix.mul_one]
    have hsqterm :
        (svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ) *
          (svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ) =
        svd.U * Matrix.diagonal (fun k => (1 - c k) * (1 - c k)) * svd.Uᵀ := by
      calc
        _ = svd.U * Matrix.diagonal (fun k => 1 - c k) * (svd.Uᵀ * svd.U) *
              Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ := by simp only [Matrix.mul_assoc]
        _ = svd.U * (Matrix.diagonal (fun k => 1 - c k) * Matrix.diagonal (fun k => 1 - c k)) * svd.Uᵀ := by
              rw [svd.U_orth, Matrix.mul_one]; simp only [Matrix.mul_assoc]
        _ = _ := by rw [Matrix.diagonal_mul_diagonal]
    rw [hsqterm]
    have hcomb :
        svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ +
          svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ -
          svd.U * Matrix.diagonal (fun k => (1 - c k) * (1 - c k)) * svd.Uᵀ =
        svd.U * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Uᵀ := by
      rw [← Matrix.add_mul, ← Matrix.mul_add, ← Matrix.sub_mul, ← Matrix.mul_sub]
      congr 2
      ext i j
      by_cases hij : i = j
      · subst hij
        simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.diagonal_apply_eq]
        linarith [hc_sq i]
      · simp [hij]
    calc
      1 - svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ -
        (svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ -
          svd.U * Matrix.diagonal (fun k => (1 - c k) * (1 - c k)) * svd.Uᵀ)
          = 1 - (svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ +
              svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ -
              svd.U * Matrix.diagonal (fun k => (1 - c k) * (1 - c k)) * svd.Uᵀ) := by abel
      _ = 1 - svd.U * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Uᵀ := by rw [hcomb]
  have hDR_sq : DR * DR = 1 - Aᵀ * A := by
    have hAtA : Aᵀ * A = svd.V * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Vᵀ := by
      conv_lhs => rw [← svd.decomp]
      rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose,
        Matrix.diagonal_transpose]
      calc
        svd.V * (Matrix.diagonal svd.σ * svd.Uᵀ) * (svd.U * Matrix.diagonal svd.σ * svd.Vᵀ)
            = svd.V * Matrix.diagonal svd.σ * (svd.Uᵀ * svd.U) * Matrix.diagonal svd.σ * svd.Vᵀ := by
                simp only [Matrix.mul_assoc]
        _ = svd.V * (Matrix.diagonal svd.σ * Matrix.diagonal svd.σ) * svd.Vᵀ := by
                rw [svd.U_orth, Matrix.mul_one]; simp only [Matrix.mul_assoc]
        _ = svd.V * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Vᵀ := by
                rw [Matrix.diagonal_mul_diagonal]
                congr 3; ext k; ring
    dsimp only [DR]
    rw [hAtA, Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, Matrix.one_mul, Matrix.one_mul,
      Matrix.mul_one]
    have hsqterm :
        (svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ) *
          (svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ) =
        svd.V * Matrix.diagonal (fun k => (1 - c k) * (1 - c k)) * svd.Vᵀ := by
      calc
        _ = svd.V * Matrix.diagonal (fun k => 1 - c k) * (svd.Vᵀ * svd.V) *
              Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ := by simp only [Matrix.mul_assoc]
        _ = svd.V * (Matrix.diagonal (fun k => 1 - c k) * Matrix.diagonal (fun k => 1 - c k)) * svd.Vᵀ := by
              rw [svd.V_orth, Matrix.mul_one]; simp only [Matrix.mul_assoc]
        _ = _ := by rw [Matrix.diagonal_mul_diagonal]
    rw [hsqterm]
    have hcomb :
        svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ +
          svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ -
          svd.V * Matrix.diagonal (fun k => (1 - c k) * (1 - c k)) * svd.Vᵀ =
        svd.V * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Vᵀ := by
      rw [← Matrix.add_mul, ← Matrix.mul_add, ← Matrix.sub_mul, ← Matrix.mul_sub]
      congr 2
      ext i j
      by_cases hij : i = j
      · subst hij
        simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.diagonal_apply_eq]
        linarith [hc_sq i]
      · simp [hij]
    calc
      1 - svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ -
        (svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ -
          svd.V * Matrix.diagonal (fun k => (1 - c k) * (1 - c k)) * svd.Vᵀ)
          = 1 - (svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ +
              svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ -
              svd.V * Matrix.diagonal (fun k => (1 - c k) * (1 - c k)) * svd.Vᵀ) := by abel
      _ = 1 - svd.V * Matrix.diagonal (fun k => (svd.σ k) ^ 2) * svd.Vᵀ := by rw [hcomb]
  have hinter : Aᵀ * DL = DR * Aᵀ := by
    have hAt : Aᵀ = svd.V * Matrix.diagonal svd.σ * svd.Uᵀ := by
      conv_lhs => rw [← svd.decomp]
      rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose,
        Matrix.diagonal_transpose, Matrix.mul_assoc]
    dsimp only [DL, DR]
    rw [hAt, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, Matrix.one_mul]
    congr 1
    calc
      svd.V * Matrix.diagonal svd.σ * svd.Uᵀ *
          (svd.U * Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ)
          = svd.V * Matrix.diagonal svd.σ * (svd.Uᵀ * svd.U) *
              Matrix.diagonal (fun k => 1 - c k) * svd.Uᵀ := by simp only [Matrix.mul_assoc]
      _ = svd.V * (Matrix.diagonal svd.σ * Matrix.diagonal (fun k => 1 - c k)) * svd.Uᵀ := by
            rw [svd.U_orth, Matrix.mul_one]; simp only [Matrix.mul_assoc]
      _ = svd.V * (Matrix.diagonal (fun k => 1 - c k) * Matrix.diagonal svd.σ) * svd.Uᵀ := by
            rw [Matrix.diagonal_mul_diagonal, Matrix.diagonal_mul_diagonal]
            congr 3; ext k; ring
      _ = svd.V * Matrix.diagonal (fun k => 1 - c k) * (svd.Vᵀ * svd.V) *
              Matrix.diagonal svd.σ * svd.Uᵀ := by
            rw [svd.V_orth, Matrix.mul_one]; simp only [Matrix.mul_assoc]
      _ = svd.V * Matrix.diagonal (fun k => 1 - c k) * svd.Vᵀ *
              (svd.V * Matrix.diagonal svd.σ * svd.Uᵀ) := by simp only [Matrix.mul_assoc]
  have hDLA : DL * A = A * DR := by
    have h1 := congrArg Matrix.transpose hinter
    rw [Matrix.transpose_mul, Matrix.transpose_mul, Matrix.transpose_transpose,
      hDL_sym, hDR_sym] at h1
    exact h1
  refine ⟨DL, DR, hDL_sym, hDR_sym, hUU_psd svd.U svd.U_orth, hUU_psd svd.V svd.V_orth,
    hDL_sq, hDR_sq, hinter, ?_⟩
  let U : Matrix (Fin D ⊕ Fin D) (Fin D ⊕ Fin D) ℝ := Matrix.fromBlocks A DL (-DR) Aᵀ
  have hUtU : Uᵀ * U = 1 := by
    dsimp only [U]
    rw [Matrix.fromBlocks_transpose, Matrix.fromBlocks_multiply, Matrix.transpose_neg,
      Matrix.transpose_transpose, hDL_sym, hDR_sym, Matrix.neg_mul, Matrix.mul_neg, neg_neg,
      hDR_sq, hDL_sq, hinter, hDLA, Matrix.neg_mul, Matrix.mul_neg]
    have h11 : Aᵀ * A + (1 - Aᵀ * A) = 1 := by abel
    have h22 : (1 - A * Aᵀ) + A * Aᵀ = 1 := by abel
    have h12 : DR * Aᵀ + -(DR * Aᵀ) = 0 := add_neg_cancel _
    have h21 : A * DR + -(A * DR) = 0 := add_neg_cancel _
    rw [h11, h12, h21, h22]
    exact Matrix.fromBlocks_one
  exact ⟨hUtU, mul_eq_one_comm.mp hUtU⟩

private lemma constPhiTransCurve_witness :
    let e0 : Fin 2 → ℝ := ![1, 0]
    (∀ θ : ℝ, phiTrans e0 e0 (constPhiTransCurve θ) = 1 / 2) ∧
    (∀ θ ∈ Set.Icc (0 : ℝ) (Real.pi / 2), ∀ y : Fin 2 → ℝ,
      vecNormSq (constPhiTransCurve θ *ᵥ y) ≤ vecNormSq y) ∧
    constPhiTransCurve 0 = 0 ∧
    constPhiTransCurve (Real.pi / 2) = 1 := by
  intro e0
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro θ
    unfold phiTrans frobNormSq constPhiTransCurve e0
    simp only [Fin.sum_univ_two, Matrix.sub_apply, Matrix.vecMulVec, Matrix.of_apply,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val', Matrix.cons_val_fin_one]
    have htrig := Real.cos_sq_add_sin_sq θ
    nlinarith [htrig]
  · intro θ hθ y
    unfold vecNormSq constPhiTransCurve
    simp only [dotProduct, Matrix.mulVec, Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero,
      Matrix.cons_val_one, Matrix.cons_val', Matrix.cons_val_fin_one]
    have hcos_nn : 0 ≤ Real.cos θ := Real.cos_nonneg_of_mem_Icc ⟨by linarith [hθ.1, Real.pi_pos], hθ.2⟩
    have hcos_le : Real.cos θ ≤ 1 := Real.cos_le_one θ
    have h1 : (1 - Real.cos θ) ^ 2 ≤ 1 := by nlinarith
    have h2 : Real.sin θ ^ 2 ≤ 1 := by nlinarith [Real.cos_sq_add_sin_sq θ, sq_nonneg (Real.cos θ)]
    nlinarith [sq_nonneg (y 0), sq_nonneg (y 1)]
  · ext i j; fin_cases i <;> fin_cases j <;> simp [constPhiTransCurve]
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [constPhiTransCurve, Real.cos_pi_div_two, Real.sin_pi_div_two]

private lemma transFlow_props {D : ℕ} {f t : Fin D → ℝ}
    (hf : vecNormSq f = 1) (ht : vecNormSq t = 1) (μ : ℝ)
    (A₀ : Matrix (Fin D) (Fin D) ℝ) (τ : ℝ) :
    transFlow f t μ A₀ 0 = A₀ ∧
    (∀ i j, HasDerivAt (fun s => transFlow f t μ A₀ s i j)
      (μ * (transTarget f t (transFlow f t μ A₀ τ) - transFlow f t μ A₀ τ) i j) τ) ∧
    phiRes f t (transFlow f t μ A₀ τ) = Real.exp (-(2 * μ * τ)) * phiRes f t A₀ ∧
    (1 - Matrix.vecMulVec t t) * transFlow f t μ A₀ τ * (1 - Matrix.vecMulVec f f) =
      (1 - Matrix.vecMulVec t t) * A₀ * (1 - Matrix.vecMulVec f f) := by
  have hTblock : (1 - Matrix.vecMulVec t t) * transTarget f t A₀ * (1 - Matrix.vecMulVec f f) =
      (1 - Matrix.vecMulVec t t) * A₀ * (1 - Matrix.vecMulVec f f) := by
    have hgen : ∀ (P Q M B : Matrix (Fin D) (Fin D) ℝ),
        P * P = P → Q * Q = Q → P * B = 0 → P * (P * M * Q + B) * Q = P * M * Q := by
      intro P Q M B hP hQ hPB
      rw [Matrix.mul_add, hPB, add_zero]
      calc P * (P * M * Q) * Q = (P * P) * M * (Q * Q) := by simp only [Matrix.mul_assoc]
        _ = P * M * Q := by rw [hP, hQ]
    exact hgen (1 - Matrix.vecMulVec t t) (1 - Matrix.vecMulVec f f) A₀ (Matrix.vecMulVec t f)
      (orthProj_idem ht) (orthProj_idem hf) (orthProj_mul_vecMulVec_zero ht)
  have hTflow : ∀ s : ℝ, transTarget f t (transFlow f t μ A₀ s) = transTarget f t A₀ := by
    intro s
    unfold transFlow transTarget
    rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_smul,
      Matrix.smul_mul]
    have htb : (1 - Matrix.vecMulVec t t) *
        ((1 - Matrix.vecMulVec t t) * A₀ * (1 - Matrix.vecMulVec f f) + Matrix.vecMulVec t f) *
        (1 - Matrix.vecMulVec f f) =
        (1 - Matrix.vecMulVec t t) * A₀ * (1 - Matrix.vecMulVec f f) := hTblock
    rw [htb]
    ext i j
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  have hdiff_flow : ∀ s : ℝ,
      transFlow f t μ A₀ s - transTarget f t (transFlow f t μ A₀ s) =
        Real.exp (-(μ * s)) • (A₀ - transTarget f t A₀) := by
    intro s
    rw [hTflow s]
    unfold transFlow
    ext i j
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  refine ⟨by simp [transFlow], ?_, ?_, ?_⟩
  · intro i j
    have hexp : HasDerivAt (fun s => Real.exp (-(μ * s))) (Real.exp (-(μ * τ)) * (-μ)) τ := by
      have h1 := ((hasDerivAt_id τ).const_mul μ).neg.exp
      refine h1.congr_deriv ?_; simp
    have hfun : (fun s => transFlow f t μ A₀ s i j) =
        fun s => Real.exp (-(μ * s)) * A₀ i j + (1 - Real.exp (-(μ * s))) * transTarget f t A₀ i j := by
      funext s; rfl
    rw [hfun]
    have hd := (hexp.mul_const (A₀ i j)).add
      (((hasDerivAt_const τ (1 : ℝ)).sub hexp).mul_const (transTarget f t A₀ i j))
    refine hd.congr_deriv ?_
    rw [hTflow τ]
    unfold transFlow
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  · unfold phiRes
    rw [hdiff_flow τ]
    unfold frobNormSq
    have hsq : ∀ i j, (Real.exp (-(μ * τ)) * (A₀ - transTarget f t A₀) i j) ^ 2 =
        Real.exp (-(2 * μ * τ)) * ((A₀ - transTarget f t A₀) i j) ^ 2 := by
      intro i j
      rw [mul_pow, ← Real.exp_nat_mul]
      push_cast; ring_nf
    simp only [Matrix.smul_apply, smul_eq_mul]
    simp_rw [hsq, ← Finset.mul_sum]
    ring
  · unfold transFlow
    rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_smul,
      Matrix.smul_mul, hTblock]
    ext i j
    simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    ring

/-- **Node 6 (`transport_affine_projection_gradient_contraction_and_halmos_dilation`, `.mathematics`):**
Complete Theorem 2.5 unification of `U10`'s contractive transport update `A⁺ = (1 - s) A + s 𝒯_{f,t}(A)`:
1. Mother-bond + quadratic upkeep identity `Φ_trans(A) = -tᵀ A f + ½ ‖A‖_F² + ½`.
2. Orthogonal self-adjoint PSD projector `Π_{f,t}² = Π_{f,t}`, exact negative gradient
   `-Π_{f,t}(A - t fᵀ) = 𝒯_{f,t}(A) - A`, and exact Fréchet/directional derivative
   `d/dε|_{0} Φ_res(A + ε H) = ⟨A - 𝒯_{f,t}(A), H⟩_F`.
3. Exact closed-form continuous exponential ODE flow `transFlow` solving `Ȧ = μ (𝒯_{f,t}(A) - A)`,
   matching discrete `U10` at `s = 1 - e^{-μ τ}`, decaying `Φ_res` as `e^{-2 μ τ}`, and leaving the
   complementary block `(I - t tᵀ) A (I - f fᵀ)` identically invariant.
4. Contraction preservation (`‖A‖_op ≤ 1`) for EVERY `s ∈ [0, 1]`.
5. Unconditional exact `O(2D)` Sz.-Nagy / Halmos orthogonal dilation `U = [[A, D_L], [-D_R, Aᵀ]]`
   (`Uᵀ U = U Uᵀ = 1`) for EVERY (even non-normal!) real contraction `A`.
6. Explicit 2D constant-`Φ_trans` skew counterexample `diag(1 - cos θ, sin θ)` proving `Φ_trans`
   constancy alone does not forbid contraction-preserving motion `0 → I` when the complementary
   block is allowed to vary! -/
theorem transport_affine_projection_gradient_contraction_and_halmos_dilation :
    (∀ {D : ℕ} (f t : Fin D → ℝ) (A H : Matrix (Fin D) (Fin D) ℝ) (μ τ : ℝ),
      vecNormSq f = 1 → vecNormSq t = 1 →
      phiTrans f t A = -dotProduct t (A *ᵥ f) + (1 / 2 : ℝ) * frobNormSq A + 1 / 2 ∧
      transProj f t (transProj f t H) = transProj f t H ∧
      (∀ G, frobInner (transProj f t H) G = frobInner H (transProj f t G)) ∧
      0 ≤ frobInner H (transProj f t H) ∧
      -transProj f t (A - Matrix.vecMulVec t f) = transTarget f t A - A ∧
      HasDerivAt (fun ε : ℝ => phiRes f t (A + ε • H)) (frobInner (A - transTarget f t A) H) 0 ∧
      transFlow f t μ A 0 = A ∧
      (∀ i j, HasDerivAt (fun s => transFlow f t μ A s i j)
        (μ * (transTarget f t (transFlow f t μ A τ) - transFlow f t μ A τ) i j) τ) ∧
      phiRes f t (transFlow f t μ A τ) = Real.exp (-(2 * μ * τ)) * phiRes f t A ∧
      (1 - Matrix.vecMulVec t t) * transFlow f t μ A τ * (1 - Matrix.vecMulVec f f) =
        (1 - Matrix.vecMulVec t t) * A * (1 - Matrix.vecMulVec f f)) ∧
    (∀ {D : ℕ} (f t : Fin D → ℝ) (A : Matrix (Fin D) (Fin D) ℝ) (s : ℝ),
      vecNormSq f = 1 → vecNormSq t = 1 →
      (∀ y, vecNormSq (A *ᵥ y) ≤ vecNormSq y) → 0 ≤ s → s ≤ 1 →
      ∀ y, vecNormSq (((1 - s) • A + s • transTarget f t A) *ᵥ y) ≤ vecNormSq y) ∧
    (∀ {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ),
      (∀ y, vecNormSq (A *ᵥ y) ≤ vecNormSq y) →
      ∃ (DL DR : Matrix (Fin D) (Fin D) ℝ),
        DLᵀ = DL ∧ DRᵀ = DR ∧
        (∀ x, 0 ≤ dotProduct x (DL *ᵥ x)) ∧
        (∀ x, 0 ≤ dotProduct x (DR *ᵥ x)) ∧
        DL * DL = 1 - A * Aᵀ ∧
        DR * DR = 1 - Aᵀ * A ∧
        Aᵀ * DL = DR * Aᵀ ∧
        let U : Matrix (Fin D ⊕ Fin D) (Fin D ⊕ Fin D) ℝ := Matrix.fromBlocks A DL (-DR) Aᵀ;
        Uᵀ * U = 1 ∧ U * Uᵀ = 1) ∧
    (let e0 : Fin 2 → ℝ := ![1, 0];
      (∀ θ : ℝ, phiTrans e0 e0 (constPhiTransCurve θ) = 1 / 2) ∧
      (∀ θ ∈ Set.Icc (0 : ℝ) (Real.pi / 2), ∀ y : Fin 2 → ℝ,
        vecNormSq (constPhiTransCurve θ *ᵥ y) ≤ vecNormSq y) ∧
      constPhiTransCurve 0 = 0 ∧
      constPhiTransCurve (Real.pi / 2) = 1) := by
  refine ⟨?_, ?_, fun A hA => halmos_dilation_exists A hA, constPhiTransCurve_witness⟩
  · intro D f t A H μ τ hf ht
    have hP := transProj_props hf ht
    have hF := transFlow_props hf ht μ A τ
    exact ⟨phiTrans_mother_identity hf ht A, hP.1 H, hP.2.1 H, hP.2.2.1 H, hP.2.2.2 A,
      phiRes_hasDerivAt_line hf ht A H, hF.1, hF.2.1, hF.2.2.1, hF.2.2.2⟩
  · intro D f t A s hf ht hA hs0 hs1 y
    exact convex_combo_contraction hA (transTarget_contraction hf ht hA) hs0 hs1 y

end TransportGradientAndHalmos

/-! ## Section 5 — Registered Rung-0 `NodeMeta` Entries (Part 1: Nodes 1–6) -/

def node_bath_generic_lift_degeneracy_and_energy_entropy_balance : NodeMeta :=
  { decl := ``bath_generic_lift_degeneracy_and_energy_entropy_balance,
    rung := 0, kind := .proven, root := .mathematics,
    title := "BATH-AUGMENTED EXACT GENERIC LIFT & ALL-D RANK-1 MOTHER EMBEDDING: proves L̂ᵀ = -L̂, M̂ = M̂ᵀ ⪰ 0, M̂ ∇E = 0, L̂ ∇S = 0 ↔ L ∇S_int = 0, exact state-curve First & Second Laws via HasFDerivAt (dE/dt = 0, dF_T/dt = T dS/dt = ⟨g, M g⟩ ≥ 0), full driven external-work balance (∂_λ F · λ̇ + ⟨g, v_ext⟩) with smooth-interval compensated monotonicity and discrete jump-work invariance, and exact all-D rank-1 matrix embedding into MotherPrimitive.motherEnergy",
    paper := "docs/MAXWELL_UNIFIED_DERIVATION.md (§1, Theorem 1.1); MaxwellMetriplecticCore.lean" }

def node_maxwell_bath_lift_rooted_spine_coherence_ascent : NodeMeta :=
  { decl := ``maxwell_bath_lift_rooted_spine_coherence_ascent,
    rung := 0, kind := .proven, root := .rooted,
    title := "MAXWELL BATH-AUGMENTED GENERIC LIFT ROOTED ON SPINE COHERENCE ASCENT: explicitly instantiates Node 1's (bathL, bathM) on Living LLG + vecProfileClr (L̂ᵀ = -L̂, M̂ = M̂ᵀ ⪰ 0, M̂ ∇E = 0, L̂ ∇S = 0, exact projected velocity = (llgRHS, vecProfileClr, +rate)), proves First Law & Free-Capital Ascent directly on s2NetworkFreeCap (SpineSU2.su2Energy), proves equatorial S¹ ⊂ S² coincidence with networkFreeCap (Spine.energy) for every CLRProfile, and roots driven compensated ascent on JointCoherenceAscent.freeCapital",
    paper := "docs/MAXWELL_UNIFIED_DERIVATION.md (§1); LivingLLGGyrotropicCoherence.lean; DrivenCoherenceAscent.lean" }

def node_episode_plane_lie_poisson_order_and_jacobi_obstructions : NodeMeta :=
  { decl := ``episode_plane_lie_poisson_order_and_jacobi_obstructions,
    rung := 0, kind := .proven, root := .mathematics,
    title := "ARBITRARY-D EPISODE-PLANE LIE–POISSON REALIZATION OF U10 & HIGHER-D OBSTRUCTIONS: proves Π_{n,Ω}(x) = (n·x)Ω + n(Ωx)ᵀ - (Ωx)nᵀ is skew, sphere-Casimir, exact-velocity, +λ[x]× in 3D, O(D)-covariant, satisfies coordinate Jacobi in ALL dimensions D, matches cayleyStep Ω (2*t) and exact continuous flow planeFlow, reproduces the 5D 4/5 vs 12/25 order witness with zero sdNetworkFreeCap cost along every held axis5 0 leg, computes the exact coordinate Jacobiator of P_x B P_x (rank-4 witness = 2 in D = 4 vs rank-2 vanishing), and proves O(D)/SO(D≥4) local-field equivariance no-go and linear-skew carrier-gate obstruction",
    paper := "docs/MAXWELL_UNIFIED_DERIVATION.md (§2.1–2.3, Theorems 2.1–2.4); MaxwellMetriplecticCore.lean" }

def node_episode_plane_cayley_zero_spine_capital_cost_and_cycle_witness : NodeMeta :=
  { decl := ``episode_plane_cayley_zero_spine_capital_cost_and_cycle_witness,
    rung := 0, kind := .proven, root := .rooted,
    title := "EPISODE-PLANE CAYLEY ZERO SPINE CAPITAL COST & CLOSED-CYCLE ORDER WITNESS: proves single-site 3D episode-plane cayleyStep preserves s2NetworkFreeCap (SpineSU2.su2Energy) identically on loopless bond graphs, and proves the closed-cycle 0 → eX3 → eY3 → 0 witness incurs zero held-leg capital change on mA/mAB/mB/mBA and zero net switching work on s2NetworkFreeCap while separating -eY3 from eX3 by squared distance 2",
    paper := "docs/MAXWELL_UNIFIED_DERIVATION.md (§2.2, §5.1 Theorem A2); LivingLLGGyrotropicCoherence.lean" }

def node_clifford_bivector_homomorphism_and_reversion_unit_metriplectic : NodeMeta :=
  { decl := ``clifford_bivector_homomorphism_and_reversion_unit_metriplectic,
    rung := 0, kind := .proven, root := .mathematics,
    title := "COORDINATE-FREE CLIFFORD BIVECTOR LIE HOMOMORPHISM & REVERSION-UNIT METRIPLECTIC LIFT: proves ℬ(Ω) = -(1/4)∑ Ω_{ab} e_a e_b is an exact so(n) → Cl⁺_{0,n} Lie homomorphism (arbitrary-n grade-2 closure, quatToCl03 match at n = 3, full even reversion-odd surjectivity in Cl⁺_{0,2}/Cl⁺_{0,3}), arbitrary-(V,Q) IsSpinRotor rotor, arbitrary-(V,Q,T) reversion-unit tangency, even-subalgebra closure, zero precession cost T.tr0([A,𝒯]𝒯) = 0, exact energy rate -(1/2)∑ α_i ⟨𝒯_i, 𝒯_i⟩_T with positivity-gated descent discharged on Cl⁺_{0,2}/Cl⁺_{0,3}, plus Cl_{0,3} odd-pseudoscalar (-1) and Cl_{0,4} odd-A non-even escape counterexamples",
    paper := "docs/MAXWELL_UNIFIED_DERIVATION.md (§2.4); CliffordMotherPrimitive.lean; MaxwellMetriplecticCore.lean" }

def node_transport_affine_projection_gradient_contraction_and_halmos_dilation : NodeMeta :=
  { decl := ``transport_affine_projection_gradient_contraction_and_halmos_dilation,
    rung := 0, kind := .proven, root := .mathematics,
    title := "U10 TRANSPORT AFFINE-PROJECTION GRADIENT FLOW, CONTRACTION & SZ.-NAGY/HALMOS O(2D) DILATION: proves Φ_trans Mother-bond + upkeep identity, orthogonal PSD projector Π_{f,t}, exact negative gradient -Π_{f,t}(A - t fᵀ) = 𝒯_{f,t}(A) - A = -∇Φ_res, exact closed-form exponential ODE flow matching discrete s = 1 - e^{-μτ} with complementary block invariance, contraction preservation for all s ∈ [0,1], unconditional exact O(2D) Halmos orthogonal dilation for arbitrary non-normal contractions, and the 2D constant-Φ_trans skew counterexample",
    paper := "docs/MAXWELL_UNIFIED_DERIVATION.md (§2.5, Theorem 2.5); HankelRealizationEntanglement.lean" }

end
end Foundation.Rung0.MaxwellMetriplecticCore
