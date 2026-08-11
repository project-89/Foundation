/-
Rung 0 (substrate) — the global RESTRICTED Kuramoto flow.

`BindingRelaxation.lean` proves that the affine clamp restriction

  H_S(y) = kuramotoEnergy K (e₀ + L y)

has gradient `restrictedGrad (kuramotoGrad K) e₀ L`, and proves critical
omega-limit inclusion conditional on a genuine flow with that velocity.  This
file discharges exactly that flow hypothesis.  It mirrors the already-certified
construction in `KuramotoFlowGlobal.lean`: the restricted field is smooth,
globally Lipschitz, and globally bounded; Picard--Lindelöf gives global integral
curves; uniqueness supplies the cocycle law; Grönwall and the field bound give
joint continuity.

SCOPE CEILING.  The final theorem is only

  omegaLimit atTop restrictedKuramotoFlow {x}
    ⊆ {y | restrictedGrad (kuramotoGrad K) e₀ L y = 0}.

It does not prove that the omega-limit is nonempty, that a trajectory converges
to a point, that a critical point lies in a convex/high-coherence branch, that
critical points are unique, that different initial states have the same limit,
or that winner-take-all selection occurs.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BindingRelaxation
import Foundation.Rung0_Substrate.KuramotoFlow
import Foundation.Rung0_Substrate.KuramotoFlowGlobal

namespace Foundation.Rung0

open scoped Manifold RealInnerProductSpace
open Foundation.Meta Function Set Filter Topology InnerProductSpace

variable {n m : ℕ}

local notation "E" => EuclideanSpace ℝ (Fin n)
local notation "F" => EuclideanSpace ℝ (Fin m)

/-! ### Part 1: the restricted vector field -/

/-- The clamped/free-site Kuramoto velocity: negative gradient of the restricted energy. -/
noncomputable def restrictedKuramotoField
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (y : F) : F :=
  -(restrictedGrad (kuramotoGrad K) e₀ L y)

/-- The restricted field is smooth: affine embedding, full Kuramoto gradient, adjoint projection,
and negation are all smooth. -/
theorem restrictedKuramotoField_contDiff
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    ContDiff ℝ ⊤ (restrictedKuramotoField K e₀ L) := by
  unfold restrictedKuramotoField restrictedGrad clampEmbed
  exact (L.adjoint.contDiff.comp
    ((kuramotoGrad_contDiff K).comp (contDiff_const.add L.contDiff))).neg

/-- The affine clamp embedding is globally Lipschitz with the operator norm of `L`. -/
theorem clampEmbed_lipschitz (e₀ : E) (L : F →L[ℝ] E) :
    LipschitzWith ‖L‖₊ (clampEmbed e₀ L) := by
  refine LipschitzWith.of_dist_le_mul (fun x y => ?_)
  simpa only [clampEmbed, dist_add_left] using L.lipschitz.dist_le_mul x y

/-- The restricted field remains globally Lipschitz after affine embedding and adjoint projection. -/
theorem restrictedKuramotoField_lipschitz
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    ∃ C : NNReal, LipschitzWith C (restrictedKuramotoField K e₀ L) := by
  obtain ⟨C, hC⟩ := kuramotoGrad_lipschitz K
  refine ⟨‖L.adjoint‖₊ * (C * ‖L‖₊), LipschitzWith.of_dist_le_mul (fun x y => ?_)⟩
  have hcomp := L.adjoint.lipschitz.comp (hC.comp (clampEmbed_lipschitz e₀ L))
  have h := hcomp.dist_le_mul x y
  simpa only [Function.comp_apply, restrictedKuramotoField, restrictedGrad, dist_neg_neg] using h

