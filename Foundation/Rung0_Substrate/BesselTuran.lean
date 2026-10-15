/-
Rung 0 (substrate) — the modified-Bessel **Turán inequality** `I₁(K)² > I₀(K)·I₂(K)` for `K > 0`,
proven from OUR von Mises integral definitions (`Bessel.lean` / `BesselFamily.lean`), and the
consequent discharge of the carried **[SCHA-SHARP]** susceptibility-gap inequality
`K(1 − R₀²) < 2R₀` (ProjectedAscent.lean Part 3, previously `hsharp`).

=====================================================================================
THE PROOF ROUTE (derivative-ascent, NOT the pointwise/symmetrization route).
=====================================================================================

The naive symmetrized double-integral kernel of `I₁² − I₀·I₂` is
  S(x,y) = 1 + cos x cos y − cos²x − cos²y   (a = cos x, b = cos y ⇒ 1 + ab − a² − b²),
which is NOT pointwise-nonneg (S(0,π) = 1 + (1)(−1) − 1 − 1 = −2 < 0). So the pointwise route
DIES — matching the ProjectedAscent docstring "tight at BOTH endpoints, not any moment inequality".

Instead let `D(K) := I₁(K)² − I₀(K)·I₂(K)` (`turanD`), `Iₙ = In n` the von Mises family. Then
  • `D(0) = 0`                       (`I₁(0)=0`, `I₂(0)=0`, `I₀(0)=1`).
  • `D′(K) = (I₀(K)/2)·(I₁(K) − I₃(K))`   (product rule + `I₀′=I₁`, `I₁′=(I₀+I₂)/2`, `I₂′=(I₁+I₃)/2`,
                                            all differentiation-under-the-integral; the `I₂` terms
                                            cancel exactly).
  • `I₁(K) − I₃(K) > 0` for `K > 0`   (π−θ reflection: `I₁−I₃ = (4/π)∫₀^{π/2}(e^{K cos u}−e^{−K cos u})·
                                        (cos u − cos 3u) du`, integrand a product of two strictly
                                        positive factors — `cos u − cos 3u = 4 cos u sin²u > 0` and
                                        the exp-difference > 0 since `K cos u > 0`).
So `D′ > 0` on `(0,∞)`, `D` continuous with `D(0)=0` ⇒ `D(K) > 0` for `K > 0` (`strictMonoOn`).

The recurrence `I₂ = I₀ − 2I₁/K` (`In_recurrence 0`) then turns `I₁² > I₀ I₂` into
  `2 I₀ I₁ > K(I₀² − I₁²)`  ⇔  `K(1 − R₀²) < 2 R₀`  =  **[SCHA-SHARP]**,
so `scha_sharp` discharges the `hsharp` hypothesis of `scha_fixed_point_existsUnique`
(`scha_fixed_point_existsUnique_uncond` below is now UNCONDITIONAL for `c > 2`).

HONEST STATUS: `proven` (kernel-certified, no sorry; axiom basis = the blessed three). Rides
`Bessel`/`BesselDeriv`/`BesselFamily`/`R0Monotone`/`EntropySpectrum`/`ProjectedAscent` + mathlib
(dominated-convergence differentiation under the integral, extreme-value/MVT via strictMonoOn).
Cite LT-61 Thm 3 (`certs/bessel_ratios` point 7) for the numeric certification this now PROVES.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.BesselFamily
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.EntropySpectrum
import Foundation.Rung0_Substrate.ProjectedAscent

namespace Foundation.Bessel
open Real intervalIntegral MeasureTheory Filter Topology Set Foundation.Meta Foundation.Rung0

/-! ##########################################################################################
    PART 1 — differentiation-under-the-integral for the general von Mises family `Iₙ`.
    ########################################################################################## -/

