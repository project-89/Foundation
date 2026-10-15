/-
Rung 0 (substrate) — the von Mises order-parameter derivative  R₀′(K) = 1 − R₀(K)² − R₀(K)/K,
built from scratch (no axiom), continuing `Bessel.lean`.

This is the companion the repulsion node (N-CLR-REPEL) needs: with R₀′ in hand, the bulk-CLR
fixed-point slope `R₀′ − 2/r` is an honest analytic object (its sign at the imported `2/π` is the
numeric cert `certs/clr_repulsion/repel_cert.py`, which agrees with this formula to 1.4e-9).

Proof chain (all kernel-certified, no axiom):
  I₁′(K) = (1/π)∫₀^π e^{K cosθ} cos²θ            (differentiate under the integral)
         = I₀(K) − I₁(K)/K                        (cos² = 1 − sin², + integration by parts:
                                                   ∫ e^{K cosθ} sin²θ = (1/K)∫ e^{K cosθ} cosθ,
                                                   boundary vanishes since sin 0 = sin π = 0)
  R₀′    = (I₁′·I₀ − I₁·I₀′)/I₀²  =  1 − R₀² − R₀/K   (quotient rule, with I₀′ = I₁)
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel

namespace Foundation.Bessel
open Real intervalIntegral MeasureTheory Filter Topology Foundation.Meta