/-- The restricted field is globally bounded.  The adjoint can scale the full-field bound but cannot
destroy boundedness. -/
theorem restrictedKuramotoField_bounded
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    ∃ M : ℝ, 0 ≤ M ∧ ∀ y, ‖restrictedKuramotoField K e₀ L y‖ ≤ M := by
  obtain ⟨M, hM0, hM⟩ := kuramotoField_bounded K
  refine ⟨‖L.adjoint‖ * M, mul_nonneg (norm_nonneg _) hM0, fun y => ?_⟩
  calc
    ‖restrictedKuramotoField K e₀ L y‖
        = ‖L.adjoint (kuramotoGrad K (clampEmbed e₀ L y))‖ := by
            simp only [restrictedKuramotoField, restrictedGrad, norm_neg]
    _ ≤ ‖L.adjoint‖ * ‖kuramotoGrad K (clampEmbed e₀ L y)‖ := L.adjoint.le_opNorm _
    _ = ‖L.adjoint‖ * ‖kuramotoField K (clampEmbed e₀ L y)‖ := by
          simp only [kuramotoField, norm_neg]
    _ ≤ ‖L.adjoint‖ * M :=
      mul_le_mul_of_nonneg_left (hM (clampEmbed e₀ L y)) (norm_nonneg _)

/-- Restricted velocity as a tangent-bundle section. -/
noncomputable def restrictedKuramotoVField
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    (y : F) → TangentSpace 𝓘(ℝ, F) y :=
  fun y => restrictedKuramotoField K e₀ L y

/-- The restricted tangent-bundle section is `C¹`. -/
theorem restrictedKuramotoVField_contMDiff
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    ContMDiff 𝓘(ℝ, F) (𝓘(ℝ, F)).tangent 1
      (fun y => (⟨y, restrictedKuramotoVField K e₀ L y⟩ : TangentBundle 𝓘(ℝ, F) F)) := by
  rw [contMDiff_vectorSpace_iff_contDiff]
  exact (restrictedKuramotoField_contDiff K e₀ L).of_le le_top

/-- Through every free-state initial condition there is a global integral curve of the restricted
field. -/
theorem restrictedKuramoto_exists_global_integralCurve
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x : F) :
    ∃ γ : ℝ → F, γ 0 = x ∧ IsMIntegralCurve γ (restrictedKuramotoVField K e₀ L) := by
  obtain ⟨C, hClip⟩ := restrictedKuramotoField_lipschitz K e₀ L
  obtain ⟨M, hM0, hMbd⟩ := restrictedKuramotoField_bounded K e₀ L
  set Mnn : NNReal := ⟨M, hM0⟩ with hMnn
  set ε : ℝ := 1 / (M + 1) with hεdef
  have hMp1 : (0 : ℝ) < M + 1 := by linarith
  have hεpos : 0 < ε := by rw [hεdef]; positivity
  refine exists_isMIntegralCurve_of_isMIntegralCurveOn
    (restrictedKuramotoVField_contMDiff K e₀ L) hεpos ?_ x
  intro y
  have hPL : IsPicardLindelof (fun _ : ℝ => restrictedKuramotoField K e₀ L)
      (tmin := -ε) (tmax := ε)
      ⟨0, by constructor <;> [exact neg_nonpos.mpr hεpos.le; exact hεpos.le]⟩
      y (a := 1) (r := 0) Mnn C := by
    apply IsPicardLindelof.of_time_independent
    · intro z _
      rw [hMnn]
      exact hMbd z
    · exact hClip.lipschitzOnWith
    · have hcoe : (Mnn : ℝ) = M := rfl
      simp only [hcoe, sub_zero, sub_neg_eq_add, zero_add, max_self, NNReal.coe_zero,
        NNReal.coe_one]
      rw [hεdef, mul_one_div, div_le_iff₀ hMp1, one_mul]
      linarith
  obtain ⟨γ, hγ0, hγderiv⟩ :=
    IsPicardLindelof.exists_eq_forall_mem_Icc_hasDerivWithinAt₀ hPL
  refine ⟨γ, hγ0, ?_⟩
  intro t ht
  rw [hasMFDerivWithinAt_iff_hasFDerivWithinAt]
  have hda : HasDerivAt γ (restrictedKuramotoField K e₀ L (γ t)) t :=
    (hγderiv t (Set.Ioo_subset_Icc_self ht)).hasDerivAt (Icc_mem_nhds ht.1 ht.2)
  have hd := hda.hasDerivWithinAt (s := Set.Ioo (-ε) ε)
  rw [hasDerivWithinAt_iff_hasFDerivWithinAt] at hd
  convert hd using 2