/-- **`Iₙ′(K) = (1/π)∫₀^π e^{K cosθ} cosθ cos(nθ)`** (differentiate under the integral; dominated
convergence, verbatim structure of `hasDerivAt_I0` with the extra bounded factor `cos(nθ)`). -/
theorem hasDerivAt_In (n : ℕ) (K : ℝ) :
    HasDerivAt (In n)
      ((1 / π) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ * Real.cos (n * θ)) K := by
  have cexp : ∀ x : ℝ, Continuous fun θ => Real.exp (x * Real.cos θ) * Real.cos (n * θ) :=
    fun x => by fun_prop
  have hF_meas : ∀ᶠ x in 𝓝 K,
      AEStronglyMeasurable (fun θ => Real.exp (x * Real.cos θ) * Real.cos (n * θ))
        (volume.restrict (Set.uIoc (0:ℝ) π)) :=
    Filter.Eventually.of_forall fun x => (cexp x).aestronglyMeasurable
  have hF_int : IntervalIntegrable
      (fun θ => Real.exp (K * Real.cos θ) * Real.cos (n * θ)) volume 0 π :=
    (cexp K).intervalIntegrable _ _
  have hF'_meas : AEStronglyMeasurable
      (fun θ => Real.exp (K * Real.cos θ) * Real.cos θ * Real.cos (n * θ))
      (volume.restrict (Set.uIoc (0:ℝ) π)) :=
    (by fun_prop : Continuous fun θ =>
      Real.exp (K * Real.cos θ) * Real.cos θ * Real.cos (n * θ)).aestronglyMeasurable
  have h_bound : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0:ℝ) π → ∀ x ∈ Metric.ball K 1,
      ‖Real.exp (x * Real.cos θ) * Real.cos θ * Real.cos (n * θ)‖ ≤ Real.exp (|K| + 1) := by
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
    rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_of_pos (Real.exp_pos _)]
    calc Real.exp (x * Real.cos θ) * |Real.cos θ| * |Real.cos (n * θ)|
        ≤ Real.exp (x * Real.cos θ) * 1 * 1 := by
          apply mul_le_mul
          · exact mul_le_mul_of_nonneg_left (Real.abs_cos_le_one θ) (Real.exp_pos _).le
          · exact Real.abs_cos_le_one _
          · exact abs_nonneg _
          · positivity
      _ = Real.exp (x * Real.cos θ) := by ring
      _ ≤ Real.exp (|K| + 1) := Real.exp_le_exp.mpr hxcos
  have h_diff : ∀ᵐ θ : ℝ, θ ∈ Set.uIoc (0:ℝ) π → ∀ x ∈ Metric.ball K 1,
      HasDerivAt (fun x => Real.exp (x * Real.cos θ) * Real.cos (n * θ))
        (Real.exp (x * Real.cos θ) * Real.cos θ * Real.cos (n * θ)) x := by
    refine ae_of_all _ fun θ _ x _ => ?_
    simpa only [one_mul, id_eq] using
      ((((hasDerivAt_id x).mul_const (Real.cos θ)).exp).mul_const (Real.cos (n * θ)))
  have key := intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := fun x θ => Real.exp (x * Real.cos θ) * Real.cos (n * θ))
    (F' := fun x θ => Real.exp (x * Real.cos θ) * Real.cos θ * Real.cos (n * θ))
    (bound := fun _ => Real.exp (|K| + 1)) (a := 0) (b := π) (x₀ := K) (s := Metric.ball K 1)
    (Metric.ball_mem_nhds K one_pos) hF_meas hF_int hF'_meas h_bound
    _root_.intervalIntegrable_const h_diff
  have hfin := key.2.const_mul (1 / π)
  unfold In
  exact hfin

/-- `Iₙ` is continuous (differentiable everywhere by `hasDerivAt_In`). -/
theorem continuous_In (n : ℕ) : Continuous (In n) := by
  have : Differentiable ℝ (In n) := fun K => (hasDerivAt_In n K).differentiableAt
  exact this.continuous

/-! ##########################################################################################
    PART 2 — the two moment identities `I2c = (I₀+I₂)/2` and `I₂′ = (I₁+I₃)/2`.
    ########################################################################################## -/

/-- **`I2c(K) = (I₀(K) + I₂(K))/2`** — the second cosine MOMENT equals the average of the order-0
and order-2 Bessels (`cos²θ = (1 + cos 2θ)/2`). -/
theorem I2c_eq (K : ℝ) : I2c K = (I0 K + In 2 K) / 2 := by
  have hce : Continuous fun θ => Real.exp (K * Real.cos θ) := by fun_prop
  have hce2 : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos (2 * θ) := by fun_prop
  have hpt : ∀ θ : ℝ, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2
      = (1 / 2) * Real.exp (K * Real.cos θ)
        + (1 / 2) * (Real.exp (K * Real.cos θ) * Real.cos (2 * θ)) := by
    intro θ; rw [Real.cos_sq]; ring
  have hstep : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ ^ 2)
      = (1 / 2) * (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ))
        + (1 / 2) * (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos (2 * θ)) := by
    rw [intervalIntegral.integral_congr (fun θ _ => hpt θ),
      intervalIntegral.integral_add ((hce.const_mul _).intervalIntegrable _ _)
        ((hce2.const_mul _).intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
  unfold I2c I0 In
  push_cast
  rw [hstep]
  ring

/-- **`I₂′(K) = (I₁(K) + I₃(K))/2`** (differentiate under the integral; `cosθ cos2θ = (cosθ+cos3θ)/2`). -/
theorem hasDerivAt_In2 (K : ℝ) : HasDerivAt (In 2) ((I1 K + In 3 K) / 2) K := by
  have h := hasDerivAt_In 2 K
  have hce : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ := by fun_prop
  have hce3 : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos (3 * θ) := by fun_prop
  have hpt : ∀ θ : ℝ, Real.exp (K * Real.cos θ) * Real.cos θ * Real.cos (2 * θ)
      = (1 / 2) * (Real.exp (K * Real.cos θ) * Real.cos θ)
        + (1 / 2) * (Real.exp (K * Real.cos θ) * Real.cos (3 * θ)) := by
    intro θ
    have hc : Real.cos θ * Real.cos (2 * θ) = (Real.cos θ + Real.cos (3 * θ)) / 2 := by
      have hca := Real.cos_add (2 * θ) θ
      have hcs := Real.cos_sub (2 * θ) θ
      rw [show (2:ℝ) * θ + θ = 3 * θ from by ring] at hca
      rw [show (2:ℝ) * θ - θ = θ from by ring] at hcs
      linear_combination (-(hca + hcs)) / 2
    rw [mul_assoc, hc]; ring
  have hI : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ * Real.cos (2 * θ))
      = (1 / 2) * (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ)
        + (1 / 2) * (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos (3 * θ)) := by
    rw [intervalIntegral.integral_congr (fun θ _ => hpt θ),
      intervalIntegral.integral_add ((hce.const_mul _).intervalIntegrable _ _)
        ((hce3.const_mul _).intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
  have hcast : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ * Real.cos ((2:ℕ) * θ))
      = ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos θ * Real.cos (2 * θ) := by
    apply intervalIntegral.integral_congr; intro θ _; push_cast; ring
  have heq : (1 / π) * ∫ θ in (0:ℝ)..π,
      Real.exp (K * Real.cos θ) * Real.cos θ * Real.cos ((2:ℕ) * θ) = (I1 K + In 3 K) / 2 := by
    rw [hcast, hI]
    unfold I1 In
    push_cast
    ring
  rw [← heq]; exact h

/-! ##########################################################################################
    PART 3 — `I₁ − I₃ > 0` for `K > 0` (π−θ reflection, `cos u − cos 3u = 4 cos u sin²u`).
    ########################################################################################## -/

/-- **`I₁(K) − I₃(K) > 0` for `K > 0`.** Fold `[π/2,π]` onto `[0,π/2]` via `θ = π − u`: the
combined integrand `(e^{K cos u} − e^{−K cos u})·(cos u − cos 3u)` is a product of two strictly
positive factors on `(0,π/2)` (`cos u − cos 3u = 4 cos u sin²u > 0`, exp-difference > 0). -/
theorem I1_sub_In3_pos (K : ℝ) (hK : 0 < K) : 0 < I1 K - In 3 K := by
  have hc1 : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos θ := by fun_prop
  have hc3 : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos (3 * θ) := by fun_prop
  have hdiff : I1 K - In 3 K
      = (1 / π) * ∫ θ in (0:ℝ)..π,
          Real.exp (K * Real.cos θ) * (Real.cos θ - Real.cos (3 * θ)) := by
    unfold I1 In
    push_cast
    rw [← mul_sub,
      ← intervalIntegral.integral_sub (hc1.intervalIntegrable _ _) (hc3.intervalIntegrable _ _)]
    refine congrArg _ (intervalIntegral.integral_congr fun θ _ => by ring)
  rw [hdiff]
  apply mul_pos (by positivity)
  -- the folded pieces
  have hcg : Continuous fun θ =>
      Real.exp (K * Real.cos θ) * (Real.cos θ - Real.cos (3 * θ)) := by fun_prop
  have hcgr : Continuous fun u =>
      Real.exp (-(K * Real.cos u)) * (Real.cos (3 * u) - Real.cos u) := by fun_prop
  have hcd : Continuous fun u =>
      (Real.exp (K * Real.cos u) - Real.exp (-(K * Real.cos u))) *
        (Real.cos u - Real.cos (3 * u)) := by fun_prop
  have hsplit : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - Real.cos (3 * θ)))
      = (∫ θ in (0:ℝ)..(π/2), Real.exp (K * Real.cos θ) * (Real.cos θ - Real.cos (3 * θ)))
        + ∫ θ in (π/2:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - Real.cos (3 * θ)) :=
    (intervalIntegral.integral_add_adjacent_intervals
      (hcg.intervalIntegrable _ _) (hcg.intervalIntegrable _ _)).symm
  have hupper : (∫ θ in (π/2:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - Real.cos (3 * θ)))
      = ∫ u in (0:ℝ)..(π/2), Real.exp (-(K * Real.cos u)) * (Real.cos (3 * u) - Real.cos u) := by
    have h := intervalIntegral.integral_comp_sub_left (a := (0:ℝ)) (b := π/2)
      (fun θ => Real.exp (K * Real.cos θ) * (Real.cos θ - Real.cos (3 * θ))) π
    rw [show π - π/2 = π/2 by ring, sub_zero] at h
    rw [← h]
    refine intervalIntegral.integral_congr fun u _ => ?_
    have hp : Real.cos (π - u) = -Real.cos u := Real.cos_pi_sub u
    have h3 : Real.cos (3 * (π - u)) = -Real.cos (3 * u) := by
      rw [Real.cos_three_mul, Real.cos_three_mul, hp]; ring
    simp only [hp, h3]
    rw [show K * -Real.cos u = -(K * Real.cos u) by ring]
    ring
  have hadd : (∫ θ in (0:ℝ)..(π/2), Real.exp (K * Real.cos θ) * (Real.cos θ - Real.cos (3 * θ)))
      + (∫ u in (0:ℝ)..(π/2), Real.exp (-(K * Real.cos u)) * (Real.cos (3 * u) - Real.cos u))
      = ∫ u in (0:ℝ)..(π/2),
          (Real.exp (K * Real.cos u) - Real.exp (-(K * Real.cos u))) *
            (Real.cos u - Real.cos (3 * u)) := by
    rw [← intervalIntegral.integral_add (hcg.intervalIntegrable _ _) (hcgr.intervalIntegrable _ _)]
    exact intervalIntegral.integral_congr fun u _ => by ring
  have htotal : (∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * (Real.cos θ - Real.cos (3 * θ)))
      = ∫ u in (0:ℝ)..(π/2),
          (Real.exp (K * Real.cos u) - Real.exp (-(K * Real.cos u))) *
            (Real.cos u - Real.cos (3 * u)) := by
    rw [hsplit, hupper]; exact hadd
  rw [htotal]
  refine intervalIntegral.intervalIntegral_pos_of_pos_on (hcd.intervalIntegrable _ _)
    (fun u hu => ?_) (by positivity)
  have hcos : 0 < Real.cos u :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos, hu.1], hu.2⟩
  have hsin : 0 < Real.sin u :=
    Real.sin_pos_of_pos_of_lt_pi hu.1 (by linarith [Real.pi_pos, hu.2])
  have hexp : 0 < Real.exp (K * Real.cos u) - Real.exp (-(K * Real.cos u)) := by
    have hlt : -(K * Real.cos u) < K * Real.cos u := by nlinarith [mul_pos hK hcos]
    exact sub_pos.mpr (Real.exp_lt_exp.mpr hlt)
  have hid : Real.cos u - Real.cos (3 * u) = 4 * Real.cos u * Real.sin u ^ 2 := by
    rw [Real.cos_three_mul]
    linear_combination (-4 * Real.cos u) * Real.sin_sq_add_cos_sq u
  have hcc : 0 < Real.cos u - Real.cos (3 * u) := by
    rw [hid]; exact mul_pos (mul_pos (by norm_num) hcos) (pow_pos hsin 2)
  exact mul_pos hexp hcc

