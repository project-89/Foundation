import Mathlib

namespace Foundation.Rung0

open InnerProductSpace

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- An affine correction `x` makes the nominated drift stationary. -/
def IsStationarityCorrection (A : E →L[ℝ] F) (baseDrift : F) (x : E) : Prop :=
  baseDrift + A x = 0

/-- The stationarity equation is solvable exactly when the negative base drift lies in the
range of the supported edge-to-drift map. -/
theorem exists_stationarityCorrection_iff_neg_mem_range
    (A : E →L[ℝ] F) (baseDrift : F) :
    (∃ x, IsStationarityCorrection A baseDrift x) ↔ -baseDrift ∈ A.range := by
  constructor
  · rintro ⟨x, hx⟩
    refine ⟨x, ?_⟩
    exact eq_neg_of_add_eq_zero_right hx
  · rintro ⟨x, hx⟩
    refine ⟨x, ?_⟩
    unfold IsStationarityCorrection
    calc
      baseDrift + A x = baseDrift + (-baseDrift) := congrArg (baseDrift + ·) hx
      _ = 0 := add_neg_cancel baseDrift

/-- Two exact stationarity corrections differ only by a null direction of the supported map. -/
theorem sub_mem_ker_of_stationarityCorrections
    (A : E →L[ℝ] F) (baseDrift : F) {x y : E}
    (hx : IsStationarityCorrection A baseDrift x)
    (hy : IsStationarityCorrection A baseDrift y) :
    x - y ∈ A.ker := by
  rw [LinearMap.mem_ker, map_sub, sub_eq_zero]
  exact (eq_neg_of_add_eq_zero_right hx).trans (eq_neg_of_add_eq_zero_right hy).symm

/-- A stationarity correction orthogonal to the nullspace is no larger than any other exact
correction. This is the coordinate-free minimum-norm characterization used by a pseudoinverse. -/
theorem norm_le_of_stationarityCorrection_mem_ker_orthogonal
    (A : E →L[ℝ] F) (baseDrift : F) {minimum candidate : E}
    (hminimum : IsStationarityCorrection A baseDrift minimum)
    (horthogonal : minimum ∈ A.kerᗮ)
    (hcandidate : IsStationarityCorrection A baseDrift candidate) :
    ‖minimum‖ ≤ ‖candidate‖ := by
  have hdifference : candidate - minimum ∈ A.ker :=
    sub_mem_ker_of_stationarityCorrections A baseDrift hcandidate hminimum
  have hdifference' : candidate - minimum ∈ (A.kerᗮ)ᗮ :=
    A.ker.le_orthogonal_orthogonal hdifference
  have hprojection : A.kerᗮ.starProjection candidate = minimum :=
    Submodule.eq_starProjection_of_mem_orthogonal horthogonal hdifference'
  rw [← hprojection]
  exact Submodule.norm_starProjection_apply_le A.kerᗮ candidate

/-- Every solvable finite-dimensional stationarity equation has a kernel-orthogonal, hence
minimum-norm, correction. The construction removes the nullspace projection from any solution. -/
theorem exists_minimumNorm_stationarityCorrection
    (A : E →L[ℝ] F) (baseDrift : F)
    (hfeasible : ∃ x, IsStationarityCorrection A baseDrift x) :
    ∃ minimum,
      IsStationarityCorrection A baseDrift minimum ∧
      minimum ∈ A.kerᗮ ∧
      ∀ candidate, IsStationarityCorrection A baseDrift candidate →
        ‖minimum‖ ≤ ‖candidate‖ := by
  obtain ⟨x, hx⟩ := hfeasible
  let minimum := x - A.ker.starProjection x
  have horthogonal : minimum ∈ A.kerᗮ := by
    exact Submodule.sub_starProjection_mem_orthogonal x
  have hprojectedKer : A.ker.starProjection x ∈ A.ker :=
    Submodule.starProjection_apply_mem A.ker x
  have hprojectedZero : A (A.ker.starProjection x) = 0 := hprojectedKer
  have hminimum : IsStationarityCorrection A baseDrift minimum := by
    unfold IsStationarityCorrection
    dsimp [minimum]
    rw [map_sub, hprojectedZero, sub_zero]
    exact hx
  refine ⟨minimum, hminimum, horthogonal, ?_⟩
  intro candidate hcandidate
  exact norm_le_of_stationarityCorrection_mem_ker_orthogonal
    A baseDrift hminimum horthogonal hcandidate

/-- A certified minimum correction above the permitted norm proves that the bounded write
cannot make the nominated state stationary. -/
theorem no_stationarityCorrection_of_normBudget_lt_minimum
    (A : E →L[ℝ] F) (baseDrift : F) {minimum budget : E}
    (hminimum : IsStationarityCorrection A baseDrift minimum)
    (horthogonal : minimum ∈ A.kerᗮ)
    (hbudget : ‖budget‖ < ‖minimum‖) :
    ¬ IsStationarityCorrection A baseDrift budget := by
  intro hstationary
  have hle := norm_le_of_stationarityCorrection_mem_ker_orthogonal
    A baseDrift hminimum horthogonal hstationary
  exact (not_lt_of_ge hle) hbudget

/-- Ball-budget form: if `rho` is below the minimum correction norm, there is no exact
stationarity correction with norm at most `rho`. -/
theorem no_bounded_stationarityCorrection_of_radius_lt_minimum
    (A : E →L[ℝ] F) (baseDrift : F) {minimum : E} {rho : ℝ}
    (hminimum : IsStationarityCorrection A baseDrift minimum)
    (horthogonal : minimum ∈ A.kerᗮ)
    (hrho : rho < ‖minimum‖) :
    ¬ ∃ x, IsStationarityCorrection A baseDrift x ∧ ‖x‖ ≤ rho := by
  rintro ⟨x, hx, hxnorm⟩
  have hle := norm_le_of_stationarityCorrection_mem_ker_orthogonal
    A baseDrift hminimum horthogonal hx
  linarith

end Foundation.Rung0
