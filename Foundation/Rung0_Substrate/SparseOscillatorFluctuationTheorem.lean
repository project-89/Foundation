import Foundation.Rung0_Substrate.SparseNoisyOscillatorThermodynamics
import Foundation.Rung0_Substrate.FiniteOscillatorFluctuationTheorem

/-!
# Sparse oscillator path laws

This module proves the support-aware path theorem missing from the first noisy-oscillator donor.
Sparse uniformization produces a normalized Markov kernel whose impossible transitions remain
zero and whose positive support is exactly reversible.  Forward and reversed path probabilities
therefore vanish together.  Entropy production is defined by the log ratio only on supported
paths; impossible paths carry zero weight.  This yields an exact Crooks ratio on support and an
integral fluctuation theorem over all paths.

The construction is instantiated for exact one-site finite Kuramoto moves.  It remains finite:
no continuum diffusion or runtime conformance is claimed.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace SparseOscillatorFluctuationTheorem

open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open FiniteNoisyOscillatorThermodynamics
open SparseNoisyOscillatorThermodynamics

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]

/-- A normalized finite kernel with zero transitions permitted and reciprocal positive support. -/
structure ReversibleSparseMarkovKernel (State : Type*) [Fintype State] where
  transition : State → State → ℝ
  nonnegative : ∀ x y, 0 ≤ transition x y
  row_total : ∀ x, (∑ y, transition x y) = 1
  reciprocal_support : ∀ x y, 0 < transition x y ↔ 0 < transition y x

namespace ReversibleSparseMarkovKernel

variable (kernel : ReversibleSparseMarkovKernel State)

omit [Nonempty State] [DecidableEq State] in
theorem transition_eq_zero_iff (x y : State) :
    kernel.transition x y = 0 ↔ kernel.transition y x = 0 := by
  constructor
  · intro hzero
    apply le_antisymm
    · apply le_of_not_gt
      intro hpositive
      have := (kernel.reciprocal_support y x).mp hpositive
      rw [hzero] at this
      exact (lt_irrefl 0) this
    · exact kernel.nonnegative y x
  · intro hzero
    apply le_antisymm
    · apply le_of_not_gt
      intro hpositive
      have := (kernel.reciprocal_support x y).mp hpositive
      rw [hzero] at this
      exact (lt_irrefl 0) this
    · exact kernel.nonnegative x y

end ReversibleSparseMarkovKernel

/-! ## Sparse uniformization -/

namespace SparseUniformization

open ReversibleSparseMarkovRates

variable (rates : ReversibleSparseMarkovRates State)

def outgoingRate (x : State) : ℝ := ∑ y, rates.rate x y

omit [Nonempty State] [DecidableEq State] in
theorem outgoingRate_nonnegative (x : State) : 0 ≤ outgoingRate rates x :=
  Finset.sum_nonneg fun y _ => rates.nonnegative x y

structure Clock where
  frequency : ℝ
  dominates : ∀ x, outgoingRate rates x < frequency

namespace Clock

variable (clock : Clock rates)

omit [DecidableEq State] in
theorem frequency_positive : 0 < clock.frequency :=
  lt_of_le_of_lt (outgoingRate_nonnegative rates (Classical.choice inferInstance))
    (clock.dominates (Classical.choice inferInstance))

