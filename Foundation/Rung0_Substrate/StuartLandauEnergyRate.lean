import Foundation.Rung0_Substrate.StuartLandauReciprocalCLR

/-!
# Instantaneous Stuart–Landau residual energy rate

This file proves the preregistered LMFORMAL-0021 pointwise and trajectory identities.  Every
statement is instantaneous.  Nothing here asserts sustained descent, stability, convergence, or
the existence of a controller.
-/

namespace Foundation.Rung0

open Foundation.Meta
open InnerProductSpace

/-- The exact non-gradient remainder in the Cartesian Stuart–Landau split. -/
noncomputable def slResidual {n : ℕ} (ω c : Fin n → ℝ) (K : Fin n → Fin n → ℝ)
    (z : SLState n) : SLState n :=
  rotationResidual ω c z + directedDiffusiveResidual K z

/-- Instantaneous work of the residual against the reciprocal potential gradient. -/
noncomputable def slResidualPower {n : ℕ} (μ ω c : Fin n → ℝ)
    (K : Fin n → Fin n → ℝ) (z : SLState n) : ℝ :=
  ⟪slPotentialGrad μ K z, slResidual ω c K z⟫_ℝ

/-- Exact pointwise energy-rate pairing for the full finite Cartesian field. -/
theorem slPotentialGrad_inner_slFlow {n : ℕ} (μ ω c : Fin n → ℝ)
    (K : Fin n → Fin n → ℝ) (z : SLState n) :
    ⟪slPotentialGrad μ K z, slFlow μ ω c K z⟫_ℝ =
      -‖slPotentialGrad μ K z‖ ^ 2 + slResidualPower μ ω c K z := by
  rw [slFlow_eq_neg_grad_add_residuals]
  simp only [slResidualPower, slResidual, inner_add_right, inner_neg_right,
    real_inner_self_eq_norm_sq]
  ring

/-- Along a matching trajectory, the potential derivative is the exact instantaneous split. -/
theorem slPotential_slFlow_hasDerivAt {n : ℕ} (μ ω c : Fin n → ℝ)
    (K : Fin n → Fin n → ℝ) (traj : ℝ → SLState n) (t : ℝ)
    (htraj : HasDerivAt traj (slFlow μ ω c K (traj t)) t) :
    HasDerivAt (fun s => slPotential μ K (traj s))
      (-‖slPotentialGrad μ K (traj t)‖ ^ 2 +
        slResidualPower μ ω c K (traj t)) t := by
  have h := (slPotential_hasGradientAt μ K (traj t)).hasFDerivAt.comp_hasDerivAt t htraj
  rw [show (toDual ℝ (SLState n) (slPotentialGrad μ K (traj t)))
      (slFlow μ ω c K (traj t)) =
        ⟪slPotentialGrad μ K (traj t), slFlow μ ω c K (traj t)⟫_ℝ by
      rw [toDual_apply_apply]] at h
  rwa [slPotentialGrad_inner_slFlow] at h

/-- Residual work is bounded pointwise by Cauchy–Schwarz. -/
theorem abs_slResidualPower_le {n : ℕ} (μ ω c : Fin n → ℝ)
    (K : Fin n → Fin n → ℝ) (z : SLState n) :
    |slResidualPower μ ω c K z| ≤
      ‖slPotentialGrad μ K z‖ * ‖slResidual ω c K z‖ := by
  exact abs_real_inner_le_norm _ _

/-- A total, division-free sufficient condition for instantaneous nonpositive rate. -/
theorem slFlow_rate_nonpositive_of_residualPower_le {n : ℕ} (μ ω c : Fin n → ℝ)
    (K : Fin n → Fin n → ℝ) (z : SLState n)
    (h : slResidualPower μ ω c K z ≤ ‖slPotentialGrad μ K z‖ ^ 2) :
    ⟪slPotentialGrad μ K z, slFlow μ ω c K z⟫_ℝ ≤ 0 := by
  rw [slPotentialGrad_inner_slFlow]
  linarith

def node_slPotentialGrad_inner_slFlow : NodeMeta :=
  { decl := ``slPotentialGrad_inner_slFlow, rung := 0, kind := .proven, root := .unrooted,
    title := "STUART–LANDAU INSTANTANEOUS ENERGY RATE: gradient paired with the full field equals minus gradient norm-square plus exact rotational/directed residual work; SCOPE: pointwise only",
    paper := "LMFORMAL-0021; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §5" }

def node_slPotential_slFlow_hasDerivAt : NodeMeta :=
  { decl := ``slPotential_slFlow_hasDerivAt, rung := 0, kind := .proven, root := .unrooted,
    title := "STUART–LANDAU TRAJECTORY ENERGY RATE: a trajectory matching the declared field has the exact instantaneous potential derivative; SCOPE: no sustained descent, stability, or convergence",
    paper := "LMFORMAL-0021; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §5" }

def node_abs_slResidualPower_le : NodeMeta :=
  { decl := ``abs_slResidualPower_le, rung := 0, kind := .proven, root := .unrooted,
    title := "STUART–LANDAU RESIDUAL-WORK BOUND: absolute residual power is bounded by gradient norm times residual norm via Cauchy–Schwarz; SCOPE: instantaneous bound only",
    paper := "LMFORMAL-0021; STUART_LANDAU_CLR_SEAM_PREREG_V1.md §5" }

end Foundation.Rung0