/-! ##########################################################################################
    PART 4 — the Turán inequality via `D(K) = I₁² − I₀·I₂`, `D(0)=0`, `D′=(I₀/2)(I₁−I₃)>0`.
    ########################################################################################## -/

/-- `I₂(0) = 0` (from `I2c(0)=1/2`, `I₀(0)=1`, and `I2c = (I₀+I₂)/2`). -/
theorem In2_zero : In 2 0 = 0 := by
  have h := I2c_eq 0
  rw [I2c_zero, I0_zero] at h
  linarith

/-- The Turán deficit `D(K) = I₁(K)² − I₀(K)·I₂(K)`. -/
noncomputable def turanD (K : ℝ) : ℝ := I1 K ^ 2 - I0 K * In 2 K

/-- **`D′(K) = (I₀(K)/2)·(I₁(K) − I₃(K))`** — the `I₂` cross-terms cancel exactly. -/
theorem hasDerivAt_turanD (K : ℝ) :
    HasDerivAt turanD ((I0 K / 2) * (I1 K - In 3 K)) K := by
  have hsq : HasDerivAt (fun x => I1 x ^ 2) (2 * I1 K * I2c K) K := by
    have h := (hasDerivAt_I1_second_moment K).mul (hasDerivAt_I1_second_moment K)
    have hfun : (fun x => I1 x ^ 2) = fun x => I1 x * I1 x := by funext x; ring
    rw [hfun]
    convert h using 1
    ring
  have hprod : HasDerivAt (fun x => I0 x * In 2 x)
      (I1 K * In 2 K + I0 K * ((I1 K + In 3 K) / 2)) K :=
    (hasDerivAt_I0 K).mul (hasDerivAt_In2 K)
  have hD := hsq.sub hprod
  have hval : 2 * I1 K * I2c K - (I1 K * In 2 K + I0 K * ((I1 K + In 3 K) / 2))
      = (I0 K / 2) * (I1 K - In 3 K) := by
    rw [I2c_eq]; ring
  rw [hval] at hD
  exact hD

