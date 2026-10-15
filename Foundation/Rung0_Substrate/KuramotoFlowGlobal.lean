/-
Rung 0 (substrate) — the GLOBAL Kuramoto Flow construction (Stage 6 capstone of the ascent-law arc).

`Kuramoto.lean` supplies the energy `H`, its gradient field `kuramotoGrad`, and the abstract LaSalle
capstone fired on `H` *modulo a `Flow`* (`kuramoto_lasalle` still takes `hflow`). `KuramotoFlow.lean`
supplies the analytic core: the field `−∇H` is globally Lipschitz and integral curves are unique. The
remaining work — DONE here — is to actually BUILD the `Flow ℝ (EuclideanSpace ℝ (Fin n))` from the
vector field `φ̇ = −∇H`, and thereby DISCHARGE the last hypothesis of `kuramoto_lasalle`.

WHAT LANDS HERE (kernel-clean, no sorry):
  • `kuramotoFlow K : Flow ℝ (EuclideanSpace ℝ (Fin n))` — the global coherence-dynamics flow,
    assembled by hand (mathlib has no Flow-from-vector-field constructor):
      - GLOBAL EXISTENCE via the manifold integral-curve machinery
        (`exists_isMIntegralCurve_of_isMIntegralCurveOn` fed by a local Picard–Lindelöf solution),
        converted to a native everywhere-`HasDerivAt`;
      - the GROUP/COCYCLE law from `kuramoto_integralCurve_unique` (determinism);
      - JOINT CONTINUITY from Grönwall (x-Lipschitz, locally uniform) + t-Lipschitz (`‖φ̇‖ ≤ M`).
  • `kuramotoFlow_velocity K z` — the flow's velocity at `t = 0` is `−∇H z` (the gradient flow).
  • `kuramoto_converges_to_PLMs K x` — the ASCENT LAW, now UNCONDITIONAL: every ω-limit point of the
    real Kuramoto coherence dynamics is a phase-locked mode (`∇H = 0`). Proved by handing `kuramotoFlow`
    and `kuramotoFlow_velocity` to `kuramoto_lasalle` — its last hypothesis `hflow` is now discharged.

With this file, "Kuramoto coherence dynamics converge to phase-locked modes" is fully kernel-certified
end-to-end, with NO assumed dynamics and NO Flow taken on faith.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.KuramotoFlow

namespace Foundation.Rung0

open scoped Manifold
open Foundation.Meta Function Set Filter Topology

variable {n : ℕ} (K : Fin n → Fin n → ℝ)

local notation "E" => EuclideanSpace ℝ (Fin n)

/-! ### PART 1 — field smoothness, boundedness, and GLOBAL EXISTENCE -/

/-- The Kuramoto gradient field is `C^∞`: a finite sum of `sin`-of-coordinate-differences scaled by
fixed basis-difference vectors. -/
theorem kuramotoGrad_contDiff : ContDiff ℝ ⊤ (kuramotoGrad K) := by
  unfold kuramotoGrad
  apply ContDiff.sum; intro i _; apply ContDiff.sum; intro j _
  have hci : ContDiff ℝ ⊤ (fun x : EuclideanSpace ℝ (Fin n) => x i) := by
    simpa only [EuclideanSpace.coe_proj] using (EuclideanSpace.proj (𝕜:=ℝ) (ι:=Fin n) i).contDiff (n:=⊤)
  have hcj : ContDiff ℝ ⊤ (fun x : EuclideanSpace ℝ (Fin n) => x j) := by
    simpa only [EuclideanSpace.coe_proj] using (EuclideanSpace.proj (𝕜:=ℝ) (ι:=Fin n) j).contDiff (n:=⊤)
  exact ((contDiff_const.mul (Real.contDiff_sin.comp (hci.sub hcj))).smul
    (contDiff_const : ContDiff ℝ ⊤ (fun _ : EuclideanSpace ℝ (Fin n) =>
      EuclideanSpace.single i (1:ℝ) - EuclideanSpace.single j (1:ℝ))))

/-- The Kuramoto velocity field `−∇H` is `C^∞`. -/
theorem kuramotoField_contDiff : ContDiff ℝ ⊤ (kuramotoField K) := (kuramotoGrad_contDiff K).neg

