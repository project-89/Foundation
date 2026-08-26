/-
Rung 0 (substrate) -- a quantitative, conditional PLM basin.

This file deliberately starts after the two genuinely geometric premises have been supplied:

* a UNIFORM strong-monotonicity constant `mu > 0` for the gradient on a set `C`; and
* forward invariance of `C` under the stated flow.

Neither premise is inferred from pointwise Hessian positivity.  In particular, the grounded-
Laplacian theorem at one phase configuration does not by itself provide a common `mu` on a
neighbourhood, and it does not prove that trajectories cannot leave that neighbourhood.

Under those explicit premises, squared distance to a critical center obeys the differential
inequality `q' <= -2*mu*q`.  Scalar Gronwall then gives exponential contraction, actual point
convergence, and a singleton omega-limit.  The restricted-Kuramoto wrapper discharges only the
velocity premise.  Its state space is the supplied restricted-coordinate space; interpreting that
space as a gauge quotient or an isometric gauge slice remains a separate bridge.
-/
import Mathlib
import Foundation.Rung0_Substrate.RestrictedKuramotoFlow

namespace Foundation.Rung0

open Function Set Filter Topology InnerProductSpace
open scoped RealInnerProductSpace

variable {F : Type*}
  [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]

/-- Uniform strong monotonicity of a gradient field on `C`, with explicit modulus `mu`.
Unlike `StrictMonoGradOn`, this binder carries the quantitative debt needed for a rate. -/
def StrongMonoGradOn (mu : ℝ) (g : F → F) (C : Set F) : Prop :=
  ∀ ⦃x : F⦄, x ∈ C → ∀ ⦃y : F⦄, y ∈ C →
    mu * ‖x - y‖ ^ 2 ≤ ⟪g x - g y, x - y⟫_ℝ

/-- Positive-modulus strong monotonicity implies the existing qualitative strict-monotonicity
binder.  This is only a compatibility bridge; it does not manufacture a modulus from strictness. -/
theorem StrongMonoGradOn.strictMonoGradOn
    {mu : ℝ} {g : F → F} {C : Set F}
    (hmono : StrongMonoGradOn mu g C) (hmu : 0 < mu) :
    StrictMonoGradOn g C := by
  intro x hx y hy hxy
  have hnorm : 0 < ‖x - y‖ := norm_pos_iff.mpr (sub_ne_zero.mpr hxy)
  have hsq : 0 < ‖x - y‖ ^ 2 := pow_pos hnorm _
  exact (mul_pos hmu hsq).trans_le (hmono hx hy)

/-- The complete conditional data for a stable PLM basin.  `velocityAtZero` identifies `phi` as
the negative-gradient flow; the flow law propagates it to every time.  `forwardInvariant` and the
uniform modulus are independent premises, not consequences hidden in the constructor. -/
structure StrongPLMBasin
    (phi : Flow ℝ F) (g : F → F) (C : Set F) (center : F) (mu : ℝ) : Prop where
  rate_pos : 0 < mu
  center_mem : center ∈ C
  center_critical : g center = 0
  strongMono : StrongMonoGradOn mu g C
  forwardInvariant : IsForwardInvariant phi C
  velocityAtZero : ∀ z, HasDerivAt (fun s ↦ phi s z) (-(g z)) 0

/-- The squared-distance derivative along the flow, before applying the basin inequality. -/
theorem StrongPLMBasin.hasDerivAt_sqDistToCenter
    {phi : Flow ℝ F} {g : F → F} {C : Set F} {center : F} {mu : ℝ}
    (B : StrongPLMBasin phi g C center mu) (x : F) (t : ℝ) :
    HasDerivAt (fun s ↦ ‖phi s x - center‖ ^ 2)
      (2 * ⟪phi t x - center, -(g (phi t x))⟫_ℝ) t := by
  simpa using
    ((flow_gradientVelocity phi B.velocityAtZero x t).sub_const center).norm_sq