/-- `D = turanD` is continuous. -/
theorem continuous_turanD : Continuous turanD := by
  have h0 : Continuous I0 := by
    have : Differentiable ℝ I0 := fun K => (hasDerivAt_I0 K).differentiableAt
    exact this.continuous
  unfold turanD
  exact (continuous_I1.pow 2).sub (h0.mul (continuous_In 2))

/-- **The modified-Bessel Turán inequality `I₀(K)·I₂(K) < I₁(K)²` for `K > 0`** (von Mises
integral form; `I₂ = In 2`). Proof: `turanD` is strictly increasing on `[0,∞)` (continuous,
`turanD′ = (I₀/2)(I₁−I₃) > 0` on the interior via `I1_sub_In3_pos`), and `turanD 0 = 0`. -/
theorem turan (K : ℝ) (hK : 0 < K) : I0 K * In 2 K < I1 K ^ 2 := by
  have hmono : StrictMonoOn turanD (Set.Ici 0) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0) continuous_turanD.continuousOn (fun x hx => ?_)
    rw [interior_Ici] at hx
    rw [(hasDerivAt_turanD x).deriv]
    exact mul_pos (by have := I0_pos x; linarith) (I1_sub_In3_pos x hx)
  have hD0 : turanD 0 = 0 := by
    unfold turanD; rw [I1_zero, In2_zero, I0_zero]; ring
  have hlt : turanD 0 < turanD K :=
    hmono Set.self_mem_Ici (Set.mem_Ici.mpr hK.le) hK
  rw [hD0] at hlt
  unfold turanD at hlt
  linarith

