import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BindingContraction
import Foundation.Rung0_Substrate.KuramotoFlowGlobal

namespace Foundation.Rung0

open scoped Manifold
open Foundation.Meta Function Set Filter Topology

/-- Data sufficient to construct a global flow for a bounded autonomous field on a finite
Euclidean space.  The field is arbitrary; Kuramoto structure enters only at instantiation. -/
structure FiniteBoundedAutonomousField (d : ℕ) where
  field : EuclideanSpace ℝ (Fin d) → EuclideanSpace ℝ (Fin d)
  contDiff : ContDiff ℝ ⊤ field
  lipschitz : ∃ C : NNReal, LipschitzWith C field
  bounded : ∃ M : ℝ, 0 ≤ M ∧ ∀ x, ‖field x‖ ≤ M

variable {d : ℕ}
local notation "G" => EuclideanSpace ℝ (Fin d)

/-- The autonomous field as a tangent-bundle section. -/
def FiniteBoundedAutonomousField.vfield (A : FiniteBoundedAutonomousField d) :
    (x : G) → TangentSpace 𝓘(ℝ, G) x :=
  fun x => A.field x

theorem FiniteBoundedAutonomousField.vfield_contMDiff
    (A : FiniteBoundedAutonomousField d) :
    ContMDiff 𝓘(ℝ, G) (𝓘(ℝ, G)).tangent 1
      (fun x => (⟨x, A.vfield x⟩ : TangentBundle 𝓘(ℝ, G) G)) := by
  rw [contMDiff_vectorSpace_iff_contDiff]
  exact A.contDiff.of_le le_top

theorem FiniteBoundedAutonomousField.exists_global_integralCurve
    (A : FiniteBoundedAutonomousField d) (x : G) :
    ∃ γ : ℝ → G, γ 0 = x ∧ IsMIntegralCurve γ A.vfield := by
  obtain ⟨C, hClip⟩ := A.lipschitz
  obtain ⟨M, hM0, hMbd⟩ := A.bounded
  set Mnn : NNReal := ⟨M, hM0⟩ with hMnn
  set ε : ℝ := 1 / (M + 1) with hεdef
  have hMp1 : (0 : ℝ) < M + 1 := by linarith
  have hεpos : 0 < ε := by rw [hεdef]; positivity
  refine exists_isMIntegralCurve_of_isMIntegralCurveOn
    A.vfield_contMDiff hεpos ?_ x
  intro y
  have hPL : IsPicardLindelof (fun _ : ℝ => A.field)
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
  have hda : HasDerivAt γ (A.field (γ t)) t :=
    (hγderiv t (Set.Ioo_subset_Icc_self ht)).hasDerivAt (Icc_mem_nhds ht.1 ht.2)
  have hd := hda.hasDerivWithinAt (s := Set.Ioo (-ε) ε)
  rw [hasDerivWithinAt_iff_hasFDerivWithinAt] at hd
  convert hd using 2

theorem FiniteBoundedAutonomousField.exists_global_hasDerivAt
    (A : FiniteBoundedAutonomousField d) (x : G) :
    ∃ γ : ℝ → G, γ 0 = x ∧ ∀ t, HasDerivAt γ (A.field (γ t)) t := by
  obtain ⟨γ, hγ0, hγic⟩ := A.exists_global_integralCurve x
  refine ⟨γ, hγ0, fun t => ?_⟩
  have hmf : HasMFDerivAt 𝓘(ℝ, ℝ) 𝓘(ℝ, G) γ t
      ((1 : ℝ →L[ℝ] ℝ).smulRight (A.vfield (γ t))) := hγic t
  rw [hasMFDerivAt_iff_hasFDerivAt] at hmf
  have hd : HasDerivAt γ (((1 : ℝ →L[ℝ] ℝ).smulRight (A.vfield (γ t))) 1) t :=
    hasFDerivAt_iff_hasDerivAt.mp hmf
  have happ : ((1 : ℝ →L[ℝ] ℝ).smulRight (A.vfield (γ t))) 1 = A.field (γ t) := by
    rw [ContinuousLinearMap.smulRight_apply, ContinuousLinearMap.one_apply, one_smul]
    rfl
  rwa [happ] at hd