noncomputable def kernel : ReversibleSparseMarkovKernel State where
  transition x y := if y = x then
    1 - outgoingRate rates x / clock.frequency
  else rates.rate x y / clock.frequency
  nonnegative x y := by
    by_cases hyx : y = x
    · subst y
      rw [if_pos rfl]
      exact sub_nonneg.mpr ((div_le_one (clock.frequency_positive rates)).mpr
        (clock.dominates x).le)
    · rw [if_neg hyx]
      exact div_nonneg (rates.nonnegative x y) (clock.frequency_positive rates).le
  row_total x := by
    classical
    let f : State → ℝ := fun y => if y = x then
      1 - outgoingRate rates x / clock.frequency
    else rates.rate x y / clock.frequency
    change (∑ y, f y) = 1
    rw [Finset.sum_eq_add_sum_diff_singleton x f (by simp)]
    have hoff : (∑ y ∈ (Finset.univ : Finset State) \ {x}, f y) =
        (∑ y ∈ (Finset.univ : Finset State) \ {x}, rates.rate x y) /
          clock.frequency := by
      rw [Finset.sum_div]
      apply Finset.sum_congr rfl
      intro y hy
      have hyx : y ≠ x := by simpa using hy
      simp [f, hyx]
    have hout : (∑ y ∈ (Finset.univ : Finset State) \ {x}, rates.rate x y) =
        outgoingRate rates x := by
      rw [← Finset.erase_eq]
      have hsum := Finset.sum_erase_add (Finset.univ : Finset State)
        (fun y => rates.rate x y) (Finset.mem_univ x)
      rw [rates.diagonal_zero, add_zero] at hsum
      exact hsum
    rw [show f x = 1 - outgoingRate rates x / clock.frequency by simp [f],
      hoff, hout]
    ring
  reciprocal_support x y := by
    by_cases hxy : x = y
    · subst y
      rfl
    · simp only [if_neg (Ne.symm hxy), if_neg hxy]
      constructor <;> intro hpositive
      · have hrate : 0 < rates.rate x y := by
          rcases (div_pos_iff.mp hpositive) with h | h
          · exact h.1
          · exact (not_lt_of_ge (clock.frequency_positive rates).le h.2).elim
        exact div_pos ((rates.reciprocal_support x y).mp hrate)
          (clock.frequency_positive rates)
      · have hrate : 0 < rates.rate y x := by
          rcases (div_pos_iff.mp hpositive) with h | h
          · exact h.1
          · exact (not_lt_of_ge (clock.frequency_positive rates).le h.2).elim
        exact div_pos ((rates.reciprocal_support x y).mpr hrate)
          (clock.frequency_positive rates)

theorem transition_self_positive (x : State) :
    0 < (clock.kernel rates).transition x x := by
  simp only [kernel]
  exact sub_pos.mpr ((div_lt_one (clock.frequency_positive rates)).mpr
    (clock.dominates x))

theorem transition_of_ne {x y : State} (hxy : x ≠ y) :
    (clock.kernel rates).transition x y = rates.rate x y / clock.frequency := by
  simp [kernel, Ne.symm hxy]

theorem transition_positive_of_rate_positive {x y : State}
    (hxy : 0 < rates.rate x y) :
    0 < (clock.kernel rates).transition x y := by
  have hne : x ≠ y := by
    intro h
    subst y
    rw [rates.diagonal_zero] at hxy
    exact (lt_irrefl 0) hxy
  rw [clock.transition_of_ne rates hne]
  exact div_pos hxy (clock.frequency_positive rates)

theorem transition_positive_iff_eq_or_rate_positive (x y : State) :
    0 < (clock.kernel rates).transition x y ↔ x = y ∨ 0 < rates.rate x y := by
  by_cases hxy : x = y
  · subst y
    simp [clock.transition_self_positive rates]
  · rw [clock.transition_of_ne rates hxy]
    constructor
    · intro h
      rcases (div_pos_iff.mp h) with hpos | hneg
      · exact Or.inr hpos.1
      · exact (not_lt_of_ge (clock.frequency_positive rates).le hneg.2).elim
    · rintro (_ | hrate)
      · contradiction
      · exact div_pos hrate (clock.frequency_positive rates)

end Clock

end SparseUniformization

/-! ## Normalized path laws with reciprocal zero support -/

noncomputable def pathProbability {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps) : ℝ :=
  initial.probability (path 0) *
    ∏ k : Fin steps, kernel.transition (path k.castSucc) (path k.succ)

omit [Nonempty State] [DecidableEq State] in
theorem pathProbability_nonnegative {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps) :
    0 ≤ pathProbability initial kernel path :=
  mul_nonneg (initial.positive _).le
    (Finset.prod_nonneg fun _ _ => kernel.nonnegative _ _)

omit [Nonempty State] [DecidableEq State] in
theorem pathProbability_snoc {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State (steps + 1)) :
    pathProbability initial kernel path =
      pathProbability initial kernel (fun i => path i.castSucc) *
        kernel.transition (path (Fin.last steps).castSucc)
          (path (Fin.last steps).succ) := by
  unfold pathProbability
  rw [Fin.prod_univ_castSucc]
  simp only [Fin.succ_castSucc, Fin.castSucc_zero]
  ring