/-! ##########################################################################################
    PART 5 — [SCHA-SHARP] discharged: `K(1 − R₀²) < 2R₀`, and unconditional SCHA uniqueness.
    ########################################################################################## -/

/-- **[SCHA-SHARP] PROVEN**: `K·(1 − R₀(K)²) < 2·R₀(K)` for `K > 0`. This is exactly the carried
`hsharp` hypothesis of `ProjectedAscent.lean` Part 3 — now a THEOREM. Derivation: the Turán
inequality `I₁² > I₀ I₂` plus the recurrence `I₂ = I₀ − 2I₁/K` (`In_recurrence 0`) give
`2 I₀ I₁ > K(I₀² − I₁²)`; divide by `I₀² > 0`. -/
theorem scha_sharp (K : ℝ) (hK : 0 < K) : K * (1 - R0 K ^ 2) < 2 * R0 K := by
  have hI0 : 0 < I0 K := I0_pos K
  have hturan : I0 K * In 2 K < I1 K ^ 2 := turan K hK
  -- recurrence In_recurrence 0 K, normalised
  have hrec : I1 K = K / 2 * (I0 K - In 2 K) := by
    have h := In_recurrence 0 K
    simp only [Nat.cast_zero, zero_add] at h
    rw [In_zero, In_one, one_mul] at h
    exact h
  -- cleared form: K * In 2 K = K * I0 K - 2 * I1 K
  have hrec2 : K * In 2 K = K * I0 K - 2 * I1 K := by
    have hKne : K ≠ 0 := hK.ne'
    field_simp at hrec
    linarith [hrec]
  have hac : I0 K * (K * In 2 K) = K * I0 K ^ 2 - 2 * I1 K * I0 K := by
    rw [hrec2]; ring
  have hKb2 : 0 < K * (I1 K ^ 2 - I0 K * In 2 K) := mul_pos hK (by linarith [hturan])
  have key : K * (I0 K ^ 2 - I1 K ^ 2) < 2 * I1 K * I0 K := by nlinarith [hKb2, hac]
  -- transport to the R₀ form
  have hI0sq : (0:ℝ) < I0 K ^ 2 := pow_pos hI0 2
  have hR0I0 : R0 K * I0 K = I1 K := by rw [R0]; field_simp
  have e1 : R0 K * I0 K ^ 2 = I1 K * I0 K := by rw [pow_two, ← mul_assoc, hR0I0]
  have e2 : R0 K ^ 2 * I0 K ^ 2 = I1 K ^ 2 := by rw [← mul_pow, hR0I0]
  have lhsE : K * (1 - R0 K ^ 2) * I0 K ^ 2 = K * (I0 K ^ 2 - I1 K ^ 2) := by
    linear_combination (-K) * e2
  have rhsE : 2 * R0 K * I0 K ^ 2 = 2 * I1 K * I0 K := by
    linear_combination 2 * e1
  have keyR : K * (1 - R0 K ^ 2) * I0 K ^ 2 < 2 * R0 K * I0 K ^ 2 := by
    rw [lhsE, rhsE]; exact key
  exact lt_of_mul_lt_mul_right keyR hI0sq.le