/-- Inside the forward-invariant basin, squared distance to the critical center pays the uniform
decay debt `q' <= -2*mu*q`. -/
theorem StrongPLMBasin.sqDistVelocity_le
    {phi : Flow ℝ F} {g : F → F} {C : Set F} {center : F} {mu : ℝ}
    (B : StrongPLMBasin phi g C center mu) {x : F} (hx : x ∈ C)
    {t : ℝ} (ht : 0 ≤ t) :
    2 * ⟪phi t x - center, -(g (phi t x))⟫_ℝ
      ≤ (-2 * mu) * ‖phi t x - center‖ ^ 2 := by
  have hxt : phi t x ∈ C := B.forwardInvariant ht hx
  have hmono := B.strongMono hxt B.center_mem
  rw [B.center_critical, sub_zero] at hmono
  have hinner : ⟪phi t x - center, -(g (phi t x))⟫_ℝ
      = -⟪g (phi t x), phi t x - center⟫_ℝ := by
    calc
      ⟪phi t x - center, -(g (phi t x))⟫_ℝ
          = -⟪phi t x - center, g (phi t x)⟫_ℝ := by simp
      _ = -⟪g (phi t x), phi t x - center⟫_ℝ := by rw [real_inner_comm]
  rw [hinner]
  nlinarith