omit [Nonempty State] [DecidableEq State] in
theorem pathProbability_total
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    ∀ steps, (∑ path : FinitePath State steps,
      pathProbability initial kernel path) = 1 := by
  intro steps
  induction steps with
  | zero =>
      rw [Fintype.sum_equiv (Equiv.funUnique (Fin 1) State)
        (fun path : FinitePath State 0 => pathProbability initial kernel path)
        initial.probability]
      · exact initial.total
      · intro path
        simp [pathProbability]
  | succ steps ih =>
      rw [Fintype.sum_equiv (pathSnocEquiv steps)
        (fun path : FinitePath State (steps + 1) => pathProbability initial kernel path)
        (fun pair : FinitePath State steps × State =>
          pathProbability initial kernel pair.1 *
            kernel.transition (pair.1 (Fin.last steps)) pair.2)]
      · rw [Fintype.sum_prod_type]
        simp_rw [← Finset.mul_sum, kernel.row_total, mul_one]
        exact ih
      · intro path
        simpa [pathSnocEquiv] using pathProbability_snoc initial kernel path

omit [Nonempty State] [DecidableEq State] in
theorem transitionProduct_zero_iff_reverse {steps : ℕ}
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps) :
    (∏ k : Fin steps, kernel.transition (path k.castSucc) (path k.succ)) = 0 ↔
      (∏ k : Fin steps, kernel.transition (path k.succ) (path k.castSucc)) = 0 := by
  simp only [Finset.prod_eq_zero_iff, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨k, hk⟩
    exact ⟨k, (kernel.transition_eq_zero_iff _ _).mp hk⟩
  · rintro ⟨k, hk⟩
    exact ⟨k, (kernel.transition_eq_zero_iff _ _).mpr hk⟩

omit [Nonempty State] [DecidableEq State] in
theorem transitionProduct_reversePath {steps : ℕ}
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps) :
    (∏ k : Fin steps,
      kernel.transition ((reversePath path) k.castSucc) ((reversePath path) k.succ)) =
      ∏ k : Fin steps, kernel.transition (path k.succ) (path k.castSucc) := by
  simp only [reversePath, Fin.rev_castSucc, Fin.rev_succ]
  let reverseFin : Fin steps ≃ Fin steps :=
    { toFun := Fin.rev
      invFun := Fin.rev
      left_inv := Fin.rev_rev
      right_inv := Fin.rev_rev }
  apply Fintype.prod_equiv reverseFin
    (fun k => kernel.transition (path k.rev.succ) (path k.rev.castSucc))
    (fun k => kernel.transition (path k.succ) (path k.castSucc))
  intro k
  rfl

omit [Nonempty State] [DecidableEq State] in
theorem pathProbability_zero_iff_reverse {steps : ℕ}
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps) :
    pathProbability forwardInitial kernel path = 0 ↔
      pathProbability backwardInitial kernel (reversePath path) = 0 := by
  unfold pathProbability
  rw [mul_eq_zero, mul_eq_zero]
  simp only [ne_of_gt (forwardInitial.positive _), ne_of_gt (backwardInitial.positive _),
    false_or]
  rw [transitionProduct_reversePath]
  exact transitionProduct_zero_iff_reverse kernel path

omit [Nonempty State] [DecidableEq State] in
theorem pathProbability_positive_iff_reverse {steps : ℕ}
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps) :
    0 < pathProbability forwardInitial kernel path ↔
      0 < pathProbability backwardInitial kernel (reversePath path) := by
  have hf := pathProbability_nonnegative forwardInitial kernel path
  have hb := pathProbability_nonnegative backwardInitial kernel (reversePath path)
  rw [lt_iff_le_and_ne, lt_iff_le_and_ne]
  simp only [hf, hb, true_and]
  simpa [eq_comm] using
    not_congr (pathProbability_zero_iff_reverse forwardInitial backwardInitial kernel path)

/-! ## Crooks and the integral fluctuation theorem on sparse support -/

noncomputable def pathEntropyProduction {steps : ℕ}
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps) : ℝ :=
  if 0 < pathProbability forwardInitial kernel path then
    Real.log (pathProbability forwardInitial kernel path /
      pathProbability backwardInitial kernel (reversePath path))
  else 0

omit [Nonempty State] [DecidableEq State] in
theorem crooks_path_ratio_of_supported {steps : ℕ}
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps)
    (hsupported : 0 < pathProbability forwardInitial kernel path) :
    Real.exp (pathEntropyProduction forwardInitial backwardInitial kernel path) =
      pathProbability forwardInitial kernel path /
        pathProbability backwardInitial kernel (reversePath path) := by
  rw [pathEntropyProduction, if_pos hsupported]
  exact Real.exp_log (div_pos hsupported
    ((pathProbability_positive_iff_reverse forwardInitial backwardInitial kernel path).mp
      hsupported))

