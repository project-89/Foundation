import Mathlib

namespace Foundation.Rung0

open InnerProductSpace

variable {E : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- A standard quadratic upper model at one point. A globally Lipschitz gradient supplies this
property, but that analytic bridge is intentionally separate from the descent algebra. -/
def HasQuadraticUpperModelAt
    (loss : E → ℝ) (exactGradient point : E) (smoothness : ℝ) : Prop :=
  ∀ displacement,
    loss (point + displacement) ≤
      loss point + ⟪exactGradient, displacement⟫_ℝ +
        (smoothness / 2) * ‖displacement‖ ^ 2

/-- A norm-bounded estimator error leaves an explicit lower bound on alignment with the exact
gradient. The bound is written using the observed vector because that is what the device has. -/
theorem estimator_inner_lower_bound
    (exactGradient observed : E) (error : ℝ)
    (herror : ‖observed - exactGradient‖ ≤ error) :
    ‖observed‖ * (‖observed‖ - error) ≤ ⟪exactGradient, observed⟫_ℝ := by
  have herror' : ‖exactGradient - observed‖ ≤ error := by
    simpa [norm_sub_rev] using herror
  have hcauchy : -(‖exactGradient - observed‖ * ‖observed‖) ≤
      ⟪exactGradient - observed, observed⟫_ℝ := by
    exact neg_le_of_abs_le (abs_real_inner_le_norm (exactGradient - observed) observed)
  have hscaled : -error * ‖observed‖ ≤
      -‖exactGradient - observed‖ * ‖observed‖ := by
    exact mul_le_mul_of_nonneg_right (neg_le_neg herror') (norm_nonneg observed)
  have hinnerLower : -error * ‖observed‖ ≤
      ⟪exactGradient - observed, observed⟫_ℝ :=
    hscaled.trans (by simpa only [neg_mul] using hcauchy)
  calc
    ‖observed‖ * (‖observed‖ - error) =
        ‖observed‖ ^ 2 + (-error * ‖observed‖) := by ring
    _ ≤ ‖observed‖ ^ 2 + ⟪exactGradient - observed, observed⟫_ℝ :=
      add_le_add_right hinnerLower _
    _ = ⟪exactGradient, observed⟫_ℝ := by
      rw [inner_sub_left, real_inner_self_eq_norm_sq]
      ring

/-- If the certified error is smaller than the observed gradient norm, the observed estimator
is a genuine descent direction: it has strictly positive alignment with the exact gradient. -/
theorem estimator_inner_pos_of_error_lt_norm
    (exactGradient observed : E) (error : ℝ)
    (herror : ‖observed - exactGradient‖ ≤ error)
    (hmargin : error < ‖observed‖) :
    0 < ⟪exactGradient, observed⟫_ℝ := by
  have herror0 : 0 ≤ error := (norm_nonneg _).trans herror
  have hobserved0 : 0 < ‖observed‖ := herror0.trans_lt hmargin
  have hlower := estimator_inner_lower_bound exactGradient observed error herror
  have hproduct : 0 < ‖observed‖ * (‖observed‖ - error) :=
    mul_pos hobserved0 (sub_pos.mpr hmargin)
  exact hproduct.trans_le hlower

/-- A quadratic upper model converts positive estimator alignment into a strict finite-step loss
decrease whenever the curvature debt is smaller than the first-order gain. -/
theorem loss_strictly_decreases_of_upperModel_alignment
    (loss : E → ℝ) (exactGradient observed point : E)
    (smoothness stepSize : ℝ)
    (hmodel : HasQuadraticUpperModelAt loss exactGradient point smoothness)
    (hstep : 0 < stepSize)
    (halignment : (smoothness * stepSize / 2) * ‖observed‖ ^ 2 <
      ⟪exactGradient, observed⟫_ℝ) :
    loss (point - stepSize • observed) < loss point := by
  have hupper := hmodel ((-stepSize) • observed)
  have hnorm : ‖(-stepSize) • observed‖ ^ 2 = stepSize ^ 2 * ‖observed‖ ^ 2 := by
    rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
    ring
  have hinner : ⟪exactGradient, (-stepSize) • observed⟫_ℝ =
      -stepSize * ⟪exactGradient, observed⟫_ℝ := by
    rw [real_inner_smul_right]
  rw [hinner, hnorm] at hupper
  have hdebt :
      (smoothness / 2) * (stepSize ^ 2 * ‖observed‖ ^ 2) <
        stepSize * ⟪exactGradient, observed⟫_ℝ := by
    nlinarith
  have hpoint : point + (-stepSize) • observed = point - stepSize • observed := by
    simp [sub_eq_add_neg]
  rw [hpoint] at hupper
  linarith

/-- End-to-end finite-step gate. A certified estimator error and a step-size/curvature margin
produce strict loss decrease; no exact-gradient substitution is hidden. -/
theorem loss_strictly_decreases_of_estimator_error
    (loss : E → ℝ) (exactGradient observed point : E)
    (error smoothness stepSize : ℝ)
    (hmodel : HasQuadraticUpperModelAt loss exactGradient point smoothness)
    (herror : ‖observed - exactGradient‖ ≤ error)
    (hstep : 0 < stepSize)
    (hmargin : (smoothness * stepSize / 2) * ‖observed‖ <
      ‖observed‖ - error) :
    loss (point - stepSize • observed) < loss point := by
  have hobserved0 : 0 < ‖observed‖ := by
    by_contra hnot
    have hzero : ‖observed‖ = 0 := le_antisymm (le_of_not_gt hnot) (norm_nonneg _)
    rw [hzero, mul_zero, zero_sub] at hmargin
    have herror0 : 0 ≤ error := (norm_nonneg _).trans herror
    linarith
  have hlower := estimator_inner_lower_bound exactGradient observed error herror
  have hstrict : (smoothness * stepSize / 2) * ‖observed‖ ^ 2 <
      ‖observed‖ * (‖observed‖ - error) := by
    calc
      (smoothness * stepSize / 2) * ‖observed‖ ^ 2 =
          ‖observed‖ * ((smoothness * stepSize / 2) * ‖observed‖) := by ring
      _ < ‖observed‖ * (‖observed‖ - error) :=
        mul_lt_mul_of_pos_left hmargin hobserved0
  exact loss_strictly_decreases_of_upperModel_alignment
    loss exactGradient observed point smoothness stepSize hmodel hstep
      (hstrict.trans_le hlower)

end Foundation.Rung0
