/-
Rung 0 — finite local multiwell phase-memory algebra.

For each physical edge, one factor `1 - cos(edge phase gap - stored gap)` is kept for
each supplied memory.  The edge potential is the product of those factors.  At any
stored phase pattern its own factor has value zero and directional derivative zero, so
the complete finite edge-sum is stationary.  Inserting another memory factor therefore
preserves stationarity of every prior stored pattern.

This is a constructive nonlinear carrier, not a fixed-complexity capacity theorem.  Its
parameter/harmonic order grows with the stored set.  Stationarity also does not imply a
stable or addressable basin: insertion can flatten prior curvature, and hybrid zero-energy
patterns can exist.  Those obligations are deliberately outside this first algebraic file.
-/
import Mathlib

namespace Foundation.Rung0

variable {vertex edge memory : Type*}
variable [Fintype edge] [DecidableEq memory]

/-- Gauge-invariant phase gap on one oriented physical edge. -/
def phaseEdgeGap (source target : edge → vertex) (phase : vertex → ℝ) (e : edge) : ℝ :=
  phase (target e) - phase (source e)

/-- One periodic well factor for one stored edge gap. -/
noncomputable def phaseMemoryFactor
    (source target : edge → vertex) (storedGap : memory → edge → ℝ)
    (a : memory) (e : edge) (phase : vertex → ℝ) : ℝ :=
  1 - Real.cos (phaseEdgeGap source target phase e - storedGap a e)

/-- A phase pattern realizes a supplied memory modulo the full periodic information needed
by the factor's value and first derivative. -/
def RealizesPhaseMemory
    (source target : edge → vertex) (storedGap : memory → edge → ℝ)
    (a : memory) (phase : vertex → ℝ) : Prop :=
  ∀ e,
    Real.cos (phaseEdgeGap source target phase e - storedGap a e) = 1 ∧
    Real.sin (phaseEdgeGap source target phase e - storedGap a e) = 0

/-- One edge's product-of-wells potential over a finite stored set. -/
noncomputable def multiwellEdgePotential
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (e : edge) (phase : vertex → ℝ) : ℝ :=
  stiffness e * ∏ a ∈ stored, phaseMemoryFactor source target storedGap a e phase

/-- The shared carrier energy: a sum of local multiwell edge potentials. -/
noncomputable def multiwellPhasePotential
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (phase : vertex → ℝ) : ℝ :=
  ∑ e, multiwellEdgePotential source target stiffness storedGap stored e phase

/-- An affine phase line used to state directional stationarity without choosing a gauge. -/
def phaseLine (phase direction : vertex → ℝ) (t : ℝ) : vertex → ℝ :=
  fun i ↦ phase i + t * direction i

theorem phaseMemoryFactor_eq_zero_of_realizes
    (source target : edge → vertex) (storedGap : memory → edge → ℝ)
    (a : memory) (phase : vertex → ℝ)
    (hrealizes : RealizesPhaseMemory source target storedGap a phase) (e : edge) :
    phaseMemoryFactor source target storedGap a e phase = 0 := by
  unfold phaseMemoryFactor
  rw [(hrealizes e).1]
  ring

/-- Every individual factor has the explicit line derivative
`sin(offset) * (direction_target - direction_source)`. -/
theorem phaseMemoryFactor_line_hasDerivAt
    (source target : edge → vertex) (storedGap : memory → edge → ℝ)
    (a : memory) (e : edge) (phase direction : vertex → ℝ) (t : ℝ) :
    HasDerivAt
      (fun s ↦ phaseMemoryFactor source target storedGap a e (phaseLine phase direction s))
      (Real.sin
          (phaseEdgeGap source target (phaseLine phase direction t) e - storedGap a e) *
        (direction (target e) - direction (source e))) t := by
  let base : ℝ := phaseEdgeGap source target phase e - storedGap a e
  let slope : ℝ := direction (target e) - direction (source e)
  have hlinear : HasDerivAt
      (fun s : ℝ ↦ base + s * slope) slope t := by
    exact (hasDerivAt_mul_const (x := t) slope).const_add base
  have hsimple : HasDerivAt (fun s ↦ 1 - Real.cos (base + s * slope))
      (Real.sin (base + t * slope) * slope) t := by
    convert (hasDerivAt_const t (1 : ℝ)).sub hlinear.cos using 1 <;> ring
  convert hsimple using 1
  · funext s
    dsimp [base, slope]
    unfold phaseMemoryFactor phaseEdgeGap phaseLine
    congr 2
    ring
  · dsimp [base, slope]
    unfold phaseEdgeGap phaseLine
    congr 2
    ring