/-- The Kuramoto velocity field as a section of the tangent bundle of `EuclideanSpace ℝ (Fin n)`. -/
noncomputable def kuramotoVField :
    (x : EuclideanSpace ℝ (Fin n)) → TangentSpace 𝓘(ℝ, EuclideanSpace ℝ (Fin n)) x :=
  fun x => kuramotoField K x

/-- The Kuramoto vector field is `C^1` as a map into the tangent bundle (needed for the integral-curve
existence machinery). -/
theorem kuramotoVField_contMDiff :
    ContMDiff 𝓘(ℝ, EuclideanSpace ℝ (Fin n)) (𝓘(ℝ, EuclideanSpace ℝ (Fin n))).tangent 1
      (fun x => (⟨x, kuramotoVField K x⟩ :
        TangentBundle 𝓘(ℝ, EuclideanSpace ℝ (Fin n)) (EuclideanSpace ℝ (Fin n)))) := by
  rw [contMDiff_vectorSpace_iff_contDiff]; exact (kuramotoField_contDiff K).of_le le_top

/-- The Kuramoto velocity field is GLOBALLY BOUNDED: `‖−∇H(x)‖ ≤ ∑ |K i j| ‖eᵢ − eⱼ‖`. Used both for
the uniform Picard–Lindelöf time interval (global existence) and for the t-Lipschitz bound (continuity). -/
theorem kuramotoField_bounded : ∃ L : ℝ, 0 ≤ L ∧ ∀ x, ‖kuramotoField K x‖ ≤ L := by
  refine ⟨∑ i, ∑ j, |K i j| * ‖(EuclideanSpace.single i (1:ℝ) - EuclideanSpace.single j (1:ℝ))‖, ?_, ?_⟩
  · exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => by positivity
  · intro x; rw [kuramotoField, kuramotoGrad, norm_neg]
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun i _ =>
      (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ => ?_))
    rw [norm_smul, Real.norm_eq_abs, abs_mul]
    exact mul_le_mul_of_nonneg_right (by
      calc |K i j| * |Real.sin (x i - x j)| ≤ |K i j| * 1 :=
            mul_le_mul_of_nonneg_left (Real.abs_sin_le_one _) (abs_nonneg _)
        _ = |K i j| := mul_one _) (norm_nonneg _)

/-- **GLOBAL EXISTENCE (manifold route).** Through every initial point there is a global integral curve
of the Kuramoto field. Built from a local Picard–Lindelöf solution on a uniform time interval
`(-ε, ε)` (ε = 1/(L+1) with `L` the field bound) and the integral-curve gluing lemma
`exists_isMIntegralCurve_of_isMIntegralCurveOn`. -/
theorem kuramoto_exists_global_integralCurve (x : EuclideanSpace ℝ (Fin n)) :
    ∃ γ : ℝ → EuclideanSpace ℝ (Fin n), γ 0 = x ∧ IsMIntegralCurve γ (kuramotoVField K) := by
  obtain ⟨C, hClip⟩ := kuramoto_field_lipschitz K
  obtain ⟨L, hL0, hLbd⟩ := kuramotoField_bounded K
  set Lnn : NNReal := ⟨L, hL0⟩ with hLnn
  set ε : ℝ := 1 / (L + 1) with hεdef
  have hLp1 : (0:ℝ) < L + 1 := by linarith
  have hεpos : 0 < ε := by rw [hεdef]; positivity
  refine exists_isMIntegralCurve_of_isMIntegralCurveOn (kuramotoVField_contMDiff K) hεpos ?_ x
  intro y
  have hPL : IsPicardLindelof (fun _ : ℝ => kuramotoField K) (tmin := -ε) (tmax := ε)
      ⟨0, by constructor <;> [exact neg_nonpos.mpr hεpos.le; exact hεpos.le]⟩ y (a:=1) (r:=0) Lnn C := by
    apply IsPicardLindelof.of_time_independent
    · intro z _; rw [hLnn]; exact hLbd z
    · exact hClip.lipschitzOnWith
    · have hcoe : (Lnn : ℝ) = L := rfl
      simp only [hcoe, sub_zero, sub_neg_eq_add, zero_add, max_self, NNReal.coe_zero, NNReal.coe_one]
      rw [hεdef, mul_one_div, div_le_iff₀ hLp1, one_mul]; linarith
  obtain ⟨γ, hγ0, hγderiv⟩ := IsPicardLindelof.exists_eq_forall_mem_Icc_hasDerivWithinAt₀ hPL
  refine ⟨γ, hγ0, ?_⟩
  intro t ht
  rw [hasMFDerivWithinAt_iff_hasFDerivWithinAt]
  have hda : HasDerivAt γ (kuramotoField K (γ t)) t :=
    (hγderiv t (Set.Ioo_subset_Icc_self ht)).hasDerivAt (Icc_mem_nhds ht.1 ht.2)
  have hd := hda.hasDerivWithinAt (s := Set.Ioo (-ε) ε)
  rw [hasDerivWithinAt_iff_hasFDerivWithinAt] at hd
  convert hd using 2