/-- Squared exponential contraction to the nominated PLM center. -/
theorem StrongPLMBasin.sqNorm_sub_center_le_exp
    {phi : Flow ℝ F} {g : F → F} {C : Set F} {center : F} {mu : ℝ}
    (B : StrongPLMBasin phi g C center mu) {x : F} (hx : x ∈ C)
    {t : ℝ} (ht : 0 ≤ t) :
    ‖phi t x - center‖ ^ 2 ≤
      ‖x - center‖ ^ 2 * Real.exp ((-2 * mu) * t) := by
  let q : ℝ → ℝ := fun s ↦ ‖phi s x - center‖ ^ 2
  let q' : ℝ → ℝ := fun s ↦ 2 * ⟪phi s x - center, -(g (phi s x))⟫_ℝ
  have hq : ∀ s, HasDerivAt q (q' s) s := by
    intro s
    simpa [q, q'] using B.hasDerivAt_sqDistToCenter x s
  have hqcont : Continuous q :=
    continuous_iff_continuousAt.mpr fun s ↦ (hq s).continuousAt
  have hbound : ∀ s ∈ Ico (0 : ℝ) t, q' s ≤ (-2 * mu) * q s + 0 := by
    intro s hs
    simpa [q, q'] using B.sqDistVelocity_le hx hs.1
  have hgronwall := le_gronwallBound_of_liminf_deriv_right_le
    (f := q) (f' := q') (δ := q 0) (K := -2 * mu) (ε := 0)
    (a := 0) (b := t) hqcont.continuousOn
    (fun s _hs r hr ↦
      ((hq s).hasDerivWithinAt (s := Ici s)).liminf_right_slope_le hr)
    (le_refl (q 0)) hbound
  have htbound := hgronwall t ⟨ht, le_rfl⟩
  simpa [q, gronwallBound_ε0] using htbound

/-- Exponential contraction in the metric of the supplied state space. -/
theorem StrongPLMBasin.dist_to_center_le_exp
    {phi : Flow ℝ F} {g : F → F} {C : Set F} {center : F} {mu : ℝ}
    (B : StrongPLMBasin phi g C center mu) {x : F} (hx : x ∈ C)
    {t : ℝ} (ht : 0 ≤ t) :
    dist (phi t x) center ≤
      Real.exp (-mu * t) * dist x center := by
  rw [dist_eq_norm, dist_eq_norm]
  refine (sq_le_sq₀ (norm_nonneg _) (mul_nonneg (Real.exp_pos _).le (norm_nonneg _))).mp ?_
  calc
    ‖phi t x - center‖ ^ 2
        ≤ ‖x - center‖ ^ 2 * Real.exp ((-2 * mu) * t) :=
          B.sqNorm_sub_center_le_exp hx ht
    _ = (Real.exp (-mu * t) * ‖x - center‖) ^ 2 := by
      have hexp : Real.exp ((-2 * mu) * t) = (Real.exp (-mu * t)) ^ 2 := by
        rw [pow_two, ← Real.exp_add]
        congr 1
        ring
      rw [hexp, mul_pow]
      ring

/-- Every trajectory admitted by the basin converges to the nominated PLM center. -/
theorem StrongPLMBasin.tendsto_center
    {phi : Flow ℝ F} {g : F → F} {C : Set F} {center : F} {mu : ℝ}
    (B : StrongPLMBasin phi g C center mu) {x : F} (hx : x ∈ C) :
    Tendsto (fun t ↦ phi t x) atTop (𝓝 center) := by
  rw [tendsto_iff_dist_tendsto_zero]
  have hlinear : Tendsto (fun t : ℝ ↦ (-mu) * t) atTop atBot :=
    tendsto_id.const_mul_atTop_of_neg (neg_lt_zero.mpr B.rate_pos)
  have hmajorant : Tendsto
      (fun t : ℝ ↦ Real.exp (-mu * t) * dist x center) atTop (𝓝 0) := by
    simpa using (Real.tendsto_exp_atBot.comp hlinear).mul_const (dist x center)
  refine squeeze_zero' (Eventually.of_forall fun _ ↦ dist_nonneg) ?_ hmajorant
  filter_upwards [eventually_ge_atTop (0 : ℝ)] with t ht
  exact B.dist_to_center_le_exp hx ht

/-- Point convergence upgrades the prior omega-limit inclusion to an exact singleton. -/
theorem StrongPLMBasin.omegaLimit_eq_singleton
    {phi : Flow ℝ F} {g : F → F} {C : Set F} {center : F} {mu : ℝ}
    (B : StrongPLMBasin phi g C center mu) {x : F} (hx : x ∈ C) :
    omegaLimit atTop phi {x} = {center} := by
  apply Set.Subset.antisymm
  · intro y hy
    have hycp : MapClusterPt y atTop (fun t ↦ phi t x) :=
      (mem_omegaLimit_singleton_iff_mapClusterPt atTop phi x y).mp hy
    have hconv := B.tendsto_center hx
    have hycenter : y = center := by
      by_contra hne
      obtain ⟨U, V, hUo, hVo, hyU, hcV, hUV⟩ := t2_separation hne
      have hfreq : ∃ᶠ t in atTop, phi t x ∈ U :=
        hycp.frequently (hUo.mem_nhds hyU)
      have hevent : ∀ᶠ t in atTop, phi t x ∈ V :=
        hconv.eventually (hVo.mem_nhds hcV)
      obtain ⟨t, htU, htV⟩ := (hfreq.and_eventually hevent).exists
      exact Set.disjoint_left.mp hUV htU htV
    simpa [hycenter]
  · intro y hy
    have hycenter : y = center := by simpa using hy
    subst y
    exact (mem_omegaLimit_singleton_iff_mapClusterPt atTop phi x center).mpr
      (B.tendsto_center hx).mapClusterPt

/-! ### Restricted Kuramoto instantiation

The following wrapper discharges the exact-flow premise.  It does not claim that `L` is an
isometric gauge section; contraction is measured in the supplied `Fin m` coordinate space.
-/

section RestrictedKuramoto

variable {n m : ℕ}
local notation "E" => EuclideanSpace ℝ (Fin n)
local notation "G" => EuclideanSpace ℝ (Fin m)

/-- The strong-basin proposition for the already-constructed restricted Kuramoto flow. -/
def RestrictedKuramotoStrongPLMBasin
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : G →L[ℝ] E)
    (C : Set G) (center : G) (mu : ℝ) : Prop :=
  StrongPLMBasin (restrictedKuramotoFlow K e₀ L)
    (restrictedGrad (kuramotoGrad K) e₀ L) C center mu

/-- Build a restricted-Kuramoto basin once the genuinely geometric premises are supplied. -/
theorem restrictedKuramotoStrongPLMBasin_of
    (K : Fin n → Fin n → ℝ) (e₀ : E) (L : G →L[ℝ] E)
    (C : Set G) (center : G) (mu : ℝ)
    (hmu : 0 < mu) (hcenter : center ∈ C)
    (hcritical : restrictedGrad (kuramotoGrad K) e₀ L center = 0)
    (hmono : StrongMonoGradOn mu (restrictedGrad (kuramotoGrad K) e₀ L) C)
    (hforward : IsForwardInvariant (restrictedKuramotoFlow K e₀ L) C) :
    RestrictedKuramotoStrongPLMBasin K e₀ L C center mu := by
  refine
    { rate_pos := hmu
      center_mem := hcenter
      center_critical := hcritical
      strongMono := hmono
      forwardInvariant := hforward
      velocityAtZero := ?_ }
  intro z
  exact restrictedKuramotoFlow_velocity K e₀ L z

end RestrictedKuramoto

end Foundation.Rung0