/-- Global restricted integral curves in native `HasDerivAt` form. -/
theorem restrictedKuramoto_exists_global_hasDerivAt
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x : F) :
    ∃ γ : ℝ → F, γ 0 = x ∧
      ∀ t, HasDerivAt γ (restrictedKuramotoField K e₀ L (γ t)) t := by
  obtain ⟨γ, hγ0, hγic⟩ := restrictedKuramoto_exists_global_integralCurve K e₀ L x
  refine ⟨γ, hγ0, fun t => ?_⟩
  have hmf : HasMFDerivAt 𝓘(ℝ, ℝ) 𝓘(ℝ, F) γ t
      ((1 : ℝ →L[ℝ] ℝ).smulRight (restrictedKuramotoVField K e₀ L (γ t))) := hγic t
  rw [hasMFDerivAt_iff_hasFDerivAt] at hmf
  have hd : HasDerivAt γ
      (((1 : ℝ →L[ℝ] ℝ).smulRight (restrictedKuramotoVField K e₀ L (γ t))) 1) t :=
    hasFDerivAt_iff_hasDerivAt.mp hmf
  have happ : ((1 : ℝ →L[ℝ] ℝ).smulRight (restrictedKuramotoVField K e₀ L (γ t))) 1 =
      restrictedKuramotoField K e₀ L (γ t) := by
    rw [ContinuousLinearMap.smulRight_apply, ContinuousLinearMap.one_apply, one_smul]
    rfl
  rwa [happ] at hd

/-- Determinism of the restricted dynamics. -/
theorem restrictedKuramoto_integralCurve_unique
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E)
    (γ₁ γ₂ : ℝ → F) (t₀ : ℝ)
    (h1 : ∀ t, HasDerivAt γ₁ (restrictedKuramotoField K e₀ L (γ₁ t)) t)
    (h2 : ∀ t, HasDerivAt γ₂ (restrictedKuramotoField K e₀ L (γ₂ t)) t)
    (heq : γ₁ t₀ = γ₂ t₀) : γ₁ = γ₂ := by
  obtain ⟨C, hC⟩ := restrictedKuramotoField_lipschitz K e₀ L
  exact ODE_solution_unique_univ
    (v := fun _ : ℝ => restrictedKuramotoField K e₀ L) (s := fun _ => Set.univ)
    (t₀ := t₀)
    (fun _ => hC.lipschitzOnWith)
    (fun t => ⟨h1 t, Set.mem_univ _⟩)
    (fun t => ⟨h2 t, Set.mem_univ _⟩)
    heq

/-! ### Part 2: solution operator and joint continuity -/

/-- The canonical restricted trajectory through `x`. -/
noncomputable def restrictedKuramotoSol
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x : F) : ℝ → F :=
  Classical.choose (restrictedKuramoto_exists_global_hasDerivAt K e₀ L x)

theorem restrictedKuramotoSol_zero
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x : F) :
    restrictedKuramotoSol K e₀ L x 0 = x :=
  (Classical.choose_spec (restrictedKuramoto_exists_global_hasDerivAt K e₀ L x)).1

theorem restrictedKuramotoSol_hasDerivAt
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x : F) (t : ℝ) :
    HasDerivAt (restrictedKuramotoSol K e₀ L x)
      (restrictedKuramotoField K e₀ L (restrictedKuramotoSol K e₀ L x t)) t :=
  (Classical.choose_spec (restrictedKuramoto_exists_global_hasDerivAt K e₀ L x)).2 t

noncomputable def restrictedField_C
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) : ℝ :=
  (Classical.choose (restrictedKuramotoField_lipschitz K e₀ L) : NNReal)