/-- Differentiate `I₁` under the integral: `d/dK (1/π)∫ e^{K cosθ} cosθ = (1/π)∫ e^{K cosθ} cos²θ`. -/
private theorem hasDerivAt_I1_integral (K : ℝ) :
    HasDerivAt (fun x => ∫ θ in (0:ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos θ)
      (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2) K := by
  have cF : ∀ x : ℝ, Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos θ := fun x => by fun_prop
  have hF_meas : ∀ᶠ x in 𝓝 K,
      AEStronglyMeasurable (fun θ => Real.exp (x * Real.cos θ) * Real.cos θ)
        (volume.restrict (Set.uIoc (0:ℝ) π)) :=
    Filter.Eventually.of_forall fun x => (cF x).aestronglyMeasurable
  have hF_int : IntervalIntegrable (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ) volume 0 π :=
    (cF K).intervalIntegrable _ _
  have hF'_meas : AEStronglyMeasurable (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ ^ 2)
      (volume.restrict (Set.uIoc (0:ℝ) π)) :=
    (by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ ^ 2).aestronglyMeasurable
  have h_bound : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0:ℝ) π → ∀ x ∈ Metric.ball K 1,
      ‖Real.exp (x * Real.cos θ) * Real.cos θ ^ 2‖ ≤ Real.exp (|K| + 1) := by
    refine ae_of_all _ fun θ _ x hx => ?_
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
    have hc2 : Real.cos θ ^ 2 ≤ 1 := by nlinarith [Real.neg_one_le_cos θ, Real.cos_le_one θ]
    rw [Real.norm_eq_abs, abs_mul, abs_of_pos (Real.exp_pos _), abs_of_nonneg (sq_nonneg _)]
    calc Real.exp (x * Real.cos θ) * Real.cos θ ^ 2
        ≤ Real.exp (x * Real.cos θ) * 1 :=
          mul_le_mul_of_nonneg_left hc2 (le_of_lt (Real.exp_pos _))
      _ = Real.exp (x * Real.cos θ) := mul_one _
      _ ≤ Real.exp (|K| + 1) := Real.exp_le_exp.mpr hxcos
  have h_diff : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0:ℝ) π → ∀ x ∈ Metric.ball K 1,
      HasDerivAt (fun x => Real.exp (x * Real.cos θ) * Real.cos θ)
        (Real.exp (x * Real.cos θ) * Real.cos θ ^ 2) x := by
    refine ae_of_all _ fun θ _ x _ => ?_
    simpa only [one_mul, id_eq, pow_two, mul_assoc] using
      ((((hasDerivAt_id x).mul_const (Real.cos θ)).exp).mul_const (Real.cos θ))
  have key := intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := fun x θ => Real.exp (x * Real.cos θ) * Real.cos θ)
    (F' := fun x θ => Real.exp (x * Real.cos θ) * Real.cos θ ^ 2)
    (bound := fun _ => Real.exp (|K| + 1)) (a := 0) (b := π) (x₀ := K) (s := Metric.ball K 1)
    (Metric.ball_mem_nhds K one_pos) hF_meas hF_int hF'_meas h_bound
    _root_.intervalIntegrable_const h_diff
  exact key.2

/-- Integration by parts: `∫₀^π e^{K cosθ} sin²θ = (1/K) ∫₀^π e^{K cosθ} cosθ` (boundary term
vanishes since `sin 0 = sin π = 0`). -/
private theorem ibp_sin_sq (K : ℝ) (hK : K ≠ 0) :
    ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.sin θ ^ 2
      = (1 / K) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ := by
  have hu : ∀ θ ∈ Set.uIcc (0:ℝ) π, HasDerivAt Real.sin (Real.cos θ) θ :=
    fun θ _ => Real.hasDerivAt_sin θ
  have hv : ∀ θ ∈ Set.uIcc (0:ℝ) π,
      HasDerivAt (fun θ => -(1 / K) * Real.exp (K * Real.cos θ))
        (Real.sin θ * Real.exp (K * Real.cos θ)) θ := by
    intro θ _
    have he : HasDerivAt (fun θ => Real.exp (K * Real.cos θ))
        (Real.exp (K * Real.cos θ) * (K * -Real.sin θ)) θ :=
      ((Real.hasDerivAt_cos θ).const_mul K).exp
    have h := he.const_mul (-(1 / K))
    convert h using 1
    field_simp
  have hu' : IntervalIntegrable Real.cos volume 0 π := Real.continuous_cos.intervalIntegrable _ _
  have hv' : IntervalIntegrable (fun θ => Real.sin θ * Real.exp (K * Real.cos θ)) volume 0 π :=
    (by fun_prop : Continuous fun θ => Real.sin θ * Real.exp (K * Real.cos θ)).intervalIntegrable _ _
  have hibp := intervalIntegral.integral_mul_deriv_eq_deriv_mul hu hv hu' hv'
  simp only [Real.sin_pi, Real.sin_zero, zero_mul, sub_zero, zero_sub] at hibp
  -- hibp : ∫ sinθ*(sinθ*exp) = -∫ cosθ*(-(1/K)*exp)
  rw [show (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.sin θ ^ 2)
        = ∫ θ in (0:ℝ)..π, Real.sin θ * (Real.sin θ * Real.exp (K * Real.cos θ)) from
      intervalIntegral.integral_congr (fun θ _ => by ring)]
  rw [hibp, ← intervalIntegral.integral_neg, ← intervalIntegral.integral_const_mul]
  exact intervalIntegral.integral_congr (fun θ _ => by ring)

/-- `I₁′(K) = I₀(K) − I₁(K)/K`  (the modified-Bessel recurrence, proven via IBP). -/
theorem hasDerivAt_I1 (K : ℝ) (hK : K ≠ 0) : HasDerivAt I1 (I0 K - I1 K / K) K := by
  have hval : (1 / π) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2
      = I0 K - I1 K / K := by
    have hsplit : ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2
        = (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ))
          - ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.sin θ ^ 2 := by
      rw [← intervalIntegral.integral_sub
        ((by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ)).intervalIntegrable _ _)
        ((by fun_prop : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.sin θ ^ 2).intervalIntegrable _ _)]
      refine intervalIntegral.integral_congr (fun θ _ => ?_)
      have hcs : Real.cos θ ^ 2 = 1 - Real.sin θ ^ 2 := by
        have := Real.sin_sq_add_cos_sq θ; linarith
      simp only [hcs]; ring
    rw [hsplit, ibp_sin_sq K hK]
    simp only [I0, I1]
    field_simp
  rw [← hval]
  unfold I1
  exact (hasDerivAt_I1_integral K).const_mul (1 / π)

/-- **The von Mises order-parameter derivative**: `R₀′(K) = 1 − R₀(K)² − R₀(K)/K`. Built from
scratch (no axiom). This is the companion identity for the bulk-CLR fixed-point slope. -/
theorem hasDerivAt_R0 (K : ℝ) (hK : K ≠ 0) :
    HasDerivAt R0 (1 - R0 K ^ 2 - R0 K / K) K := by
  have hI0ne : I0 K ≠ 0 := (I0_pos K).ne'
  have h := (hasDerivAt_I1 K hK).div (hasDerivAt_I0 K) hI0ne
  have heq : ((I0 K - I1 K / K) * I0 K - I1 K * I1 K) / I0 K ^ 2
      = 1 - R0 K ^ 2 - R0 K / K := by
    unfold R0; field_simp; ring
  rw [← heq]
  exact h

/-- Node record (unforgeable DAG entry). -/
def node_bessel_R0_deriv : NodeMeta :=
  { decl := ``hasDerivAt_R0, rung := 0, kind := .proven, root := .mathematics,
    title := "von Mises R₀′(K) = 1 − R₀² − R₀/K (Bessel recurrence via IBP; companion for N-CLR-REPEL)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §3; certs/clr_repulsion/repel_cert.py" }

end Foundation.Bessel
