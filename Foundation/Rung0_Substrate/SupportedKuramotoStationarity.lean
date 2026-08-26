/-
Rung 0 — exact finite supported-edge stationarity geometry for the Nursery Kuramoto
oracle convention.

An oriented edge `e` with endpoints `source e`, `target e` and signed reciprocal
coupling increment `x e` contributes

  x_e * sin(theta_target - theta_source) * (basis_source - basis_target)

to the physical neighbour-sum drift.  This is exactly the column convention used by
the Nursery stationarity oracle.  The file instantiates the generic affine range and
minimum-norm geometry, but does not identify a numerical pseudoinverse, an SVD cutoff,
a stable basin, or a finite-time recall result.
-/
import Mathlib
import Foundation.Rung0_Substrate.SupportedStationarityGeometry

namespace Foundation.Rung0

variable {edge : Type*} [Fintype edge]
variable {n : ℕ}

/-- The physical drift contributed by a finite list of oriented reciprocal edges.
Each edge occurs once; the endpoint signs make every column sum to zero. -/
noncomputable def supportedKuramotoEdgeDrift
    (source target : edge → Fin n)
    (theta : EuclideanSpace ℝ (Fin n))
    (weight : EuclideanSpace ℝ edge) :
    EuclideanSpace ℝ (Fin n) :=
  ∑ e : edge,
    (weight e * Real.sin (theta (target e) - theta (source e))) •
      (EuclideanSpace.single (source e) (1 : ℝ) -
        EuclideanSpace.single (target e) (1 : ℝ))

/-- The supported-edge physical drift is linear in the signed edge weights. -/
noncomputable def supportedKuramotoEdgeDriftLinear
    (source target : edge → Fin n)
    (theta : EuclideanSpace ℝ (Fin n)) :
    EuclideanSpace ℝ edge →ₗ[ℝ] EuclideanSpace ℝ (Fin n) where
  toFun := supportedKuramotoEdgeDrift source target theta
  map_add' x y := by
    unfold supportedKuramotoEdgeDrift
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun e _ => ?_
    simp only [PiLp.add_apply]
    rw [add_mul, add_smul]
  map_smul' c x := by
    unfold supportedKuramotoEdgeDrift
    rw [Finset.smul_sum]
    refine Finset.sum_congr rfl fun e _ => ?_
    simp only [PiLp.smul_apply, smul_eq_mul]
    rw [mul_assoc, smul_smul]
    simp only [RingHom.id_apply]

/-- Continuous-linear packaging of the exact supported-edge drift map. Continuity is
automatic because the signed edge space is finite-dimensional. -/
noncomputable def supportedKuramotoEdgeDriftMap
    (source target : edge → Fin n)
    (theta : EuclideanSpace ℝ (Fin n)) :
    EuclideanSpace ℝ edge →L[ℝ] EuclideanSpace ℝ (Fin n) :=
  (supportedKuramotoEdgeDriftLinear source target theta).toContinuousLinearMap

@[simp]
theorem supportedKuramotoEdgeDriftMap_apply
    (source target : edge → Fin n)
    (theta : EuclideanSpace ℝ (Fin n))
    (weight : EuclideanSpace ℝ edge) :
    supportedKuramotoEdgeDriftMap source target theta weight =
      supportedKuramotoEdgeDrift source target theta weight := rfl

/-- Adding a supported signed correction to an edge carrier gives an exact affine drift
identity. There is no linearization in the coupling coordinate: the identity is exact at
the nominated phase state. -/
theorem supportedKuramotoEdgeDrift_add
    (source target : edge → Fin n)
    (theta : EuclideanSpace ℝ (Fin n))
    (base correction : EuclideanSpace ℝ edge) :
    supportedKuramotoEdgeDrift source target theta (base + correction) =
      supportedKuramotoEdgeDrift source target theta base +
        supportedKuramotoEdgeDrift source target theta correction := by
  exact (supportedKuramotoEdgeDriftLinear source target theta).map_add base correction