/-- **GLOBAL EXISTENCE as a native `HasDerivAt` everywhere.** Convert the manifold integral curve to a
plain `HasDerivAt` at every time. On `EuclideanSpace` the chart is trivial, so the manifold derivative
`HasMFDerivAt` is the ordinary `HasFDerivAt`, and `(1).smulRight v` is the `HasDerivAt` derivative `v`. -/
theorem kuramoto_exists_global_hasDerivAt (x : EuclideanSpace ℝ (Fin n)) :
    ∃ γ : ℝ → EuclideanSpace ℝ (Fin n), γ 0 = x ∧
      ∀ t, HasDerivAt γ (kuramotoField K (γ t)) t := by
  obtain ⟨γ, hγ0, hγic⟩ := kuramoto_exists_global_integralCurve K x
  refine ⟨γ, hγ0, fun t => ?_⟩
  have hmf : HasMFDerivAt 𝓘(ℝ, ℝ) 𝓘(ℝ, EuclideanSpace ℝ (Fin n)) γ t
      ((1 : ℝ →L[ℝ] ℝ).smulRight (kuramotoVField K (γ t))) := hγic t
  rw [hasMFDerivAt_iff_hasFDerivAt] at hmf
  have hd : HasDerivAt γ (((1 : ℝ →L[ℝ] ℝ).smulRight (kuramotoVField K (γ t))) 1) t :=
    hasFDerivAt_iff_hasDerivAt.mp hmf
  have happ : ((1 : ℝ →L[ℝ] ℝ).smulRight (kuramotoVField K (γ t))) 1 = kuramotoField K (γ t) := by
    rw [ContinuousLinearMap.smulRight_apply, ContinuousLinearMap.one_apply, one_smul]; rfl
  rwa [happ] at hd

/-- The Kuramoto solution operator: the canonical global trajectory through each initial point. -/
noncomputable def kuramotoSol (x : EuclideanSpace ℝ (Fin n)) : ℝ → EuclideanSpace ℝ (Fin n) :=
  Classical.choose (kuramoto_exists_global_hasDerivAt K x)

theorem kuramotoSol_zero (x : EuclideanSpace ℝ (Fin n)) : kuramotoSol K x 0 = x :=
  (Classical.choose_spec (kuramoto_exists_global_hasDerivAt K x)).1

theorem kuramotoSol_hasDerivAt (x : EuclideanSpace ℝ (Fin n)) (t : ℝ) :
    HasDerivAt (kuramotoSol K x) (kuramotoField K (kuramotoSol K x t)) t :=
  (Classical.choose_spec (kuramoto_exists_global_hasDerivAt K x)).2 t

/-! ### PART 2 — assembly into a `Flow`

The continuity helpers below pin down two constants from the analytic core:
`C` = the field's Lipschitz constant (from `kuramoto_field_lipschitz`), used in the Grönwall
x-bounds, and `M` = the field bound (from `kuramotoField_bounded`), used in the t-Lipschitz bound. -/

/-- A nonnegative Lipschitz constant `C` for the Kuramoto field, as a real number. -/
noncomputable def kField_C : ℝ := (Classical.choose (kuramoto_field_lipschitz K) : NNReal)

