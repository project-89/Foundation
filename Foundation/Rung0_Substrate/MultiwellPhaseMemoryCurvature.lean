/-
Rung 0 — exact curvature of the finite local multiwell phase-memory carrier.

At a phase pattern realizing one stored memory, the second directional derivative of
the actual multiwell energy is the weighted Dirichlet form

  sum_e w_e * (direction(target e) - direction(source e))^2,

where `w_e` is `multiwellStoredCurvatureWeight`.  Thus strict discrimination on every
stored factor gives positive edge weights.  A separate, explicit graph premise says
that zero edge differences are only global gauge directions; under that premise the
Hessian is strictly positive on every nongauge direction.

This file proves a pointwise Hessian statement.  It does not infer a neighbourhood of
positive curvature, a basin, convergence, cue withdrawal, or finite-time recall.
-/
import Mathlib
import Foundation.Rung0_Substrate.MultiwellPhaseMemory

namespace Foundation.Rung0

variable {vertex edge memory : Type*}
variable [Fintype edge] [DecidableEq memory]

/-- The exact first line derivative of one multiwell edge term.  It is named so that
the second derivative can be proved by a second ordinary `HasDerivAt` chain. -/
noncomputable def multiwellEdgeLineDerivative
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (e : edge) (phase direction : vertex → ℝ) (t : ℝ) : ℝ :=
  stiffness e * ∑ b ∈ stored,
    (∏ c ∈ stored.erase b,
      phaseMemoryFactor source target storedGap c e (phaseLine phase direction t)) *
    (Real.sin
        (phaseEdgeGap source target (phaseLine phase direction t) e - storedGap b e) *
      (direction (target e) - direction (source e)))

/-- The named expression above is the derivative of the actual edge potential at every
point of the affine line. -/
theorem multiwellEdgePotential_line_hasDerivAt
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (e : edge) (phase direction : vertex → ℝ) (t : ℝ) :
    HasDerivAt
      (fun s ↦ multiwellEdgePotential
        source target stiffness storedGap stored e (phaseLine phase direction s))
      (multiwellEdgeLineDerivative
        source target stiffness storedGap stored e phase direction t) t := by
  let factor : memory → ℝ → ℝ := fun b s ↦
    phaseMemoryFactor source target storedGap b e (phaseLine phase direction s)
  let factorDeriv : memory → ℝ := fun b ↦
    Real.sin
        (phaseEdgeGap source target (phaseLine phase direction t) e - storedGap b e) *
      (direction (target e) - direction (source e))
  have hfactor : ∀ b ∈ stored, HasDerivAt (factor b) (factorDeriv b) t := by
    intro b hb
    simpa [factor, factorDeriv] using
      phaseMemoryFactor_line_hasDerivAt
        source target storedGap b e phase direction t
  have hproduct := HasDerivAt.fun_finsetProd hfactor
  have hscaled := hproduct.const_mul (stiffness e)
  simpa [multiwellEdgePotential, multiwellEdgeLineDerivative, factor, factorDeriv,
    smul_eq_mul] using hscaled

/-- The exact first line derivative of the complete finite edge sum. -/
noncomputable def multiwellPhaseLineDerivative
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (phase direction : vertex → ℝ) (t : ℝ) : ℝ :=
  ∑ e, multiwellEdgeLineDerivative
    source target stiffness storedGap stored e phase direction t

theorem multiwellPhasePotential_line_hasDerivAt
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (phase direction : vertex → ℝ) (t : ℝ) :
    HasDerivAt
      (fun s ↦ multiwellPhasePotential
        source target stiffness storedGap stored (phaseLine phase direction s))
      (multiwellPhaseLineDerivative
        source target stiffness storedGap stored phase direction t) t := by
  unfold multiwellPhasePotential multiwellPhaseLineDerivative
  exact HasDerivAt.fun_sum fun e _ ↦
    multiwellEdgePotential_line_hasDerivAt
      source target stiffness storedGap stored e phase direction t

/-- Pointwise derivative equality used to ensure the curvature theorem concerns the
actual potential rather than an independently labelled quadratic surrogate. -/
theorem multiwellPhasePotential_line_deriv_eq
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (phase direction : vertex → ℝ) :
    deriv (fun s ↦ multiwellPhasePotential
      source target stiffness storedGap stored (phaseLine phase direction s)) =
      multiwellPhaseLineDerivative
        source target stiffness storedGap stored phase direction :=
  funext fun t ↦
    (multiwellPhasePotential_line_hasDerivAt
      source target stiffness storedGap stored phase direction t).deriv