/-- **The CLR dressed coupling is UNCONDITIONALLY single-valued** for `c > 2`: `scha_sharp`
discharges the previously-carried `hsharp` of `scha_fixed_point_existsUnique`. -/
theorem scha_fixed_point_existsUnique_uncond {c : ℝ} (hc : 2 < c) :
    ∃! K, 0 < K ∧ K = c * R0 K :=
  Foundation.Rung0.scha_fixed_point_existsUnique scha_sharp hc

/-! ##########################################################################################
    PART 6 — R2: the COLLECTIVE-COORDINATE lift of the reduced-L2 saturated ascent.
    ########################################################################################## -/

/-- **Collective-coordinate reduced L2 (N-body LIFT, honest scalar-collective version).** Let
`Kvec : ℝ → ι → ℝ` be the N-body vector flow and `Φ` a collective functional (e.g. a weighted
mean / order parameter). Define the collective coordinate `K_eff(t) := Φ(Kvec t)`. If

  • each bond ascends: `∀ i, Monotone (t ↦ Kvec t i)`,
  • `Φ` is ISOTONE along the flow (`hΦmono`) — coordinatewise `≤` ⇒ `Φ ≤ Φ` (a weighted mean
    with nonneg weights is such a functional),
  • each bond stays below the wall: `∀ i t, Kvec t i ≤ w`,
  • `Φ` is WALL-RESPECTING (`hΦbdd`) — all-bonds-`≤ w` ⇒ `Φ ≤ w` (a convex combination is),