theorem restrictedField_C_lip
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    LipschitzWith (restrictedField_C K e₀ L).toNNReal (restrictedKuramotoField K e₀ L) := by
  have h := Classical.choose_spec (restrictedKuramotoField_lipschitz K e₀ L)
  rwa [restrictedField_C, Real.toNNReal_coe]

theorem restrictedField_C_nonneg
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    0 ≤ restrictedField_C K e₀ L :=
  (Classical.choose (restrictedKuramotoField_lipschitz K e₀ L)).2

noncomputable def restrictedField_M
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) : ℝ :=
  Classical.choose (restrictedKuramotoField_bounded K e₀ L)

theorem restrictedField_M_nonneg
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    0 ≤ restrictedField_M K e₀ L :=
  (Classical.choose_spec (restrictedKuramotoField_bounded K e₀ L)).1

theorem restrictedField_M_bound
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x : F) :
    ‖restrictedKuramotoField K e₀ L x‖ ≤ restrictedField_M K e₀ L :=
  (Classical.choose_spec (restrictedKuramotoField_bounded K e₀ L)).2 x

theorem restricted_xbound_fwd
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x y : F) (b : ℝ) :
    ∀ t ∈ Icc (0 : ℝ) b,
      dist (restrictedKuramotoSol K e₀ L x t) (restrictedKuramotoSol K e₀ L y t) ≤
        dist (restrictedKuramotoSol K e₀ L x 0) (restrictedKuramotoSol K e₀ L y 0) *
          Real.exp (restrictedField_C K e₀ L * t) := by
  have hdiffX : Differentiable ℝ (restrictedKuramotoSol K e₀ L x) :=
    fun t => (restrictedKuramotoSol_hasDerivAt K e₀ L x t).differentiableAt
  have hdiffY : Differentiable ℝ (restrictedKuramotoSol K e₀ L y) :=
    fun t => (restrictedKuramotoSol_hasDerivAt K e₀ L y t).differentiableAt
  have hcontX : ContinuousOn (restrictedKuramotoSol K e₀ L x) (Icc 0 b) :=
    hdiffX.continuous.continuousOn
  have hcontY : ContinuousOn (restrictedKuramotoSol K e₀ L y) (Icc 0 b) :=
    hdiffY.continuous.continuousOn
  have h := dist_le_of_trajectories_ODE
    (v := fun _ : ℝ => restrictedKuramotoField K e₀ L)
    (f := restrictedKuramotoSol K e₀ L x) (g := restrictedKuramotoSol K e₀ L y)
    (K := (restrictedField_C K e₀ L).toNNReal) (a := 0) (b := b)
    (δ := dist (restrictedKuramotoSol K e₀ L x 0) (restrictedKuramotoSol K e₀ L y 0))
    (fun _ => restrictedField_C_lip K e₀ L)
    hcontX (fun t _ => (restrictedKuramotoSol_hasDerivAt K e₀ L x t).hasDerivWithinAt)
    hcontY (fun t _ => (restrictedKuramotoSol_hasDerivAt K e₀ L y t).hasDerivWithinAt)
    (le_refl _)
  intro t ht
  have ht' := h t ht
  rw [sub_zero, Real.coe_toNNReal _ (restrictedField_C_nonneg K e₀ L)] at ht'
  exact ht'

theorem restricted_t_lip
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x : F) :
    LipschitzWith (restrictedField_M K e₀ L).toNNReal (restrictedKuramotoSol K e₀ L x) := by
  refine lipschitzWith_of_nnnorm_deriv_le
    (fun t => (restrictedKuramotoSol_hasDerivAt K e₀ L x t).differentiableAt) (fun t => ?_)
  rw [(restrictedKuramotoSol_hasDerivAt K e₀ L x t).deriv, ← NNReal.coe_le_coe,
    coe_nnnorm, Real.coe_toNNReal _ (restrictedField_M_nonneg K e₀ L)]
  exact restrictedField_M_bound K e₀ L _

