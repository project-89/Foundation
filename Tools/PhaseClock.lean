/-
What can be recovered from the directional rates of the hidden phase?
A is a dimensionless score at the current living couplings. The clock scaling
below is pointwise in those couplings. There is no time-rescaling assertion for
the joint dynamics when only the phase mobility changes.
-/
import Foundation.Rung0_Substrate.FinitePhaseGridGeneratorConsistency

set_option autoImplicit false
noncomputable section
namespace PhaseClock
open Foundation.Rung0.FinitePhaseGridGeneratorConsistency
open Foundation.Rung0.FiniteMarkovThermodynamics
open Foundation.Rung0.FiniteNonequilibriumFreeEnergy
open Foundation.Rung0.SparseNoisyOscillatorThermodynamics

variable {S : Type*} {Allowed : S → S → Prop}
variable (W : SymmetricSupportedAttempts S Allowed) (A : S → ℝ)
variable {D h : ℝ} (hD : 0 < D) (hh : 0 < h)

/-- The symmetric local multiplier may vanish off the graph. The thermal rate
already supplies the inverse squared mesh width. -/
def rates (hD : 0 < D) (hh : 0 < h) : ReversibleSparseMarkovRates S where
  rate x y := W.attempt x y * thermalEdgeRate D 1 h (fun i => -A i) x y
  diagonal_zero x := by rw [W.zero_of_forbidden x x (W.allowed_irrefl x), zero_mul]
  nonnegative x y := by
    by_cases hxy : Allowed x y
    · exact (mul_pos (W.positive_of_allowed x y hxy)
        (thermalEdgeRate_positive _ _ _ _ _ _ hD one_pos hh)).le
    rw [W.zero_of_forbidden x y hxy, zero_mul]
  reciprocal_support x y := by
    by_cases hxy : Allowed x y
    · exact iff_of_true (mul_pos (W.positive_of_allowed x y hxy)
        (thermalEdgeRate_positive _ _ _ _ _ _ hD one_pos hh))
        (mul_pos (W.positive_of_allowed y x ((W.allowed_symmetric x y).mp hxy))
        (thermalEdgeRate_positive _ _ _ _ _ _ hD one_pos hh))
    rw [W.zero_of_forbidden x y hxy,
      W.zero_of_forbidden y x (mt (W.allowed_symmetric x y).mpr hxy), zero_mul, zero_mul]

theorem rate_eq (x y : S) :
    (rates W A hD hh).rate x y =
      D * W.attempt x y / h^2 * Real.exp ((A y - A x) / 2) := by
  unfold rates thermalEdgeRate
  dsimp
  rw [show -(1 / 2 : ℝ) * (-A y - -A x) = (A y - A x) / 2 by ring]
  ring

/-- Scores can be read from directional rate ratios on allowed edges, independent
of the clock. This does not identify an additive score constant. -/
theorem log_ratio {x y : S} (hxy : Allowed x y) :
    Real.log ((rates W A hD hh).rate x y / (rates W A hD hh).rate y x) =
      A y - A x := by
  change Real.log (W.attempt x y * _ / (W.attempt y x * _)) = _
  rw [← W.symmetric x y, mul_div_mul_left _ _ (W.positive_of_allowed x y hxy).ne',
    log_thermalEdgeRate_ratio _ _ _ _ _ _ hD one_pos hh]
  ring

/-- In contrast the product contains the clock and loses the score. -/
theorem rate_product (x y : S) :
    (rates W A hD hh).rate x y * (rates W A hD hh).rate y x =
      (D * W.attempt x y / h^2)^2 := by
  rw [rate_eq, rate_eq, ← W.symmetric x y, mul_mul_mul_comm, ← Real.exp_add,
    show (A y - A x) / 2 + (A x - A y) / 2 = 0 by ring, Real.exp_zero, mul_one, ← sq]

/-- Knowing both directional rates, the mesh and the local attempt weight
determines the mobility. The ratio alone discards this information. -/
theorem recover_mobility {x y : S} (hxy : Allowed x y) :
    Real.sqrt ((rates W A hD hh).rate x y * (rates W A hD hh).rate y x) *
      h^2 / W.attempt x y = D := by
  have hw := W.positive_of_allowed x y hxy
  rw [rate_product, Real.sqrt_sq (by positivity)]
  field_simp

variable [Fintype S] [Nonempty S]

/-- The same normalized exp(A) weights work at every positive speed, even
on a disconnected graph. Uniqueness would require further assumptions. -/
theorem balance :
    (rates W A hD hh).DetailedBalance (gibbsEquilibrium 1 (fun i => -A i)) := by
  intro x y
  rw [rate_eq, rate_eq, ← W.symmetric x y]
  simp only [gibbsEquilibrium, neg_mul_neg, one_mul]
  rw [div_mul_eq_mul_div (Real.exp (A x)), div_mul_eq_mul_div (Real.exp (A y)),
    mul_left_comm (Real.exp (A x)),
    mul_left_comm (Real.exp (A y)), ← Real.exp_add, ← Real.exp_add,
    show A x + (A y - A x) / 2 = A y + (A x - A y) / 2 by ring]

theorem stationary (x : S) :
    (rates W A hD hh).probabilityVelocity (gibbsEquilibrium 1 (fun i => -A i)) x = 0 :=
  (rates W A hD hh).stationary_of_detailedBalance _ (balance W A hD hh) x

/-- Backward generator acting on a real observable. -/
def generator (G : ReversibleSparseMarkovRates S) (f : S → ℝ) (x : S) : ℝ :=
  ∑ y, G.rate x y * (f y - f x)

omit [Nonempty S] in
theorem generator_scale (f : S → ℝ) (x : S) :
    generator (rates W A hD hh) f x =
      D * generator (rates W A one_pos hh) f x := by
  unfold generator
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [rate_eq, rate_eq]
  ring

omit [Nonempty S] in
/-- At the same visible state, eigenfunctions are unchanged and their decay
rates are multiplied by D. No assumption of a unique or nonzero decay mode. -/
theorem decay_mode_iff (f : S → ℝ) (lam : ℝ) :
    (∀ x, generator (rates W A hD hh) f x = -(D * lam) * f x) ↔
    (∀ x, generator (rates W A one_pos hh) f x = -lam * f x) := by
  refine forall_congr' fun x => ?_
  rw [generator_scale, show -(D * lam) * f x = D * (-lam * f x) by ring,
    mul_right_inj' hD.ne']

#print axioms rate_eq
#print axioms log_ratio
#print axioms rate_product
#print axioms recover_mobility
#print axioms balance
#print axioms stationary
#print axioms generator_scale
#print axioms decay_mode_iff
end PhaseClock