/-- A supported edge correction makes the nominated phase state stationary exactly when
the negative base drift lies in the range of the concrete edge-to-drift map. -/
theorem exists_supportedKuramotoCorrection_iff_neg_mem_range
    (source target : edge → Fin n)
    (theta : EuclideanSpace ℝ (Fin n))
    (baseDrift : EuclideanSpace ℝ (Fin n)) :
    (∃ correction,
        IsStationarityCorrection
          (supportedKuramotoEdgeDriftMap source target theta) baseDrift correction) ↔
      -baseDrift ∈ (supportedKuramotoEdgeDriftMap source target theta).range :=
  exists_stationarityCorrection_iff_neg_mem_range
    (supportedKuramotoEdgeDriftMap source target theta) baseDrift

/-- Every feasible supported Kuramoto stationarity equation has a kernel-orthogonal
minimum-norm correction. This is an exact existence theorem, not a claim that a floating
point pseudoinverse computed that correction. -/
theorem exists_minimumNorm_supportedKuramotoCorrection
    (source target : edge → Fin n)
    (theta : EuclideanSpace ℝ (Fin n))
    (baseDrift : EuclideanSpace ℝ (Fin n))
    (hfeasible : ∃ correction,
      IsStationarityCorrection
        (supportedKuramotoEdgeDriftMap source target theta) baseDrift correction) :
    ∃ minimum,
      IsStationarityCorrection
        (supportedKuramotoEdgeDriftMap source target theta) baseDrift minimum ∧
      minimum ∈ (supportedKuramotoEdgeDriftMap source target theta).kerᗮ ∧
      ∀ candidate,
        IsStationarityCorrection
          (supportedKuramotoEdgeDriftMap source target theta) baseDrift candidate →
        ‖minimum‖ ≤ ‖candidate‖ :=
  exists_minimumNorm_stationarityCorrection
    (supportedKuramotoEdgeDriftMap source target theta) baseDrift hfeasible

/-- If the carrier's base drift is itself generated by the same supported edge list,
negating all base weights is an exact stationarity witness. This is the finite edge-list
form of the dense-oracle sanity check; it makes no norm-budget claim. -/
theorem neg_baseWeight_is_stationarityCorrection
    (source target : edge → Fin n)
    (theta : EuclideanSpace ℝ (Fin n))
    (baseWeight : EuclideanSpace ℝ edge) :
    IsStationarityCorrection
      (supportedKuramotoEdgeDriftMap source target theta)
      (supportedKuramotoEdgeDrift source target theta baseWeight)
      (-baseWeight) := by
  unfold IsStationarityCorrection
  rw [supportedKuramotoEdgeDriftMap_apply]
  have hneg := (supportedKuramotoEdgeDriftLinear source target theta).map_neg baseWeight
  change supportedKuramotoEdgeDrift source target theta (-baseWeight) =
    -supportedKuramotoEdgeDrift source target theta baseWeight at hneg
  rw [hneg]
  exact add_neg_cancel _

/-- Concrete norm-floor obstruction for the supported Kuramoto edge map. -/
theorem no_bounded_supportedKuramotoCorrection_of_radius_lt_minimum
    (source target : edge → Fin n)
    (theta : EuclideanSpace ℝ (Fin n))
    (baseDrift : EuclideanSpace ℝ (Fin n))
    {minimum : EuclideanSpace ℝ edge} {rho : ℝ}
    (hminimum : IsStationarityCorrection
      (supportedKuramotoEdgeDriftMap source target theta) baseDrift minimum)
    (horthogonal : minimum ∈
      (supportedKuramotoEdgeDriftMap source target theta).kerᗮ)
    (hrho : rho < ‖minimum‖) :
    ¬ ∃ correction,
      IsStationarityCorrection
        (supportedKuramotoEdgeDriftMap source target theta) baseDrift correction ∧
      ‖correction‖ ≤ rho :=
  no_bounded_stationarityCorrection_of_radius_lt_minimum
    (supportedKuramotoEdgeDriftMap source target theta) baseDrift
      hminimum horthogonal hrho

end Foundation.Rung0
