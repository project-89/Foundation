/-
Rung 0 (substrate) — modified Bessel functions I₀, I₁ and the von Mises order parameter R₀,
built FROM SCRATCH (no axiom) via the integral representation native to this theory.

In the coherence-lattice program R₀(K) = I₁(K)/I₀(K) is not an opaque special function — it IS
the von Mises mean-resultant length: I₀ is the normalizer of the von Mises distribution and I₁/I₀
its mean cosine. So the faithful definition is the integral, and the identity the CLR gradient
flow rests on — d/dK log I₀(K) = R₀(K) — is a THEOREM (differentiate under the integral; I₀′=I₁),
not a postulate.

  I₀(K) = (1/π) ∫₀^π e^{K cos θ} dθ,   I₁(K) = (1/π) ∫₀^π e^{K cos θ} cos θ dθ,   R₀ = I₁/I₀.

This supplies the one library fact N-CLR-GRAD needs (`hasDerivAt_log_I0`) as kernel-certified Lean
rather than a labeled axiom. (mathlib has no modified-Bessel API; this is upstream-able.)
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Bessel
open Real intervalIntegral MeasureTheory Filter Topology Foundation.Meta

/-- Modified Bessel `I₀` via the von Mises integral (the distribution's normalizer). -/
noncomputable def I0 (K : ℝ) : ℝ := (1 / π) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ)
/-- Modified Bessel `I₁` via the von Mises integral (integrand `e^{K cosθ} cos θ`). -/
noncomputable def I1 (K : ℝ) : ℝ := (1 / π) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ
/-- The von Mises order parameter / mean resultant `R₀(K) = I₁(K)/I₀(K)`. -/
noncomputable def R0 (K : ℝ) : ℝ := I1 K / I0 K

/-- `I₀(K) > 0`: the integrand `e^{K cos θ}` is strictly positive and `0 < π`. -/
theorem I0_pos (K : ℝ) : 0 < I0 K := by
  have hc : Continuous fun θ => Real.exp (K * Real.cos θ) := by fun_prop
  have hpos : 0 < ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) :=
    intervalIntegral.intervalIntegral_pos_of_pos_on
      (hc.intervalIntegrable _ _) (fun x _ => Real.exp_pos _) pi_pos
  have hπ : (0:ℝ) < 1 / π := by positivity
  exact mul_pos hπ hpos

/-- **Differentiate under the integral**: `I₀′(K) = I₁(K)`. -/
theorem hasDerivAt_I0 (K : ℝ) : HasDerivAt I0 (I1 K) K := by
  have cexp : ∀ x : ℝ, Continuous fun θ => Real.exp (x * Real.cos θ) := fun x => by fun_prop
  have hF_meas : ∀ᶠ x in 𝓝 K,
      AEStronglyMeasurable (fun θ => Real.exp (x * Real.cos θ))
        (volume.restrict (Set.uIoc (0:ℝ) π)) :=
    Filter.Eventually.of_forall fun x => (cexp x).aestronglyMeasurable
  have hF_int : IntervalIntegrable (fun θ => Real.exp (K * Real.cos θ)) volume 0 π :=
    (cexp K).intervalIntegrable _ _
  have hF'_meas : AEStronglyMeasurable (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ)
      (volume.restrict (Set.uIoc (0:ℝ) π)) :=
    (by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ).aestronglyMeasurable
  have h_bound : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0:ℝ) π → ∀ x ∈ Metric.ball K 1,
      ‖Real.exp (x * Real.cos θ) * Real.cos θ‖ ≤ Real.exp (|K| + 1) := by
    refine ae_of_all _ fun θ _hθ x hx => ?_
    have hb : |x - K| < 1 := by have h := hx; rw [Metric.mem_ball, Real.dist_eq] at h; exact h
    have hxK : |x| ≤ |K| + 1 := by
      have h1 : |x| - |K| ≤ |x - K| := abs_sub_abs_le_abs_sub x K
      linarith
    have hxcos : x * Real.cos θ ≤ |K| + 1 := by
      have h2 : x * Real.cos θ ≤ |x| := by
        calc x * Real.cos θ ≤ |x * Real.cos θ| := le_abs_self _
          _ = |x| * |Real.cos θ| := abs_mul _ _
          _ ≤ |x| * 1 := mul_le_mul_of_nonneg_left (Real.abs_cos_le_one θ) (abs_nonneg _)
          _ = |x| := mul_one _
      linarith
    rw [Real.norm_eq_abs, abs_mul, abs_of_pos (Real.exp_pos _)]
    calc Real.exp (x * Real.cos θ) * |Real.cos θ|
        ≤ Real.exp (x * Real.cos θ) * 1 :=
          mul_le_mul_of_nonneg_left (Real.abs_cos_le_one θ) (le_of_lt (Real.exp_pos _))
      _ = Real.exp (x * Real.cos θ) := mul_one _
      _ ≤ Real.exp (|K| + 1) := Real.exp_le_exp.mpr hxcos
  have h_diff : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0:ℝ) π → ∀ x ∈ Metric.ball K 1,
      HasDerivAt (fun x => Real.exp (x * Real.cos θ)) (Real.exp (x * Real.cos θ) * Real.cos θ) x := by
    refine ae_of_all _ fun θ _hθ x _ => ?_
    simpa only [one_mul, id_eq] using (((hasDerivAt_id x).mul_const (Real.cos θ)).exp)
  have key := intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := fun x θ => Real.exp (x * Real.cos θ))
    (F' := fun x θ => Real.exp (x * Real.cos θ) * Real.cos θ)
    (bound := fun _ => Real.exp (|K| + 1)) (a := 0) (b := π) (x₀ := K) (s := Metric.ball K 1)
    (Metric.ball_mem_nhds K one_pos) hF_meas hF_int hF'_meas h_bound
    _root_.intervalIntegrable_const h_diff
  have hfin := key.2.const_mul (1 / π)
  unfold I0 I1
  exact hfin

/-- **The CLR gradient-flow identity** (N-CLR-GRAD's load-bearing fact):
`d/dK log I₀(K) = I₁(K)/I₀(K) = R₀(K)`. This is what makes the bulk Shannon CLR equal to `−∇_K V`
for the von Mises potential `V(K) = η[−log I₀(K) + K²/r]` — proven, not axiomatized. -/
theorem hasDerivAt_log_I0 (K : ℝ) : HasDerivAt (fun k => Real.log (I0 k)) (R0 K) K := by
  have h := (Real.hasDerivAt_log (I0_pos K).ne').comp K (hasDerivAt_I0 K)
  have heq : (I0 K)⁻¹ * I1 K = R0 K := by rw [R0, div_eq_inv_mul]
  rw [← heq]
  exact h

/-- Node record (unforgeable DAG entry). -/
def node_bessel_grad : NodeMeta :=
  { decl := ``hasDerivAt_log_I0, rung := 0, kind := .proven, root := .mathematics,
    title := "von Mises Bessel-ratio identity: d/dK log I₀(K) = R₀(K) = I₁/I₀ (CLR gradient flow)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §3 (A_K); LT-60 / α-paper §2.1" }

end Foundation.Bessel