theorem FiniteBoundedAutonomousField.integralCurve_unique
    (A : FiniteBoundedAutonomousField d)
    (γ₁ γ₂ : ℝ → G) (t₀ : ℝ)
    (h1 : ∀ t, HasDerivAt γ₁ (A.field (γ₁ t)) t)
    (h2 : ∀ t, HasDerivAt γ₂ (A.field (γ₂ t)) t)
    (heq : γ₁ t₀ = γ₂ t₀) : γ₁ = γ₂ := by
  obtain ⟨C, hC⟩ := A.lipschitz
  exact ODE_solution_unique_univ
    (v := fun _ : ℝ => A.field) (s := fun _ => Set.univ) (t₀ := t₀)
    (fun _ => hC.lipschitzOnWith)
    (fun t => ⟨h1 t, Set.mem_univ _⟩)
    (fun t => ⟨h2 t, Set.mem_univ _⟩)
    heq

/-- Canonical trajectory chosen from global existence. -/
noncomputable def FiniteBoundedAutonomousField.sol
    (A : FiniteBoundedAutonomousField d) (x : G) : ℝ → G :=
  Classical.choose (A.exists_global_hasDerivAt x)

theorem FiniteBoundedAutonomousField.sol_zero
    (A : FiniteBoundedAutonomousField d) (x : G) : A.sol x 0 = x :=
  (Classical.choose_spec (A.exists_global_hasDerivAt x)).1

theorem FiniteBoundedAutonomousField.sol_hasDerivAt
    (A : FiniteBoundedAutonomousField d) (x : G) (t : ℝ) :
    HasDerivAt (A.sol x) (A.field (A.sol x t)) t :=
  (Classical.choose_spec (A.exists_global_hasDerivAt x)).2 t

noncomputable def FiniteBoundedAutonomousField.C
    (A : FiniteBoundedAutonomousField d) : ℝ :=
  (Classical.choose A.lipschitz : NNReal)

theorem FiniteBoundedAutonomousField.C_lip
    (A : FiniteBoundedAutonomousField d) :
    LipschitzWith A.C.toNNReal A.field := by
  have h := Classical.choose_spec A.lipschitz
  rwa [FiniteBoundedAutonomousField.C, Real.toNNReal_coe]

theorem FiniteBoundedAutonomousField.C_nonneg
    (A : FiniteBoundedAutonomousField d) : 0 ≤ A.C :=
  (Classical.choose A.lipschitz).2

noncomputable def FiniteBoundedAutonomousField.M
    (A : FiniteBoundedAutonomousField d) : ℝ :=
  Classical.choose A.bounded

theorem FiniteBoundedAutonomousField.M_nonneg
    (A : FiniteBoundedAutonomousField d) : 0 ≤ A.M :=
  (Classical.choose_spec A.bounded).1

theorem FiniteBoundedAutonomousField.M_bound
    (A : FiniteBoundedAutonomousField d) (x : G) : ‖A.field x‖ ≤ A.M :=
  (Classical.choose_spec A.bounded).2 x

theorem FiniteBoundedAutonomousField.xbound_fwd
    (A : FiniteBoundedAutonomousField d) (x y : G) (b : ℝ) :
    ∀ t ∈ Icc (0 : ℝ) b,
      dist (A.sol x t) (A.sol y t) ≤
        dist (A.sol x 0) (A.sol y 0) * Real.exp (A.C * t) := by
  have hdiffX : Differentiable ℝ (A.sol x) :=
    fun t => (A.sol_hasDerivAt x t).differentiableAt
  have hdiffY : Differentiable ℝ (A.sol y) :=
    fun t => (A.sol_hasDerivAt y t).differentiableAt
  have h := dist_le_of_trajectories_ODE
    (v := fun _ : ℝ => A.field) (f := A.sol x) (g := A.sol y)
    (K := A.C.toNNReal) (a := 0) (b := b)
    (δ := dist (A.sol x 0) (A.sol y 0))
    (fun _ => A.C_lip)
    hdiffX.continuous.continuousOn
      (fun t _ => (A.sol_hasDerivAt x t).hasDerivWithinAt)
    hdiffY.continuous.continuousOn
      (fun t _ => (A.sol_hasDerivAt y t).hasDerivWithinAt)
    (le_refl _)
  intro t ht
  have ht' := h t ht
  rw [sub_zero, Real.coe_toNNReal _ A.C_nonneg] at ht'
  exact ht'

theorem FiniteBoundedAutonomousField.t_lip
    (A : FiniteBoundedAutonomousField d) (x : G) :
    LipschitzWith A.M.toNNReal (A.sol x) := by
  refine lipschitzWith_of_nnnorm_deriv_le
    (fun t => (A.sol_hasDerivAt x t).differentiableAt) (fun t => ?_)
  rw [(A.sol_hasDerivAt x t).deriv, ← NNReal.coe_le_coe, coe_nnnorm,
    Real.coe_toNNReal _ A.M_nonneg]
  exact A.M_bound _