theorem restricted_xbound_two_sided
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x y : F) (t : ℝ) :
    dist (restrictedKuramotoSol K e₀ L x t) (restrictedKuramotoSol K e₀ L y t) ≤
      dist x y * Real.exp (restrictedField_C K e₀ L * |t|) := by
  rcases le_or_gt 0 t with ht | ht
  · have h := restricted_xbound_fwd K e₀ L x y t t ⟨ht, le_refl t⟩
    rw [restrictedKuramotoSol_zero, restrictedKuramotoSol_zero] at h
    rwa [abs_of_nonneg ht]
  · set g : F → F := fun w => -(restrictedKuramotoField K e₀ L w) with hg
    have hgLip : LipschitzWith (restrictedField_C K e₀ L).toNNReal g := by
      refine LipschitzWith.of_dist_le_mul (fun a c => ?_)
      have hb := (restrictedField_C_lip K e₀ L).dist_le_mul a c
      simpa only [hg, dist_neg_neg] using hb
    set Ψx : ℝ → F := fun s => restrictedKuramotoSol K e₀ L x (-s) with hΨx
    set Ψy : ℝ → F := fun s => restrictedKuramotoSol K e₀ L y (-s) with hΨy
    have hΨxd : ∀ s, HasDerivAt Ψx (g (Ψx s)) s := by
      intro s
      have h := (restrictedKuramotoSol_hasDerivAt K e₀ L x (-s)).scomp s (hasDerivAt_neg s)
      simpa only [hΨx, hg, Function.comp_def, neg_one_smul] using h
    have hΨyd : ∀ s, HasDerivAt Ψy (g (Ψy s)) s := by
      intro s
      have h := (restrictedKuramotoSol_hasDerivAt K e₀ L y (-s)).scomp s (hasDerivAt_neg s)
      simpa only [hΨy, hg, Function.comp_def, neg_one_smul] using h
    have hdiffX : Differentiable ℝ Ψx := fun s => (hΨxd s).differentiableAt
    have hdiffY : Differentiable ℝ Ψy := fun s => (hΨyd s).differentiableAt
    have hb : (0 : ℝ) ≤ -t := by linarith
    have hgron := dist_le_of_trajectories_ODE (v := fun _ : ℝ => g)
      (f := Ψx) (g := Ψy) (K := (restrictedField_C K e₀ L).toNNReal)
      (a := 0) (b := -t) (δ := dist (Ψx 0) (Ψy 0))
      (fun _ => hgLip)
      hdiffX.continuous.continuousOn (fun s _ => (hΨxd s).hasDerivWithinAt)
      hdiffY.continuous.continuousOn (fun s _ => (hΨyd s).hasDerivWithinAt)
      (le_refl _)
    have hkey := hgron (-t) ⟨hb, le_refl _⟩
    rw [sub_zero, Real.coe_toNNReal _ (restrictedField_C_nonneg K e₀ L)] at hkey
    simp only [hΨx, hΨy, neg_neg, neg_zero, restrictedKuramotoSol_zero] at hkey
    rwa [abs_of_neg ht]