theorem kField_C_lip : LipschitzWith (kField_C K).toNNReal (kuramotoField K) := by
  have h := Classical.choose_spec (kuramoto_field_lipschitz K)
  rwa [kField_C, Real.toNNReal_coe]

theorem kField_C_nonneg : 0 ≤ kField_C K := (Classical.choose (kuramoto_field_lipschitz K)).2

/-- A field bound `M ≥ 0` for the Kuramoto field. -/
noncomputable def kField_M : ℝ := Classical.choose (kuramotoField_bounded K)

theorem kField_M_nonneg : 0 ≤ kField_M K := (Classical.choose_spec (kuramotoField_bounded K)).1

theorem kField_M_bound (x : EuclideanSpace ℝ (Fin n)) : ‖kuramotoField K x‖ ≤ kField_M K :=
  (Classical.choose_spec (kuramotoField_bounded K)).2 x

/-- **Forward Grönwall (anchored at 0).** On `[0, b]` the distance between two Kuramoto trajectories
grows no faster than `exp (C · t)`, `C` the field's Lipschitz constant. -/
theorem xbound_fwd (x y : EuclideanSpace ℝ (Fin n)) (b : ℝ) : ∀ t ∈ Icc (0:ℝ) b,
    dist (kuramotoSol K x t) (kuramotoSol K y t)
      ≤ dist (kuramotoSol K x 0) (kuramotoSol K y 0) * Real.exp (kField_C K * t) := by
  have hdiffX : Differentiable ℝ (kuramotoSol K x) := fun t => (kuramotoSol_hasDerivAt K x t).differentiableAt
  have hdiffY : Differentiable ℝ (kuramotoSol K y) := fun t => (kuramotoSol_hasDerivAt K y t).differentiableAt
  have hcontX : ContinuousOn (kuramotoSol K x) (Icc 0 b) := hdiffX.continuous.continuousOn
  have hcontY : ContinuousOn (kuramotoSol K y) (Icc 0 b) := hdiffY.continuous.continuousOn
  have h := dist_le_of_trajectories_ODE (v := fun _ : ℝ => kuramotoField K)
    (f := kuramotoSol K x) (g := kuramotoSol K y) (K := (kField_C K).toNNReal)
    (a := 0) (b := b) (δ := dist (kuramotoSol K x 0) (kuramotoSol K y 0))
    (fun _ => (kField_C_lip K))
    hcontX (fun t _ => (kuramotoSol_hasDerivAt K x t).hasDerivWithinAt)
    hcontY (fun t _ => (kuramotoSol_hasDerivAt K y t).hasDerivWithinAt)
    (le_refl _)
  intro t ht
  have ht' := h t ht
  rw [sub_zero, Real.coe_toNNReal (kField_C K) (kField_C_nonneg K)] at ht'
  exact ht'

/-- **t-Lipschitz bound.** Each trajectory is `M`-Lipschitz in time, `M` the field bound. -/
theorem t_lip (x : EuclideanSpace ℝ (Fin n)) :
    LipschitzWith (kField_M K).toNNReal (kuramotoSol K x) := by
  refine lipschitzWith_of_nnnorm_deriv_le
    (fun t => (kuramotoSol_hasDerivAt K x t).differentiableAt) (fun t => ?_)
  rw [(kuramotoSol_hasDerivAt K x t).deriv, ← NNReal.coe_le_coe, coe_nnnorm,
    Real.coe_toNNReal (kField_M K) (kField_M_nonneg K)]
  exact kField_M_bound K _