then `K_eff` inherits the reduced-L2 monotone + wall-bounded hypotheses AT THE COLLECTIVE LEVEL,
and PROVIDED the collective drive is interior-fixed-point-free and drive-following (`hpos`,
`hode` — the honest carried part: the drive on `K_eff` is ASSUMED, not derived from the vector
flow), the collective coordinate rides to the wall: `K_eff(t) → w`.

This rides `saturated_ascent_tendsto_wall` through the functional `Φ`. HONEST: this is the
COLLECTIVE-COORDINATE reduction; the per-bond VECTOR statement (each `Kvec t i → wᵢ` under the
coupled T-PD flow) stays CARRIED FRONTIER (`RG_BRIDGE_IDENTITY_2026-07-05.md`). -/
theorem collective_saturated_ascent_tendsto_wall {ι : Type*}
    (Kvec : ℝ → ι → ℝ) (Φ : (ι → ℝ) → ℝ) (v : ℝ → ℝ) (w : ℝ)
    (hΦmono : ∀ s t, (∀ i, Kvec s i ≤ Kvec t i) → Φ (Kvec s) ≤ Φ (Kvec t))
    (hflow_mono : ∀ i, Monotone (fun t => Kvec t i))
    (hΦbdd : ∀ t, (∀ i, Kvec t i ≤ w) → Φ (Kvec t) ≤ w)
    (hflow_bdd : ∀ i t, Kvec t i ≤ w)
    (hstart : Φ (Kvec 0) < w)
    (hcont : ContinuousOn v (Set.Icc (Φ (Kvec 0)) w))
    (hpos : ∀ x ∈ Set.Ico (Φ (Kvec 0)) w, 0 < v x)
    (hode : ∀ t, 0 ≤ t → Φ (Kvec t) < w →
      HasDerivAt (fun t => Φ (Kvec t)) (v (Φ (Kvec t))) t) :
    Filter.Tendsto (fun t => Φ (Kvec t)) Filter.atTop (𝓝 w) := by
  apply saturated_ascent_tendsto_wall v (fun t => Φ (Kvec t)) w
  · intro s t hst; exact hΦmono s t (fun i => hflow_mono i hst)
  · intro t; exact hΦbdd t (fun i => hflow_bdd i t)
  · exact hstart
  · exact hcont
  · exact hpos
  · exact hode