theorem FiniteBoundedAutonomousField.xbound_two_sided
    (A : FiniteBoundedAutonomousField d) (x y : G) (t : ℝ) :
    dist (A.sol x t) (A.sol y t) ≤ dist x y * Real.exp (A.C * |t|) := by
  rcases le_or_gt 0 t with ht | ht
  · have h := A.xbound_fwd x y t t ⟨ht, le_refl t⟩
    rw [A.sol_zero, A.sol_zero] at h
    rwa [abs_of_nonneg ht]
  · set g : G → G := fun w => -(A.field w) with hg
    have hgLip : LipschitzWith A.C.toNNReal g := by
      refine LipschitzWith.of_dist_le_mul (fun a c => ?_)
      have hb := A.C_lip.dist_le_mul a c
      simpa only [hg, dist_neg_neg] using hb
    set Ψx : ℝ → G := fun s => A.sol x (-s) with hΨx
    set Ψy : ℝ → G := fun s => A.sol y (-s) with hΨy
    have hΨxd : ∀ s, HasDerivAt Ψx (g (Ψx s)) s := by
      intro s
      have h := (A.sol_hasDerivAt x (-s)).scomp s (hasDerivAt_neg s)
      simpa only [hΨx, hg, Function.comp_def, neg_one_smul] using h
    have hΨyd : ∀ s, HasDerivAt Ψy (g (Ψy s)) s := by
      intro s
      have h := (A.sol_hasDerivAt y (-s)).scomp s (hasDerivAt_neg s)
      simpa only [hΨy, hg, Function.comp_def, neg_one_smul] using h
    have hdiffX : Differentiable ℝ Ψx := fun s => (hΨxd s).differentiableAt
    have hdiffY : Differentiable ℝ Ψy := fun s => (hΨyd s).differentiableAt
    have hb : (0 : ℝ) ≤ -t := by linarith
    have hgron := dist_le_of_trajectories_ODE
      (v := fun _ : ℝ => g) (f := Ψx) (g := Ψy) (K := A.C.toNNReal)
      (a := 0) (b := -t) (δ := dist (Ψx 0) (Ψy 0))
      (fun _ => hgLip)
      hdiffX.continuous.continuousOn (fun s _ => (hΨxd s).hasDerivWithinAt)
      hdiffY.continuous.continuousOn (fun s _ => (hΨyd s).hasDerivWithinAt)
      (le_refl _)
    have hkey := hgron (-t) ⟨hb, le_refl _⟩
    rw [sub_zero, Real.coe_toNNReal _ A.C_nonneg] at hkey
    simp only [hΨx, hΨy, neg_neg, neg_zero, A.sol_zero] at hkey
    rwa [abs_of_neg ht]

theorem FiniteBoundedAutonomousField.joint_cont
    (A : FiniteBoundedAutonomousField d) :
    Continuous (uncurry (fun t (x : G) => A.sol x t)) := by
  rw [Metric.continuous_iff]
  rintro ⟨t₀, x₀⟩ ε hε
  have hMnn : 0 ≤ A.M := A.M_nonneg
  have hCnn : 0 ≤ A.C := A.C_nonneg
  set Eexp : ℝ := Real.exp (A.C * (|t₀| + 1)) with hEexp
  have hEexp_pos : 0 < Eexp := Real.exp_pos _
  have hM1_pos : (0 : ℝ) < A.M + 1 := by linarith
  set δ : ℝ := min 1 (min (ε / (2 * Eexp)) (ε / (2 * (A.M + 1)))) with hδ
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
  have hδ_le_t : δ ≤ ε / (2 * (A.M + 1)) :=
    (min_le_right _ _).trans (min_le_right _ _)
  have ht_abs : |t| ≤ |t₀| + 1 := by
    have hlt : |t - t₀| < 1 := by
      rw [← Real.dist_eq]
      exact lt_of_lt_of_le hdt hδ_le1
    have hrev : |t| - |t₀| ≤ |t - t₀| := abs_sub_abs_le_abs_sub t t₀
    linarith
  show dist (A.sol x t) (A.sol x₀ t₀) < ε
  have htri : dist (A.sol x t) (A.sol x₀ t₀) ≤
      dist (A.sol x t) (A.sol x₀ t) + dist (A.sol x₀ t) (A.sol x₀ t₀) :=
    dist_triangle _ _ _
  have hterm1 : dist (A.sol x t) (A.sol x₀ t) ≤ ε / 2 := by
    have hb := A.xbound_two_sided x x₀ t
    have hexp_le : Real.exp (A.C * |t|) ≤ Eexp := by
      rw [hEexp]
      exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left ht_abs hCnn)
    have h2 : dist x x₀ * Real.exp (A.C * |t|) ≤ δ * Eexp :=
      mul_le_mul hdx.le hexp_le (Real.exp_pos _).le hδ_pos.le
    have h3 : δ * Eexp ≤ ε / 2 := by
      have hkey : δ * (2 * Eexp) ≤ ε := (le_div_iff₀ (by positivity)).mp hδ_le_x
      nlinarith [hEexp_pos, hkey]
    exact hb.trans (h2.trans h3)
  have hterm2 : dist (A.sol x₀ t) (A.sol x₀ t₀) < ε / 2 := by
    have hlip := A.t_lip x₀ |>.dist_le_mul t t₀
    rw [Real.coe_toNNReal _ hMnn] at hlip
    have hML : A.M * dist t t₀ < (A.M + 1) * δ := by
      have hL : A.M * dist t t₀ ≤ A.M * δ := mul_le_mul_of_nonneg_left hdt.le hMnn
      have hR : A.M * δ < (A.M + 1) * δ := by nlinarith [hδ_pos]
      exact lt_of_le_of_lt hL hR
    have hfin : (A.M + 1) * δ ≤ ε / 2 := by
      have hkey : δ * (2 * (A.M + 1)) ≤ ε :=
        (le_div_iff₀ (by positivity)).mp hδ_le_t
      nlinarith [hM1_pos, hkey]
    exact lt_of_lt_of_le (lt_of_le_of_lt hlip hML) hfin
  linarith [htri, hterm1, hterm2]