/-- **Two-sided x-bound.** For all `t`, `dist (Φ x t) (Φ y t) ≤ dist x y · exp (C |t|)`. Forward
Grönwall handles `t ≥ 0`; the reflection `s ↦ Φ z (−s)` (a trajectory of the negated field, same
Lipschitz `C`) handles `t < 0`. -/
theorem xbound_two_sided (x y : EuclideanSpace ℝ (Fin n)) (t : ℝ) :
    dist (kuramotoSol K x t) (kuramotoSol K y t) ≤ dist x y * Real.exp (kField_C K * |t|) := by
  rcases le_or_gt 0 t with ht | ht
  · have h := xbound_fwd K x y t t ⟨ht, le_refl t⟩
    rw [kuramotoSol_zero, kuramotoSol_zero] at h
    rwa [abs_of_nonneg ht]
  · -- Reflection: `Ψ z s := Φ z (-s)` solves `φ̇ = -field`, anchored at `0`.
    set g : EuclideanSpace ℝ (Fin n) → EuclideanSpace ℝ (Fin n) := fun w => -(kuramotoField K w) with hg
    -- the reflected field is Lipschitz with the same constant `C`.
    have hgLip : LipschitzWith (kField_C K).toNNReal g := by
      refine LipschitzWith.of_dist_le_mul (fun a c => ?_)
      have hb := (kField_C_lip K).dist_le_mul a c
      simpa only [hg, dist_neg_neg] using hb
    -- reflected trajectories.
    set Ψx : ℝ → EuclideanSpace ℝ (Fin n) := fun s => kuramotoSol K x (-s) with hΨx
    set Ψy : ℝ → EuclideanSpace ℝ (Fin n) := fun s => kuramotoSol K y (-s) with hΨy
    have hΨxd : ∀ s, HasDerivAt Ψx (g (Ψx s)) s := by
      intro s
      have h := (kuramotoSol_hasDerivAt K x (-s)).scomp s (hasDerivAt_neg s)
      simpa only [hΨx, hg, Function.comp_def, neg_one_smul] using h
    have hΨyd : ∀ s, HasDerivAt Ψy (g (Ψy s)) s := by
      intro s
      have h := (kuramotoSol_hasDerivAt K y (-s)).scomp s (hasDerivAt_neg s)
      simpa only [hΨy, hg, Function.comp_def, neg_one_smul] using h
    have hdiffX : Differentiable ℝ Ψx := fun s => (hΨxd s).differentiableAt
    have hdiffY : Differentiable ℝ Ψy := fun s => (hΨyd s).differentiableAt
    -- forward Grönwall on the reflected pair over `[0, -t]`.
    have hb : (0:ℝ) ≤ -t := by linarith
    have hgron := dist_le_of_trajectories_ODE (v := fun _ : ℝ => g)
      (f := Ψx) (g := Ψy) (K := (kField_C K).toNNReal)
      (a := 0) (b := -t) (δ := dist (Ψx 0) (Ψy 0))
      (fun _ => hgLip)
      hdiffX.continuous.continuousOn (fun s _ => (hΨxd s).hasDerivWithinAt)
      hdiffY.continuous.continuousOn (fun s _ => (hΨyd s).hasDerivWithinAt)
      (le_refl _)
    have hkey := hgron (-t) ⟨hb, le_refl _⟩
    rw [sub_zero, Real.coe_toNNReal (kField_C K) (kField_C_nonneg K)] at hkey
    -- evaluate: `Ψ· (-t) = Φ· t`, `Ψ· 0 = Φ· 0 = ·`.
    simp only [hΨx, hΨy, neg_neg, neg_zero, kuramotoSol_zero] at hkey
    rwa [abs_of_neg ht]