omit [Nonempty State] [DecidableEq State] in
/-- Support-aware integral fluctuation theorem.  Impossible paths occur in reciprocal pairs and
carry zero forward weight; no logarithm of zero is evaluated. -/
theorem integral_fluctuation_theorem {steps : ℕ}
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    (∑ path : FinitePath State steps,
      pathProbability forwardInitial kernel path *
        Real.exp (-pathEntropyProduction forwardInitial backwardInitial kernel path)) = 1 := by
  have hpoint : ∀ path : FinitePath State steps,
      pathProbability forwardInitial kernel path *
          Real.exp (-pathEntropyProduction forwardInitial backwardInitial kernel path) =
        pathProbability backwardInitial kernel (reversePath path) := by
    intro path
    by_cases hsupported : 0 < pathProbability forwardInitial kernel path
    · have hforward : pathProbability forwardInitial kernel path ≠ 0 := ne_of_gt hsupported
      have hbackward : pathProbability backwardInitial kernel (reversePath path) ≠ 0 :=
        ne_of_gt ((pathProbability_positive_iff_reverse
          forwardInitial backwardInitial kernel path).mp hsupported)
      rw [Real.exp_neg, crooks_path_ratio_of_supported
        forwardInitial backwardInitial kernel path hsupported]
      field_simp
    · have hforward : pathProbability forwardInitial kernel path = 0 :=
        le_antisymm (le_of_not_gt hsupported)
          (pathProbability_nonnegative forwardInitial kernel path)
      have hbackward : pathProbability backwardInitial kernel (reversePath path) = 0 :=
        (pathProbability_zero_iff_reverse forwardInitial backwardInitial kernel path).mp hforward
      rw [hforward, hbackward, zero_mul]
  simp_rw [hpoint]
  rw [Fintype.sum_equiv (reversePathEquiv steps)
    (fun path => pathProbability backwardInitial kernel (reversePath path))
    (fun path => pathProbability backwardInitial kernel path)]
  · exact pathProbability_total backwardInitial kernel steps
  · intro path
    rfl

/-! ## Sparse local Kuramoto path law -/

noncomputable def sparseUniformizationClock
    {sites phaseCount : ℕ} [NeZero phaseCount]
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ) (beta : ℝ)
    (frequency : ℝ)
    (hfrequency : ∀ x, SparseUniformization.outgoingRate
      (sparseNoisyKuramotoRates K phaseValue beta) x < frequency) :
    SparseUniformization.Clock (sparseNoisyKuramotoRates K phaseValue beta) where
  frequency := frequency
  dominates := hfrequency

theorem sparseNoisyKuramoto_integralFluctuationTheorem
    {sites phaseCount : ℕ} [NeZero phaseCount]
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ) (beta : ℝ)
    (clock : SparseUniformization.Clock
      (sparseNoisyKuramotoRates K phaseValue beta))
    (steps : ℕ)
    (forwardInitial backwardInitial : StrictProbabilityDistribution
      (FinitePhaseConfiguration sites phaseCount)) :
    (∑ path : FinitePath (FinitePhaseConfiguration sites phaseCount) steps,
      pathProbability forwardInitial
          (clock.kernel (sparseNoisyKuramotoRates K phaseValue beta)) path *
        Real.exp (-pathEntropyProduction forwardInitial backwardInitial
          (clock.kernel (sparseNoisyKuramotoRates K phaseValue beta)) path)) = 1 :=
  integral_fluctuation_theorem forwardInitial backwardInitial
    (clock.kernel (sparseNoisyKuramotoRates K phaseValue beta))

/-! ## Registered proof nodes -/

def node_sparsePathIntegralFluctuationTheorem : NodeMeta :=
  { decl := ``integral_fluctuation_theorem
    rung := 0
    kind := .proven
    root := .mathematics
    title := "SPARSE INTEGRAL FLUCTUATION THEOREM: reversible zero support pairs impossible paths exactly, and the normalized supported path law satisfies expectation exp(-Sigma)=1"
    paper := "Support-aware finite path thermodynamics" }

def node_sparseNoisyKuramotoIntegralFluctuationTheorem : NodeMeta :=
  { decl := ``sparseNoisyKuramoto_integralFluctuationTheorem
    rung := 0
    kind := .proven
    root := .rooted
    title := "LOCAL NOISY KURAMOTO FLUCTUATION LAW: uniformized one-site oscillator trajectories satisfy the exact support-aware integral fluctuation theorem"
    paper := "Finite local thermal Kuramoto paths; continuum limit deferred" }

end SparseOscillatorFluctuationTheorem

end Foundation.Rung0