/-- Global flow constructed from the finite-dimensional smooth/Lipschitz/bounded field data. -/
noncomputable def FiniteBoundedAutonomousField.flow
    (A : FiniteBoundedAutonomousField d) : Flow ℝ G where
  toFun := fun t x => A.sol x t
  cont' := A.joint_cont
  map_add' := by
    intro s t x
    show A.sol x (s + t) = A.sol (A.sol x t) s
    set γ₁ := fun u => A.sol x (u + t) with hγ₁
    set γ₂ := fun u => A.sol (A.sol x t) u with hγ₂
    have hd1 : ∀ u, HasDerivAt γ₁ (A.field (γ₁ u)) u :=
      fun u => by simpa using (A.sol_hasDerivAt x (u + t)).comp_add_const u t
    have hd2 : ∀ u, HasDerivAt γ₂ (A.field (γ₂ u)) u :=
      fun u => A.sol_hasDerivAt (A.sol x t) u
    have heq0 : γ₁ 0 = γ₂ 0 := by
      simp [hγ₁, hγ₂, zero_add, A.sol_zero]
    simpa using congrFun (A.integralCurve_unique γ₁ γ₂ 0 hd1 hd2 heq0) s
  map_zero' := fun x => A.sol_zero x

theorem FiniteBoundedAutonomousField.flow_velocity
    (A : FiniteBoundedAutonomousField d) (z : G) :
    HasDerivAt (fun s => A.flow s z) (A.field z) 0 := by
  show HasDerivAt (fun s => A.sol z s) (A.field z) 0
  have h := A.sol_hasDerivAt z 0
  rw [A.sol_zero] at h
  exact h

/-! Restricted Kuramoto instantiation of the reusable helper. -/

variable {n m : ℕ}
local notation "E" => EuclideanSpace ℝ (Fin n)
local notation "F" => EuclideanSpace ℝ (Fin m)

noncomputable def restrictedKuramotoField
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (y : F) : F :=
  -(restrictedGrad (kuramotoGrad K) e₀ L y)

theorem restrictedKuramotoField_contDiff
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    ContDiff ℝ ⊤ (restrictedKuramotoField K e₀ L) := by
  unfold restrictedKuramotoField restrictedGrad clampEmbed
  exact (L.adjoint.contDiff.comp
    ((kuramotoGrad_contDiff K).comp (contDiff_const.add L.contDiff))).neg

theorem clampEmbed_lipschitz (e₀ : E) (L : F →L[ℝ] E) :
    LipschitzWith ‖L‖₊ (clampEmbed e₀ L) := by
  refine LipschitzWith.of_dist_le_mul (fun x y => ?_)
  simpa only [clampEmbed, dist_add_left] using L.lipschitz.dist_le_mul x y