/-- **JOINT CONTINUITY** of `(t, x) ↦ Φ x t`. ε–δ: split via triangle into an x-perturbation
(controlled by `xbound_two_sided`, locally uniform in `t`) and a t-perturbation (controlled by
`t_lip`). -/
theorem joint_cont : Continuous (uncurry (fun t (x : EuclideanSpace ℝ (Fin n)) => kuramotoSol K x t)) := by
  rw [Metric.continuous_iff]
  rintro ⟨t₀, x₀⟩ ε hε
  have hMnn : 0 ≤ kField_M K := kField_M_nonneg K
  have hCnn : 0 ≤ kField_C K := kField_C_nonneg K
  set Eexp : ℝ := Real.exp (kField_C K * (|t₀| + 1)) with hEexp
  have hEexp_pos : 0 < Eexp := Real.exp_pos _
  have hM1_pos : (0:ℝ) < kField_M K + 1 := by linarith
  set δ : ℝ := min 1 (min (ε / (2 * Eexp)) (ε / (2 * (kField_M K + 1)))) with hδ
  have hδ_pos : 0 < δ := by
    rw [hδ]
    refine lt_min (by norm_num) (lt_min ?_ ?_)
    · positivity
    · positivity
  refine ⟨δ, hδ_pos, ?_⟩
  rintro ⟨t, x⟩ hdist
  -- unpack the product distance
  rw [Prod.dist_eq, max_lt_iff] at hdist
  obtain ⟨hdt, hdx⟩ := hdist
  -- the two δ-cap inequalities we will use
  have hδ_le1 : δ ≤ 1 := min_le_left _ _
  have hδ_le_x : δ ≤ ε / (2 * Eexp) := (min_le_right _ _).trans (min_le_left _ _)
  have hδ_le_t : δ ≤ ε / (2 * (kField_M K + 1)) := (min_le_right _ _).trans (min_le_right _ _)
  -- bound |t| ≤ |t₀| + 1
  have ht_abs : |t| ≤ |t₀| + 1 := by
    have hlt : |t - t₀| < 1 := by rw [← Real.dist_eq]; exact lt_of_lt_of_le hdt hδ_le1
    have hrev : |t| - |t₀| ≤ |t - t₀| := abs_sub_abs_le_abs_sub t t₀
    linarith
  -- target: dist (Φ x t) (Φ x₀ t₀) < ε.  Triangle through (Φ x₀ t).
  show dist (kuramotoSol K x t) (kuramotoSol K x₀ t₀) < ε
  have htri : dist (kuramotoSol K x t) (kuramotoSol K x₀ t₀)
      ≤ dist (kuramotoSol K x t) (kuramotoSol K x₀ t)
        + dist (kuramotoSol K x₀ t) (kuramotoSol K x₀ t₀) := dist_triangle _ _ _
  -- term 1: x-perturbation, controlled by xbound_two_sided
  have hterm1 : dist (kuramotoSol K x t) (kuramotoSol K x₀ t) ≤ ε / 2 := by
    have hb := xbound_two_sided K x x₀ t
    have hdxx : dist x x₀ < δ := hdx
    have hexp_le : Real.exp (kField_C K * |t|) ≤ Eexp := by
      rw [hEexp]
      exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left ht_abs hCnn)
    have h2 : dist x x₀ * Real.exp (kField_C K * |t|) ≤ δ * Eexp :=
      mul_le_mul hdxx.le hexp_le (Real.exp_pos _).le hδ_pos.le
    have h3 : δ * Eexp ≤ ε / 2 := by
      have hkey : δ * (2 * Eexp) ≤ ε := (le_div_iff₀ (by positivity)).mp hδ_le_x
      nlinarith [hEexp_pos, hkey]
    exact hb.trans (h2.trans h3)
  -- term 2: t-perturbation, controlled by t_lip
  have hterm2 : dist (kuramotoSol K x₀ t) (kuramotoSol K x₀ t₀) < ε / 2 := by
    have hlip := (t_lip K x₀).dist_le_mul t t₀
    rw [Real.coe_toNNReal (kField_M K) hMnn] at hlip
    have hdtt : dist t t₀ < δ := hdt
    have hML : kField_M K * dist t t₀ < (kField_M K + 1) * δ := by
      have hL : kField_M K * dist t t₀ ≤ kField_M K * δ :=
        mul_le_mul_of_nonneg_left hdtt.le hMnn
      have hR : kField_M K * δ < (kField_M K + 1) * δ := by nlinarith [hδ_pos]
      exact lt_of_le_of_lt hL hR
    have hfin : (kField_M K + 1) * δ ≤ ε / 2 := by
      have hkey : δ * (2 * (kField_M K + 1)) ≤ ε := (le_div_iff₀ (by positivity)).mp hδ_le_t
      nlinarith [hM1_pos, hkey]
    exact lt_of_lt_of_le (lt_of_le_of_lt hlip hML) hfin
  linarith [htri, hterm1, hterm2]