theorem restricted_joint_cont
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    Continuous (uncurry (fun t (x : F) => restrictedKuramotoSol K e₀ L x t)) := by
  rw [Metric.continuous_iff]
  rintro ⟨t₀, x₀⟩ ε hε
  have hMnn : 0 ≤ restrictedField_M K e₀ L := restrictedField_M_nonneg K e₀ L
  have hCnn : 0 ≤ restrictedField_C K e₀ L := restrictedField_C_nonneg K e₀ L
  set Eexp : ℝ := Real.exp (restrictedField_C K e₀ L * (|t₀| + 1)) with hEexp
  have hEexp_pos : 0 < Eexp := Real.exp_pos _
  have hM1_pos : (0 : ℝ) < restrictedField_M K e₀ L + 1 := by linarith
  set δ : ℝ := min 1 (min (ε / (2 * Eexp))
    (ε / (2 * (restrictedField_M K e₀ L + 1)))) with hδ
  have hδ_pos : 0 < δ := by
    rw [hδ]
    refine lt_min (by norm_num) (lt_min ?_ ?_)
    · positivity
    · positivity
  refine ⟨δ, hδ_pos, ?_⟩
  rintro ⟨t, x⟩ hdist
  rw [Prod.dist_eq, max_lt_iff] at hdist
  obtain ⟨hdt, hdx⟩ := hdist
  have hδ_le1 : δ ≤ 1 := min_le_left _ _
  have hδ_le_x : δ ≤ ε / (2 * Eexp) := (min_le_right _ _).trans (min_le_left _ _)
  have hδ_le_t : δ ≤ ε / (2 * (restrictedField_M K e₀ L + 1)) :=
    (min_le_right _ _).trans (min_le_right _ _)
  have ht_abs : |t| ≤ |t₀| + 1 := by
    have hlt : |t - t₀| < 1 := by
      rw [← Real.dist_eq]
      exact lt_of_lt_of_le hdt hδ_le1
    have hrev : |t| - |t₀| ≤ |t - t₀| := abs_sub_abs_le_abs_sub t t₀
    linarith
  show dist (restrictedKuramotoSol K e₀ L x t)
    (restrictedKuramotoSol K e₀ L x₀ t₀) < ε
  have htri : dist (restrictedKuramotoSol K e₀ L x t)
      (restrictedKuramotoSol K e₀ L x₀ t₀) ≤
      dist (restrictedKuramotoSol K e₀ L x t) (restrictedKuramotoSol K e₀ L x₀ t) +
        dist (restrictedKuramotoSol K e₀ L x₀ t) (restrictedKuramotoSol K e₀ L x₀ t₀) :=
    dist_triangle _ _ _
  have hterm1 : dist (restrictedKuramotoSol K e₀ L x t)
      (restrictedKuramotoSol K e₀ L x₀ t) ≤ ε / 2 := by
    have hb := restricted_xbound_two_sided K e₀ L x x₀ t
    have hdxx : dist x x₀ < δ := hdx
    have hexp_le : Real.exp (restrictedField_C K e₀ L * |t|) ≤ Eexp := by
      rw [hEexp]
      exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left ht_abs hCnn)
    have h2 : dist x x₀ * Real.exp (restrictedField_C K e₀ L * |t|) ≤ δ * Eexp :=
      mul_le_mul hdxx.le hexp_le (Real.exp_pos _).le hδ_pos.le
    have h3 : δ * Eexp ≤ ε / 2 := by
      have hkey : δ * (2 * Eexp) ≤ ε := (le_div_iff₀ (by positivity)).mp hδ_le_x
      nlinarith [hEexp_pos, hkey]
    exact hb.trans (h2.trans h3)
  have hterm2 : dist (restrictedKuramotoSol K e₀ L x₀ t)
      (restrictedKuramotoSol K e₀ L x₀ t₀) < ε / 2 := by
    have hlip := (restricted_t_lip K e₀ L x₀).dist_le_mul t t₀
    rw [Real.coe_toNNReal _ hMnn] at hlip
    have hdtt : dist t t₀ < δ := hdt
    have hML : restrictedField_M K e₀ L * dist t t₀ <
        (restrictedField_M K e₀ L + 1) * δ := by
      have hL : restrictedField_M K e₀ L * dist t t₀ ≤
          restrictedField_M K e₀ L * δ := mul_le_mul_of_nonneg_left hdtt.le hMnn
      have hR : restrictedField_M K e₀ L * δ <
          (restrictedField_M K e₀ L + 1) * δ := by nlinarith [hδ_pos]
      exact lt_of_le_of_lt hL hR
    have hfin : (restrictedField_M K e₀ L + 1) * δ ≤ ε / 2 := by
      have hkey : δ * (2 * (restrictedField_M K e₀ L + 1)) ≤ ε :=
        (le_div_iff₀ (by positivity)).mp hδ_le_t
      nlinarith [hM1_pos, hkey]
    exact lt_of_lt_of_le (lt_of_le_of_lt hlip hML) hfin
  linarith [htri, hterm1, hterm2]

/-! ### Part 3: the global restricted flow and its exact scope -/