theorem restrictedKuramotoField_lipschitz
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    ∃ C : NNReal, LipschitzWith C (restrictedKuramotoField K e₀ L) := by
  obtain ⟨C, hC⟩ := kuramotoGrad_lipschitz K
  refine ⟨‖L.adjoint‖₊ * (C * ‖L‖₊), LipschitzWith.of_dist_le_mul (fun x y => ?_)⟩
  have hcomp := L.adjoint.lipschitz.comp (hC.comp (clampEmbed_lipschitz e₀ L))
  have h := hcomp.dist_le_mul x y
  simpa only [Function.comp_apply, restrictedKuramotoField, restrictedGrad,
    dist_neg_neg] using h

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

noncomputable def restrictedKuramotoData
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) :
    FiniteBoundedAutonomousField m where
  field := restrictedKuramotoField K e₀ L
  contDiff := restrictedKuramotoField_contDiff K e₀ L
  lipschitz := restrictedKuramotoField_lipschitz K e₀ L
  bounded := restrictedKuramotoField_bounded K e₀ L

noncomputable def restrictedKuramotoFlow
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) : Flow ℝ F :=
  (restrictedKuramotoData K e₀ L).flow

theorem restrictedKuramotoFlow_velocity
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (z : F) :
    HasDerivAt (fun s => restrictedKuramotoFlow K e₀ L s z)
      (-(restrictedGrad (kuramotoGrad K) e₀ L z)) 0 := by
  exact (restrictedKuramotoData K e₀ L).flow_velocity z

theorem restrictedKuramoto_omegaLimit_subset_critical
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E) (x : F) :
    ∀ y ∈ omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x},
      restrictedGrad (kuramotoGrad K) e₀ L y = 0 :=
  kuramoto_binding_omegaLimit_subset_critical K e₀ L
    (restrictedKuramotoFlow K e₀ L) x
    (restrictedKuramotoFlow_velocity K e₀ L)

theorem restrictedKuramoto_omegaLimit_indep_of_init
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : F →L[ℝ] E)
    (x₁ x₂ : F) (C : Set F)
    (hmono : StrictMonoGradOn (restrictedGrad (kuramotoGrad K) e₀ L) C)
    {y₁ y₂ : F}
    (hy₁ : y₁ ∈ omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₁})
    (hy₂ : y₂ ∈ omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₂})
    (hC₁ : y₁ ∈ C) (hC₂ : y₂ ∈ C) : y₁ = y₂ := by
  exact binding_unique_critical_of_strictMonoGrad
    (restrictedGrad (kuramotoGrad K) e₀ L) C hmono hC₁ hC₂
    (restrictedKuramoto_omegaLimit_subset_critical K e₀ L x₁ y₁ hy₁)
    (restrictedKuramoto_omegaLimit_subset_critical K e₀ L x₂ y₂ hy₂)

/-! Only the three contract capstones are registered.  Generic/support plumbing remains unregistered. -/

def node_restrictedKuramotoFlow_velocity : NodeMeta :=
  { decl := ``restrictedKuramotoFlow_velocity, rung := 0, kind := .proven, root := .rooted,
    title := "The constructed restricted Flow has velocity exactly -L† kuramotoGrad(K)(e₀+Ly), discharging BindingRelaxation's clamped hflow premise",
    paper := "BindingRelaxation.lean kuramoto_binding_omegaLimit_subset_critical; reusable bounded-autonomous global-flow construction" }

def node_restrictedKuramoto_omegaLimit_subset_critical : NodeMeta :=
  { decl := ``restrictedKuramoto_omegaLimit_subset_critical, rung := 0, kind := .proven, root := .rooted,
    title := "Restricted Kuramoto omega-limit INCLUSION: every existing omega-limit point is restricted-critical; no nonemptiness, point convergence, branch uniqueness, cross-init equality, or WTA selection",
    paper := "restrictedKuramotoFlow + kuramoto_binding_omegaLimit_subset_critical; strict scope ceiling" }

def node_restrictedKuramoto_omegaLimit_indep_of_init : NodeMeta :=
  { decl := ``restrictedKuramoto_omegaLimit_indep_of_init, rung := 0, kind := .proven, root := .rooted,
    title := "Restricted Kuramoto cross-initial omega-limit equality CONDITIONAL on StrictMonoGradOn over C and both independently supplied into-C memberships; no omega-limit nonemptiness, basin entry, global uniqueness, or WTA selection",
    paper := "restrictedKuramoto_omegaLimit_subset_critical + binding_unique_critical_of_strictMonoGrad; hmono/hC₁/hC₂ remain explicit" }

end Foundation.Rung0