/-- **The global Kuramoto coherence flow.** The autonomous gradient flow `φ̇ = −∇H` packaged as a
genuine `Flow ℝ (EuclideanSpace ℝ (Fin n))`: joint continuity from `joint_cont`, the group/cocycle law
from determinism (`kuramoto_integralCurve_unique`), `map_zero` from `kuramotoSol_zero`. -/
noncomputable def kuramotoFlow : Flow ℝ (EuclideanSpace ℝ (Fin n)) where
  toFun := fun t x => kuramotoSol K x t
  cont' := joint_cont K
  map_add' := by
    intro s t x; show kuramotoSol K x (s + t) = kuramotoSol K (kuramotoSol K x t) s
    set γ₁ := fun u => kuramotoSol K x (u + t) with hγ₁
    set γ₂ := fun u => kuramotoSol K (kuramotoSol K x t) u with hγ₂
    have hd1 : ∀ u, HasDerivAt γ₁ (kuramotoField K (γ₁ u)) u := fun u => by
      simpa using (kuramotoSol_hasDerivAt K x (u + t)).comp_add_const u t
    have hd2 : ∀ u, HasDerivAt γ₂ (kuramotoField K (γ₂ u)) u := fun u =>
      kuramotoSol_hasDerivAt K (kuramotoSol K x t) u
    have heq0 : γ₁ 0 = γ₂ 0 := by simp [hγ₁, hγ₂, zero_add, kuramotoSol_zero]
    simpa using congrFun (kuramoto_integralCurve_unique K γ₁ γ₂ 0 hd1 hd2 heq0) s
  map_zero' := fun x => kuramotoSol_zero K x

/-- **The Kuramoto flow IS the gradient flow.** Its velocity at `t = 0` from every basepoint `z` is
`−∇H z`. -/
theorem kuramotoFlow_velocity (z : EuclideanSpace ℝ (Fin n)) :
    HasDerivAt (fun s => kuramotoFlow K s z) (-(kuramotoGrad K z)) 0 := by
  show HasDerivAt (fun s => kuramotoSol K z s) (-(kuramotoGrad K z)) 0
  have h := kuramotoSol_hasDerivAt K z 0
  rw [kuramotoSol_zero] at h
  simpa only [kuramotoField] using h

/-- **THE ASCENT LAW, UNCONDITIONAL.** Every ω-limit point of the real Kuramoto coherence dynamics is a
phase-locked mode (`∇H = 0`). The global `Flow` is constructed and its velocity discharges the last
hypothesis (`hflow`) of `kuramoto_lasalle`: "Kuramoto coherence dynamics converge to phase-locked
modes" is now fully kernel-certified with NO hypotheses. -/
theorem kuramoto_converges_to_PLMs (x : EuclideanSpace ℝ (Fin n)) :
    ∀ y ∈ omegaLimit atTop (kuramotoFlow K) {x}, kuramotoGrad K y = 0 :=
  kuramoto_lasalle K (kuramotoFlow K) x (kuramotoFlow_velocity K)

/-! ### Node records -/

def node_kuramoto_exists_global_hasDerivAt : NodeMeta :=
  { decl := ``kuramoto_exists_global_hasDerivAt, rung := 0, kind := .proven, root := .rooted,
    title := "Global existence for the Kuramoto field: through every initial point a trajectory with HasDerivAt γ (−∇H(γ t)) t for ALL t (manifold integral curve → native HasDerivAt)",
    paper := "mathlib exists_isMIntegralCurve_of_isMIntegralCurveOn + IsPicardLindelof; Ascent-law arc Stage 6 (global existence)" }

def node_kuramotoFlow_velocity : NodeMeta :=
  { decl := ``kuramotoFlow_velocity, rung := 0, kind := .proven, root := .rooted,
    title := "The constructed global Flow IS the Kuramoto gradient flow: velocity at t=0 is −∇H z (discharges kuramoto_lasalle's hflow)",
    paper := "kuramotoSol_hasDerivAt; Ascent-law arc Stage 6 (Flow construction)" }

def node_kuramoto_converges_to_PLMs : NodeMeta :=
  { decl := ``kuramoto_converges_to_PLMs, rung := 0, kind := .proven, root := .rooted,
    title := "Ascent law UNCONDITIONAL for the real Kuramoto system: coherence gradient flow ⇒ ω-limit ⊆ {∇H=0} (global Flow constructed; discharges kuramoto_lasalle's hflow)",
    paper := "kuramotoFlow + kuramotoFlow_velocity fed to kuramoto_lasalle; LT-02 Thm 6.1 (genuine, non-circular); Ascent-law arc Stage 6 capstone" }

end Foundation.Rung0