/-- The stored factor's directional derivative vanishes at its realized phase pattern. -/
theorem phaseMemoryFactor_line_hasDerivAt_zero_of_realizes
    (source target : edge → vertex) (storedGap : memory → edge → ℝ)
    (a : memory) (e : edge) (phase direction : vertex → ℝ)
    (hrealizes : RealizesPhaseMemory source target storedGap a phase) :
    HasDerivAt
      (fun t ↦ phaseMemoryFactor source target storedGap a e (phaseLine phase direction t))
      0 0 := by
  convert phaseMemoryFactor_line_hasDerivAt
    source target storedGap a e phase direction 0 using 1
  rw [show phaseLine phase direction 0 = phase by funext i; simp [phaseLine]]
  rw [(hrealizes e).2]
  ring

/-- At a realized member of the finite stored set, the complete product on one edge has
zero directional derivative.  The proof is the exact product rule: the nominated term has
zero derivative, while every other derivative term retains the nominated zero factor. -/
theorem multiwellEdgePotential_line_hasDerivAt_zero
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (a : memory) (ha : a ∈ stored) (e : edge) (phase direction : vertex → ℝ)
    (hrealizes : RealizesPhaseMemory source target storedGap a phase) :
    HasDerivAt
      (fun t ↦ multiwellEdgePotential
        source target stiffness storedGap stored e (phaseLine phase direction t))
      0 0 := by
  let factor : memory → ℝ → ℝ := fun b t ↦
    phaseMemoryFactor source target storedGap b e (phaseLine phase direction t)
  let factorDeriv : memory → ℝ := fun b ↦
    Real.sin (phaseEdgeGap source target phase e - storedGap b e) *
      (direction (target e) - direction (source e))
  have hfactor : ∀ b ∈ stored, HasDerivAt (factor b) (factorDeriv b) 0 := by
    intro b hb
    simpa [factor, factorDeriv, phaseLine, phaseEdgeGap] using
      phaseMemoryFactor_line_hasDerivAt
        source target storedGap b e phase direction 0
  have hproduct := HasDerivAt.fun_finsetProd hfactor
  have hsum :
      (∑ b ∈ stored, (∏ c ∈ stored.erase b, factor c 0) • factorDeriv b) = 0 := by
    apply Finset.sum_eq_zero
    intro b hb
    by_cases hba : b = a
    · subst b
      have hzero : factorDeriv a = 0 := by
        simp [factorDeriv, (hrealizes e).2]
      rw [hzero, smul_zero]
    · have haerase : a ∈ stored.erase b := Finset.mem_erase.mpr ⟨Ne.symm hba, ha⟩
      have hzero : factor a 0 = 0 := by
        change phaseMemoryFactor source target storedGap a e
          (phaseLine phase direction 0) = 0
        rw [show phaseLine phase direction 0 = phase by funext i; simp [phaseLine]]
        exact phaseMemoryFactor_eq_zero_of_realizes
          source target storedGap a phase hrealizes e
      have hprod : (∏ c ∈ stored.erase b, factor c 0) = 0 := by
        exact Finset.prod_eq_zero haerase hzero
      rw [hprod, zero_smul]
  unfold multiwellEdgePotential
  have hscaled := hproduct.const_mul (stiffness e)
  rw [hsum, mul_zero] at hscaled
  simpa [factor] using hscaled

/-- Every realized stored pattern is directionally stationary for the complete shared
multiwell carrier energy. -/
theorem multiwellPhasePotential_line_hasDerivAt_zero
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (a : memory) (ha : a ∈ stored) (phase direction : vertex → ℝ)
    (hrealizes : RealizesPhaseMemory source target storedGap a phase) :
    HasDerivAt
      (fun t ↦ multiwellPhasePotential
        source target stiffness storedGap stored (phaseLine phase direction t))
      0 0 := by
  unfold multiwellPhasePotential
  simpa using HasDerivAt.fun_sum (fun e _ ↦
    multiwellEdgePotential_line_hasDerivAt_zero
      source target stiffness storedGap stored a ha e phase direction hrealizes)