/-! ##########################################################################################
    Node records (unforgeable DAG entries) — 3 new nodes (89 → 92).
    ########################################################################################## -/

/-- The modified-Bessel Turán inequality, proven from the von Mises integral. -/
def node_turan : NodeMeta :=
  { decl := ``turan, rung := 0, kind := .proven, root := .mathematics,
    title := "modified-Bessel TURÁN inequality I₀(K)·I₂(K) < I₁(K)² for K>0 (von Mises integral I₂=In 2) — proven by the DERIVATIVE-ASCENT route (the symmetrized pointwise kernel 1+ab−a²−b² is NOT sign-definite, S(0,π)=−2, so the pointwise/moment route DIES as the ProjectedAscent docstring predicted): D=I₁²−I₀I₂ has D(0)=0 and D′=(I₀/2)(I₁−I₃)>0 (I₂ cross-terms cancel; I₁−I₃>0 via π−θ reflection, cos u−cos 3u=4cos u sin²u), so strictMonoOn on [0,∞). Discharges the numeric cert certs/bessel_ratios point 7 = LT-61 Thm 3",
    paper := "Bessel.lean/BesselFamily.lean von Mises Iₙ; LT-61 Thm 3 (certs/bessel_ratios/bessel_ratios_cert.py point 7); ProjectedAscent.lean Part 3 [SCHA-SHARP]" }

/-- [SCHA-SHARP] discharged: the sharp susceptibility-gap inequality is now proven. -/
def node_scha_sharp : NodeMeta :=
  { decl := ``scha_sharp, rung := 0, kind := .proven, root := .mathematics,
    title := "[SCHA-SHARP] PROVEN: K·(1−R₀(K)²) < 2·R₀(K) for K>0 — the sharp susceptibility-gap inequality previously CARRIED as hsharp in ProjectedAscent.lean Part 3, from the Turán inequality (turan) + recurrence I₂=I₀−2I₁/K (In_recurrence 0): 2I₀I₁ > K(I₀²−I₁²), divide by I₀²>0. Makes R₀/K strictly antitone and the CLR dressed coupling UNCONDITIONALLY single-valued (scha_fixed_point_existsUnique_uncond, c>2) — no longer carried",
    paper := "discharges ProjectedAscent.lean R0_div_id_strictAntiOn / scha_fixed_point_existsUnique hsharp; LT-61 Thm 3; α-paper.tex remark ≈:779" }

/-- R2 collective-coordinate lift of the reduced-L2 saturated ascent. -/
def node_collective_saturated_ascent : NodeMeta :=
  { decl := ``collective_saturated_ascent_tendsto_wall, rung := 0, kind := .proven, root := .mathematics,
    title := "N-BODY LIFT (collective-coordinate reduced L2): the collective coordinate K_eff(t)=Φ(Kvec t) of the N-body vector flow rides to the wall K_eff→w — GIVEN each bond ascends (Monotone) + stays below the wall, Φ isotone-along-the-flow + wall-respecting (a weighted mean/order parameter is such a Φ) ⇒ K_eff inherits the monotone+bounded reduced-L2 hypotheses AT THE COLLECTIVE LEVEL; rides saturated_ascent_tendsto_wall through Φ. HONEST: the collective drive (interior-fixed-point-free + drive-following) is ASSUMED not derived; the per-bond VECTOR statement (each Kvec t i→wᵢ under the coupled T-PD flow) stays CARRIED FRONTIER",
    paper := "foundation/docs/RG_BRIDGE_IDENTITY_2026-07-05.md (T-PD, coupled case CARRIED); rides Foundation.Rung0.saturated_ascent_tendsto_wall (ProjectedAscent.lean)" }

end Foundation.Bessel
