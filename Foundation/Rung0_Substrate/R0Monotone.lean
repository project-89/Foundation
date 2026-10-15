/-
Rung 0 (substrate) — STRICT MONOTONICITY of the von Mises order parameter:
  R₀′(K) = 1 − R₀(K)² − R₀(K)/K > 0   for K > 0,   and   R₀ strictly monotone on [0, ∞).

THE PHYSICS. χ = dR₀/dK is the susceptibility (LT-57 Thm 3.5, `susceptibility_eq`); its
POSITIVITY is what makes the order parameter an invertible dial: `a* = R₀⁻¹(r)` is well-defined —
the Lean prerequisite of T5 (amplitude = precision; `docs/LEARNING_THERMODYNAMICS_2026-07-02.md`
§3-T5: stationarity of F gives the fixed point `a* = R₀⁻¹(r)`, which needs R₀ injective).

THE PROOF (variance route — the derivative IS a von Mises variance). Let
  I2c(K) = (1/π)∫₀^π e^{K cosθ} cos²θ dθ        (second cosine moment; = I₁′ in INTEGRAL form,
                                                  valid at EVERY K — no IBP, so no K ≠ 0).
Quotient rule with the integral-form I₁′ = I2c and I₀′ = I₁ gives
  R₀′ = (I2c·I₀ − I₁²)/I₀² = (I2c − R₀²·I₀)/I₀,
and the unnormalized von Mises VARIANCE of cos θ expands (I₁ = R₀·I₀) as
  ∫₀^π e^{K cosθ}(cosθ − R₀)² dθ = π(I2c − 2R₀·I₁ + R₀²·I₀) = π(I2c − R₀²·I₀),
so R₀′ = Variance/(π·I₀²). The variance is STRICTLY positive for K > 0: split at 3π/4 — the
lower piece is nonnegative (nonneg integrand), and on (3π/4, π) we have cos θ < 0 < R₀(K)
(the latter from `I1_pos`), so (cosθ − R₀)² > 0 strictly (this is the same split-and-sign
technique as `I1_pos`'s reflection proof in EntropySpectrum.lean). Finally the TWO derivative
values — `hasDerivAt_R0`'s `1 − R₀² − R₀/K` (IBP route, BesselDeriv.lean) and the quotient-rule
value here — must coincide by `HasDerivAt.unique`, which transfers the positivity.

Packaging: `StrictMonoOn R0 (Set.Ici 0)` via `strictMonoOn_of_deriv_pos` — continuity on all of
[0, ∞) is `continuous_R0` (EntropySpectrum.lean), and derivative positivity is only demanded on
the INTERIOR `Ioi 0`, exactly where `R0_deriv_pos` lives. So the closed-endpoint packaging lands.

HONEST STATUS: `proven` (kernel-certified, no axiom beyond the blessed three, no sorry).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.EntropySpectrum

namespace Foundation.Bessel
open Real intervalIntegral MeasureTheory Filter Topology Foundation.Meta

/-- Second cosine moment of the (unnormalized) von Mises weight:
`I2c(K) = (1/π)∫₀^π e^{K cosθ} cos²θ dθ`. This is `I₁′(K)` in INTEGRAL form (before integration
by parts), so it exists at every `K` including `0`. Classically `I2c = (I₀ + I₂)/2`. -/
noncomputable def I2c (K : ℝ) : ℝ :=
  (1 / π) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2

/-- Differentiate `I₁` under the integral (dominated convergence; verbatim adaptation of the
private lemma in `BesselDeriv.lean` — needs no `K ≠ 0`, only the IBP step does). -/
private theorem hasDerivAt_I1_integral (K : ℝ) :
    HasDerivAt (fun x => ∫ θ in (0:ℝ)..π, Real.exp (x * Real.cos θ) * Real.cos θ)
      (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2) K := by
  have cF : ∀ x : ℝ, Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos θ := fun x => by
    fun_prop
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

/-- `I₁′(K) = I2c(K)` — the second-moment (integral) form of the `I₁` derivative, valid at every
`K` (no `K ≠ 0`, unlike the IBP form `hasDerivAt_I1`). -/
theorem hasDerivAt_I1_second_moment (K : ℝ) : HasDerivAt I1 (I2c K) K := by
  have h := (hasDerivAt_I1_integral K).const_mul (1 / π)
  unfold I1 I2c
  exact h

/-- The numerator gap of the quotient-rule derivative IS the (π-normalized, unnormalized-weight)
von Mises variance of `cos θ`:
`I2c − R₀²·I₀ = (1/π)∫₀^π e^{K cosθ}(cosθ − R₀)² dθ` (expand the square; `I₁ = R₀·I₀`). -/
private theorem gap_eq_variance (K : ℝ) :
    I2c K - R0 K ^ 2 * I0 K
      = (1 / π) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2 := by
  have hπ : (π : ℝ) ≠ 0 := Real.pi_ne_zero
  have h0 : I0 K ≠ 0 := (I0_pos K).ne'
  have hI1R0 : I1 K = R0 K * I0 K := by
    unfold R0
    field_simp
  have c_sq : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ ^ 2 := by fun_prop
  have c_cos : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ := by fun_prop
  have c_exp : Continuous fun θ => Real.exp (K * Real.cos θ) := by fun_prop
  -- expand the square pointwise
  have hexpand : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2)
      = ∫ θ in (0:ℝ)..π,
          (Real.exp (K * Real.cos θ) * Real.cos θ ^ 2
            - 2 * R0 K * (Real.exp (K * Real.cos θ) * Real.cos θ)
            + R0 K ^ 2 * Real.exp (K * Real.cos θ)) :=
    intervalIntegral.integral_congr fun θ _ => by ring
  -- linearity of the interval integral
  have hsplit : (∫ θ in (0:ℝ)..π,
          (Real.exp (K * Real.cos θ) * Real.cos θ ^ 2
            - 2 * R0 K * (Real.exp (K * Real.cos θ) * Real.cos θ)
            + R0 K ^ 2 * Real.exp (K * Real.cos θ)))
      = (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2)
        - 2 * R0 K * (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ)
        + R0 K ^ 2 * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) := by
    rw [intervalIntegral.integral_add
        ((c_sq.sub (c_cos.const_mul _)).intervalIntegrable _ _)
        ((c_exp.const_mul _).intervalIntegrable _ _),
      intervalIntegral.integral_sub (c_sq.intervalIntegrable _ _)
        ((c_cos.const_mul _).intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
  -- the three moment integrals in Bessel form
  have e2 : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2) = π * I2c K := by
    unfold I2c
    rw [← mul_assoc, mul_one_div, div_self hπ, one_mul]
  have e1 : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ) = π * I1 K := by
    unfold I1
    rw [← mul_assoc, mul_one_div, div_self hπ, one_mul]
  have e0 : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ)) = π * I0 K := by
    unfold I0
    rw [← mul_assoc, mul_one_div, div_self hπ, one_mul]
  rw [hexpand, hsplit, e2, e1, e0, hI1R0]
  field_simp
  ring