/-- At a realized stored pattern, differentiating one edge's exact first derivative
produces its stored curvature weight times the squared edge-direction difference. -/
theorem multiwellEdgeLineDerivative_hasDerivAt_zero
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (a : memory) (ha : a ∈ stored) (e : edge) (phase direction : vertex → ℝ)
    (hrealizes : RealizesPhaseMemory source target storedGap a phase) :
    HasDerivAt
      (multiwellEdgeLineDerivative
        source target stiffness storedGap stored e phase direction)
      (multiwellStoredCurvatureWeight stiffness storedGap stored a e *
        (direction (target e) - direction (source e)) ^ 2) 0 := by
  unfold multiwellEdgeLineDerivative multiwellStoredCurvatureWeight
  let slope : ℝ := direction (target e) - direction (source e)
  let factor : memory → ℝ → ℝ := fun b t ↦
    phaseMemoryFactor source target storedGap b e (phaseLine phase direction t)
  let factorDeriv : memory → ℝ → ℝ := fun b t ↦
    Real.sin
        (phaseEdgeGap source target (phaseLine phase direction t) e - storedGap b e) *
      slope
  have hfactor : ∀ b, HasDerivAt (factor b) (factorDeriv b 0) 0 := by
    intro b
    simpa [factor, factorDeriv, slope] using
      phaseMemoryFactor_line_hasDerivAt
        source target storedGap b e phase direction 0
  have hfactorDeriv : ∀ b, HasDerivAt (factorDeriv b)
      (Real.cos (phaseEdgeGap source target phase e - storedGap b e) * slope ^ 2) 0 := by
    intro b
    let base : ℝ := phaseEdgeGap source target phase e - storedGap b e
    have hlinear : HasDerivAt (fun t : ℝ ↦ base + t * slope) slope 0 := by
      exact (hasDerivAt_mul_const (x := 0) slope).const_add base
    have hsimple : HasDerivAt
        (fun t : ℝ ↦ Real.sin (base + t * slope) * slope)
        (Real.cos base * slope ^ 2) 0 := by
      simpa [mul_comm, mul_left_comm, mul_assoc, pow_two] using
        hlinear.sin.const_mul slope
    convert hsimple using 1
    · funext t
      dsimp [factorDeriv, base, slope]
      unfold phaseEdgeGap phaseLine
      congr 2
      ring
  have hfactorA0 : factor a 0 = 0 := by
    dsimp [factor]
    rw [show phaseLine phase direction 0 = phase by funext i; simp [phaseLine]]
    exact phaseMemoryFactor_eq_zero_of_realizes
      source target storedGap a phase hrealizes e
  have hfactorDerivA0 : factorDeriv a 0 = 0 := by
    dsimp [factorDeriv]
    rw [show phaseLine phase direction 0 = phase by funext i; simp [phaseLine]]
    rw [(hrealizes e).2]
    ring
  have hfactorValue : ∀ c,
      factor c 0 = 1 - Real.cos (storedGap a e - storedGap c e) := by
    intro c
    dsimp [factor]
    rw [show phaseLine phase direction 0 = phase by funext i; simp [phaseLine]]
    unfold phaseMemoryFactor
    have harg : phaseEdgeGap source target phase e - storedGap c e =
        (phaseEdgeGap source target phase e - storedGap a e) +
          (storedGap a e - storedGap c e) := by ring
    rw [harg, Real.cos_add, (hrealizes e).1, (hrealizes e).2]
    ring
  let curvature : ℝ := (∏ c ∈ stored.erase a, factor c 0) * slope ^ 2
  let termDerivative : memory → ℝ := fun b ↦ if b = a then curvature else 0
  have hterms : ∀ b ∈ stored, HasDerivAt
      (fun t ↦ (∏ c ∈ stored.erase b, factor c t) * factorDeriv b t)
      (termDerivative b) 0 := by
    intro b hb
    by_cases hba : b = a
    · subst b
      have hrest := HasDerivAt.fun_finsetProd (u := stored.erase a)
        (fun c hc ↦ hfactor c)
      have hterm := hrest.mul (hfactorDeriv a)
      have hterm' : HasDerivAt
          (fun t ↦ (∏ c ∈ stored.erase a, factor c t) * factorDeriv a t)
          curvature 0 := by
        apply hterm.congr_deriv
        dsimp [curvature]
        rw [hfactorDerivA0, (hrealizes e).1]
        ring
      simpa [termDerivative] using hterm'
    · have haerase : a ∈ stored.erase b := Finset.mem_erase.mpr ⟨Ne.symm hba, ha⟩
      have hrestZero : HasDerivAt
          (fun t ↦ ∏ c ∈ stored.erase b, factor c t) 0 0 := by
        simpa [multiwellEdgePotential, factor] using
          (multiwellEdgePotential_line_hasDerivAt_zero
            source target (fun _ ↦ (1 : ℝ)) storedGap (stored.erase b)
              a haerase e phase direction hrealizes)
      have hrestValue : (∏ c ∈ stored.erase b, factor c 0) = 0 :=
        Finset.prod_eq_zero haerase hfactorA0
      have hterm := hrestZero.mul (hfactorDeriv b)
      have hterm' : HasDerivAt
          (fun t ↦ (∏ c ∈ stored.erase b, factor c t) * factorDeriv b t)
          0 0 := by
        apply hterm.congr_deriv
        rw [hrestValue]
        ring
      simpa [termDerivative, hba] using hterm'
  have hsum : HasDerivAt
      (fun t ↦ ∑ b ∈ stored,
        (∏ c ∈ stored.erase b, factor c t) * factorDeriv b t)
      ((∏ c ∈ stored.erase a, factor c 0) * slope ^ 2) 0 := by
    have hsumRaw := HasDerivAt.fun_sum hterms
    apply hsumRaw.congr_deriv
    simp [termDerivative, curvature, ha]
  have hproductValue :
      (∏ c ∈ stored.erase a, factor c 0) =
        ∏ c ∈ stored.erase a,
          (1 - Real.cos (storedGap a e - storedGap c e)) := by
    exact Finset.prod_congr rfl fun c hc ↦ hfactorValue c
  have hscaled := hsum.const_mul (stiffness e)
  simpa [factor, factorDeriv, slope, hproductValue, mul_assoc] using hscaled