/-- The globally defined clamped/free-site Kuramoto flow. -/
noncomputable def restrictedKuramotoFlow
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) : Flow ℝ F where
  toFun := fun t x => restrictedKuramotoSol K e₀ L x t
  cont' := restricted_joint_cont K e₀ L
  map_add' := by
    intro s t x
    show restrictedKuramotoSol K e₀ L x (s + t) =
      restrictedKuramotoSol K e₀ L (restrictedKuramotoSol K e₀ L x t) s
    set γ₁ := fun u => restrictedKuramotoSol K e₀ L x (u + t) with hγ₁
    set γ₂ := fun u => restrictedKuramotoSol K e₀ L
      (restrictedKuramotoSol K e₀ L x t) u with hγ₂
    have hd1 : ∀ u, HasDerivAt γ₁ (restrictedKuramotoField K e₀ L (γ₁ u)) u :=
      fun u => by
        simpa using (restrictedKuramotoSol_hasDerivAt K e₀ L x (u + t)).comp_add_const u t
    have hd2 : ∀ u, HasDerivAt γ₂ (restrictedKuramotoField K e₀ L (γ₂ u)) u :=
      fun u => restrictedKuramotoSol_hasDerivAt K e₀ L
        (restrictedKuramotoSol K e₀ L x t) u
    have heq0 : γ₁ 0 = γ₂ 0 := by
      simp [hγ₁, hγ₂, zero_add, restrictedKuramotoSol_zero]
    simpa using congrFun
      (restrictedKuramoto_integralCurve_unique K e₀ L γ₁ γ₂ 0 hd1 hd2 heq0) s
  map_zero' := fun x => restrictedKuramotoSol_zero K e₀ L x

/-- The constructed flow has exactly the negative restricted-gradient velocity. -/
theorem restrictedKuramotoFlow_velocity
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (z : F) :
    HasDerivAt (fun s => restrictedKuramotoFlow K e₀ L s z)
      (-(restrictedGrad (kuramotoGrad K) e₀ L z)) 0 := by
  show HasDerivAt (fun s => restrictedKuramotoSol K e₀ L z s)
    (-(restrictedGrad (kuramotoGrad K) e₀ L z)) 0
  have h := restrictedKuramotoSol_hasDerivAt K e₀ L z 0
  rw [restrictedKuramotoSol_zero] at h
  simpa only [restrictedKuramotoField] using h

/-- Every omega-limit point that exists is critical for the restricted Kuramoto energy.  This is an
inclusion only; no omega-limit nonemptiness or point convergence is asserted. -/
theorem restrictedKuramoto_omegaLimit_subset_critical
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x : F) :
    ∀ y ∈ omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x},
      restrictedGrad (kuramotoGrad K) e₀ L y = 0 :=
  kuramoto_binding_omegaLimit_subset_critical K e₀ L
    (restrictedKuramotoFlow K e₀ L) x (restrictedKuramotoFlow_velocity K e₀ L)

/-! ### Node records -/

def node_restrictedKuramotoFlow_velocity : NodeMeta :=
  { decl := ``restrictedKuramotoFlow_velocity, rung := 0, kind := .proven,
    title := "The constructed restricted Flow has velocity exactly -L† kuramotoGrad(K)(e₀+Ly), discharging BindingRelaxation's clamped hflow premise",
    paper := "BindingRelaxation.lean kuramoto_binding_omegaLimit_subset_critical; restricted global-flow construction" }

def node_restrictedKuramoto_omegaLimit_subset_critical : NodeMeta :=
  { decl := ``restrictedKuramoto_omegaLimit_subset_critical, rung := 0, kind := .proven,
    title := "Restricted Kuramoto omega-limit INCLUSION: every existing omega-limit point is restricted-critical; no nonemptiness, point convergence, branch uniqueness, cross-init equality, or WTA selection",
    paper := "restrictedKuramotoFlow + kuramoto_binding_omegaLimit_subset_critical; strict scope ceiling" }

end Foundation.Rung0