/-- Appending a new memory factor preserves directional stationarity of every prior
realized stored pattern.  It does not claim preservation of positive curvature. -/
theorem multiwellPhasePotential_insert_preserves_prior_stationarity
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (newMemory prior : memory) (hprior : prior ∈ stored)
    (phase direction : vertex → ℝ)
    (hrealizes : RealizesPhaseMemory source target storedGap prior phase) :
    HasDerivAt
      (fun t ↦ multiwellPhasePotential source target stiffness storedGap
        (insert newMemory stored) (phaseLine phase direction t))
      0 0 :=
  multiwellPhasePotential_line_hasDerivAt_zero
    source target stiffness storedGap (insert newMemory stored) prior
      (Finset.mem_insert_of_mem hprior) phase direction hrealizes

/-! ## Exact curvature-coefficient bookkeeping

The actual second-directional-derivative identity is a separate next proof.  The finite
coefficient below is the one that identity exposes at memory `a`: every other stored
factor is evaluated at `a`'s edge gap.  Recording its insertion law here prevents the
stationarity theorem from being misread as automatic stability retention. -/

/-- Candidate edge weight in the stored-pattern Hessian quadratic form. -/
noncomputable def multiwellStoredCurvatureWeight
    (stiffness : edge → ℝ) (storedGap : memory → edge → ℝ)
    (stored : Finset memory) (a : memory) (e : edge) : ℝ :=
  stiffness e * ∏ b ∈ stored.erase a,
    (1 - Real.cos (storedGap a e - storedGap b e))

/-- Nonnegative stiffness gives a nonnegative stored-pattern curvature coefficient. -/
theorem multiwellStoredCurvatureWeight_nonneg
    (stiffness : edge → ℝ) (storedGap : memory → edge → ℝ)
    (stored : Finset memory) (a : memory) (e : edge)
    (hstiffness : 0 ≤ stiffness e) :
    0 ≤ multiwellStoredCurvatureWeight stiffness storedGap stored a e := by
  unfold multiwellStoredCurvatureWeight
  exact mul_nonneg hstiffness (Finset.prod_nonneg fun b _ ↦
    sub_nonneg.mpr (Real.cos_le_one _))

/-- Inserting a genuinely new memory multiplies every prior edge-curvature coefficient
by one explicit discrimination factor.  That factor is nonnegative but may be zero or
smaller than one, so this identity proves why stationarity preservation alone cannot be
sold as basin preservation. -/
theorem multiwellStoredCurvatureWeight_insert
    (stiffness : edge → ℝ) (storedGap : memory → edge → ℝ)
    (stored : Finset memory) (newMemory prior : memory) (e : edge)
    (hnew : newMemory ∉ stored) (hne : newMemory ≠ prior) :
    multiwellStoredCurvatureWeight stiffness storedGap
        (insert newMemory stored) prior e =
      multiwellStoredCurvatureWeight stiffness storedGap stored prior e *
        (1 - Real.cos (storedGap prior e - storedGap newMemory e)) := by
  unfold multiwellStoredCurvatureWeight
  rw [Finset.erase_insert_of_ne hne]
  rw [Finset.prod_insert]
  · ring
  · exact fun hmem ↦ hnew (Finset.erase_subset prior stored hmem)

/-- If the new and prior memories have the same periodic gap on an edge, that edge's
prior curvature coefficient is annihilated after insertion. -/
theorem multiwellStoredCurvatureWeight_insert_eq_zero_of_cos_eq_one
    (stiffness : edge → ℝ) (storedGap : memory → edge → ℝ)
    (stored : Finset memory) (newMemory prior : memory) (e : edge)
    (hnew : newMemory ∉ stored) (hne : newMemory ≠ prior)
    (hcollision : Real.cos (storedGap prior e - storedGap newMemory e) = 1) :
    multiwellStoredCurvatureWeight stiffness storedGap
        (insert newMemory stored) prior e = 0 := by
  rw [multiwellStoredCurvatureWeight_insert
    stiffness storedGap stored newMemory prior e hnew hne, hcollision]
  ring

end Foundation.Rung0