/-- The derivative of the complete exact first-line-derivative expression is the
weighted Dirichlet form at a realized memory. -/
theorem multiwellPhaseLineDerivative_hasDerivAt_zero
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (a : memory) (ha : a ∈ stored) (phase direction : vertex → ℝ)
    (hrealizes : RealizesPhaseMemory source target storedGap a phase) :
    HasDerivAt
      (multiwellPhaseLineDerivative
        source target stiffness storedGap stored phase direction)
      (∑ e, multiwellStoredCurvatureWeight stiffness storedGap stored a e *
        (direction (target e) - direction (source e)) ^ 2) 0 := by
  unfold multiwellPhaseLineDerivative
  exact HasDerivAt.fun_sum fun e _ ↦
    multiwellEdgeLineDerivative_hasDerivAt_zero
      source target stiffness storedGap stored a ha e phase direction hrealizes

/-- The second directional derivative of the actual multiwell carrier energy is exactly
the stored-weight Dirichlet quadratic form. -/
theorem multiwellPhasePotential_line_secondDeriv
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (a : memory) (ha : a ∈ stored) (phase direction : vertex → ℝ)
    (hrealizes : RealizesPhaseMemory source target storedGap a phase) :
    deriv (deriv (fun t ↦ multiwellPhasePotential
      source target stiffness storedGap stored (phaseLine phase direction t))) 0 =
      ∑ e, multiwellStoredCurvatureWeight stiffness storedGap stored a e *
        (direction (target e) - direction (source e)) ^ 2 := by
  rw [multiwellPhasePotential_line_deriv_eq
    source target stiffness storedGap stored phase direction]
  exact (multiwellPhaseLineDerivative_hasDerivAt_zero
    source target stiffness storedGap stored a ha phase direction hrealizes).deriv