/-- **The von Mises variance of `cos θ` is strictly positive for `K > 0`** (split at `3π/4`:
lower piece nonnegative; on `(3π/4, π)` the integrand is strictly positive since
`cos θ < 0 < R₀(K)` there — same technique as `I1_pos`). -/
private theorem variance_pos (K : ℝ) (hK : 0 < K) :
    0 < ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2 := by
  have hR0 : 0 < R0 K := div_pos (I1_pos K hK) (I0_pos K)
  have hc : Continuous fun θ => Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2 := by fun_prop
  -- split ∫₀^π = ∫₀^{3π/4} + ∫_{3π/4}^π
  have hsplit : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2)
      = (∫ θ in (0:ℝ)..(3*π/4), Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2)
        + ∫ θ in (3*π/4:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2 :=
    (intervalIntegral.integral_add_adjacent_intervals
      (hc.intervalIntegrable _ _) (hc.intervalIntegrable _ _)).symm
  -- lower piece: nonneg integrand
  have h1 : 0 ≤ ∫ θ in (0:ℝ)..(3*π/4), Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2 :=
    intervalIntegral.integral_nonneg (by positivity) (fun θ _ => by positivity)
  -- upper piece: strictly positive integrand on (3π/4, π), where cos θ < 0 < R₀
  have h2 : 0 < ∫ θ in (3*π/4:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - R0 K) ^ 2 := by
    refine intervalIntegral.intervalIntegral_pos_of_pos_on
      (hc.intervalIntegrable _ _) (fun θ hθ => ?_) (by linarith [Real.pi_pos])
    have hπ : (0:ℝ) < π := Real.pi_pos
    have hcos : Real.cos θ < 0 :=
      Real.cos_neg_of_pi_div_two_lt_of_lt (by linarith [hθ.1]) (by linarith [hθ.2])
    have hlt : Real.cos θ - R0 K < 0 := by linarith
    have hsq : 0 < (Real.cos θ - R0 K) ^ 2 := by
      have := mul_pos_of_neg_of_neg hlt hlt
      rwa [← pow_two] at this
    exact mul_pos (Real.exp_pos _) hsq
  rw [hsplit]
  linarith

/-- **χ = dR₀/dK > 0 for K > 0** — the derivative value of `hasDerivAt_R0` is strictly positive:
`1 − R₀(K)² − R₀(K)/K > 0`. Proof: the quotient rule with the INTEGRAL-form `I₁′ = I2c` gives a
second `HasDerivAt R0` value `(I2c·I₀ − I₁²)/I₀²`; `HasDerivAt.unique` equates the two, and the
quotient-rule value is `Variance/(π·I₀²) > 0` by `gap_eq_variance` + `variance_pos`. -/
theorem R0_deriv_pos (K : ℝ) (hK : 0 < K) : 0 < 1 - R0 K ^ 2 - R0 K / K := by
  have hI0 : (0:ℝ) < I0 K := I0_pos K
  -- quotient rule with the integral-form I₁′
  have hquot : HasDerivAt R0 ((I2c K * I0 K - I1 K * I1 K) / I0 K ^ 2) K :=
    (hasDerivAt_I1_second_moment K).div (hasDerivAt_I0 K) hI0.ne'
  -- two derivative values at the same point must agree
  have huniq : 1 - R0 K ^ 2 - R0 K / K = (I2c K * I0 K - I1 K * I1 K) / I0 K ^ 2 :=
    (hasDerivAt_R0 K hK.ne').unique hquot
  -- the numerator gap is the (positive) variance
  have hgap : 0 < I2c K - R0 K ^ 2 * I0 K := by
    rw [gap_eq_variance K]
    exact mul_pos (by positivity) (variance_pos K hK)
  have hI1R0 : I1 K = R0 K * I0 K := by
    have h0 : I0 K ≠ 0 := hI0.ne'
    unfold R0
    field_simp
  rw [huniq]
  apply div_pos
  · have hnum : I2c K * I0 K - I1 K * I1 K = (I2c K - R0 K ^ 2 * I0 K) * I0 K := by
      rw [hI1R0]; ring
    rw [hnum]
    exact mul_pos hgap hI0
  · exact pow_pos hI0 2

/-- **`R₀` is STRICTLY MONOTONE on `[0, ∞)`** — the order parameter is an invertible dial
(`a* = R₀⁻¹(r)` well-defined on the physical range). Continuity on the closed ray is
`continuous_R0`; derivative positivity is only needed on the interior `(0, ∞)`, which is
exactly `R0_deriv_pos`. -/
theorem R0_strictMonoOn : StrictMonoOn R0 (Set.Ici (0:ℝ)) := by
  refine strictMonoOn_of_deriv_pos (convex_Ici 0) continuous_R0.continuousOn ?_
  intro x hx
  rw [interior_Ici] at hx
  rw [(hasDerivAt_R0 x hx.ne').deriv]
  exact R0_deriv_pos x hx

/-! ### Node records (unforgeable DAG entries) -/

/-- χ > 0: susceptibility positivity via von Mises variance. -/
def node_R0_deriv_pos : NodeMeta :=
  { decl := ``R0_deriv_pos, rung := 0, kind := .proven, root := .mathematics,
    title := "χ = dR₀/dK > 0 for K > 0 — von Mises variance positivity (R₀′ = Var[cosθ]/(π·I₀²), two HasDerivAt values equated by uniqueness); T5 prerequisite: a* = R₀⁻¹(r) well-defined",
    paper := "foundation/docs/LEARNING_THERMODYNAMICS_2026-07-02.md §3-T5; corpus 57 Thm 3.5 (χ identity) — positivity was the missing inequality" }

/-- R₀ strictly monotone on [0, ∞). -/
def node_R0_strictMono : NodeMeta :=
  { decl := ``R0_strictMonoOn, rung := 0, kind := .proven, root := .mathematics,
    title := "R₀ STRICTLY MONOTONE on [0,∞) (StrictMonoOn R0 (Ici 0)): continuous on the closed ray + derivative positive on the interior — the order parameter is an invertible dial",
    paper := "foundation/docs/LEARNING_THERMODYNAMICS_2026-07-02.md §3-T5 (R₀⁻¹ well-defined); rides continuous_R0 (EntropySpectrum) + R0_deriv_pos" }

end Foundation.Bessel