/-- Strictly positive stiffness and strict periodic discrimination from every other
stored gap make the realized memory's edge-curvature weight strictly positive. -/
theorem multiwellStoredCurvatureWeight_pos
    (stiffness : edge → ℝ) (storedGap : memory → edge → ℝ)
    (stored : Finset memory) (a : memory) (e : edge)
    (hstiffness : 0 < stiffness e)
    (hdiscriminates : ∀ b ∈ stored.erase a,
      Real.cos (storedGap a e - storedGap b e) < 1) :
    0 < multiwellStoredCurvatureWeight stiffness storedGap stored a e := by
  unfold multiwellStoredCurvatureWeight
  exact mul_pos hstiffness (Finset.prod_pos fun b hb ↦
    sub_pos.mpr (hdiscriminates b hb))

/-- Global gauge directions are the constant phase directions. -/
def IsGlobalPhaseGauge (direction : vertex → ℝ) : Prop :=
  ∃ c, ∀ i, direction i = c

/-- Abstract finite-graph connectivity interface: if every physical edge sees zero
difference, the direction must be global gauge.  Connected spanning edge sets satisfy
this premise; the graph-theoretic derivation is intentionally kept separate. -/
def EdgeDifferencesDetectGlobalGauge
    (source target : edge → vertex) : Prop :=
  ∀ direction : vertex → ℝ,
    (∀ e, direction (target e) = direction (source e)) →
      IsGlobalPhaseGauge direction

/-- Positive finite edge weights plus the explicit gauge-detection/coercivity premise
make the Dirichlet form strictly positive on every nongauge direction. -/
theorem weightedEdgeDirichlet_pos_of_detectsGauge
    (source target : edge → vertex) (weight : edge → ℝ)
    (direction : vertex → ℝ)
    (hweight : ∀ e, 0 < weight e)
    (hdetects : EdgeDifferencesDetectGlobalGauge source target)
    (hnongauge : ¬ IsGlobalPhaseGauge direction) :
    0 < ∑ e, weight e *
      (direction (target e) - direction (source e)) ^ 2 := by
  have hedge : ∃ e, direction (target e) ≠ direction (source e) := by
    by_contra hnone
    apply hnongauge
    apply hdetects direction
    intro e
    by_contra he
    exact hnone ⟨e, he⟩
  obtain ⟨e, he⟩ := hedge
  have hnonneg : ∀ j ∈ (Finset.univ : Finset edge),
      0 ≤ weight j * (direction (target j) - direction (source j)) ^ 2 := by
    intro j hj
    exact mul_nonneg (le_of_lt (hweight j)) (sq_nonneg _)
  have hpositive :
      0 < weight e * (direction (target e) - direction (source e)) ^ 2 := by
    exact mul_pos (hweight e) (sq_pos_of_ne_zero (sub_ne_zero.mpr he))
  exact Finset.sum_pos' hnonneg ⟨e, Finset.mem_univ e, hpositive⟩

/-- Honest transverse-positivity capstone.  Strict discrimination supplies the positive
weights; graph connectivity enters only through `EdgeDifferencesDetectGlobalGauge`.
The conclusion is pointwise Hessian positivity, not a basin or recall theorem. -/
theorem multiwellPhasePotential_line_secondDeriv_pos_of_discrimination
    (source target : edge → vertex) (stiffness : edge → ℝ)
    (storedGap : memory → edge → ℝ) (stored : Finset memory)
    (a : memory) (ha : a ∈ stored) (phase direction : vertex → ℝ)
    (hrealizes : RealizesPhaseMemory source target storedGap a phase)
    (hstiffness : ∀ e, 0 < stiffness e)
    (hdiscriminates : ∀ e b, b ∈ stored.erase a →
      Real.cos (storedGap a e - storedGap b e) < 1)
    (hdetects : EdgeDifferencesDetectGlobalGauge source target)
    (hnongauge : ¬ IsGlobalPhaseGauge direction) :
    0 < deriv (deriv (fun t ↦ multiwellPhasePotential
      source target stiffness storedGap stored (phaseLine phase direction t))) 0 := by
  rw [multiwellPhasePotential_line_secondDeriv
    source target stiffness storedGap stored a ha phase direction hrealizes]
  exact weightedEdgeDirichlet_pos_of_detectsGauge
    source target
      (multiwellStoredCurvatureWeight stiffness storedGap stored a)
      direction
      (fun e ↦ multiwellStoredCurvatureWeight_pos
        stiffness storedGap stored a e (hstiffness e)
          (fun b hb ↦ hdiscriminates e b hb))
      hdetects hnongauge

end Foundation.Rung0
