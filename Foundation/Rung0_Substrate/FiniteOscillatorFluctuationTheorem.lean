import Foundation.Rung0_Substrate.FiniteNoisyOscillatorThermodynamics

/-!
# Finite oscillator path laws and the integral fluctuation theorem

Continuous-time oscillator jump rates are uniformized into a strictly positive discrete Markov
kernel.  This preserves detailed balance and yields normalized finite trajectory probabilities.
For any forward and reverse normalized path ensembles related by time reversal, the logarithmic
forward/reverse probability ratio satisfies the Crooks identity and the integral fluctuation
theorem `E_forward[exp (-Sigma)] = 1`.  Jensen's inequality is not needed for the integral identity;
the previously proved KL inequality supplies its mean nonnegativity.

For the finite noisy Kuramoto construction, local detailed balance identifies each transition's
medium entropy with `-beta` times its Kuramoto-energy increment.  This is a finite jump model.  It
does not prove a continuum Langevin limit, stochastic differential equation well-posedness, or
runtime conformance.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace FiniteOscillatorFluctuationTheorem

open FiniteMarkovThermodynamics
open FiniteNonequilibriumFreeEnergy
open FiniteNoisyOscillatorThermodynamics

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]

/-- A strictly positive finite discrete-time Markov kernel. -/
structure StrictFiniteMarkovKernel (State : Type*) [Fintype State] where
  transition : State -> State -> ℝ
  positive : forall x y, 0 < transition x y
  row_total : forall x, (∑ y, transition x y) = 1

namespace StrictFiniteMarkovKernel

variable (kernel : StrictFiniteMarkovKernel State)

/-- Detailed balance for a discrete transition kernel. -/
def DetailedBalance (equilibrium : StrictProbabilityDistribution State) : Prop :=
  forall x y, equilibrium.probability x * kernel.transition x y =
    equilibrium.probability y * kernel.transition y x

omit [Nonempty State] [DecidableEq State] in
theorem stationary_of_detailedBalance
    (equilibrium : StrictProbabilityDistribution State)
    (hbalance : kernel.DetailedBalance equilibrium) (y : State) :
    (∑ x, equilibrium.probability x * kernel.transition x y) =
      equilibrium.probability y := by
  calc
    (∑ x, equilibrium.probability x * kernel.transition x y) =
        ∑ x, equilibrium.probability y * kernel.transition y x := by
      apply Finset.sum_congr rfl
      intro x _
      exact hbalance x y
    _ = equilibrium.probability y * ∑ x, kernel.transition y x := by
      rw [Finset.mul_sum]
    _ = equilibrium.probability y := by rw [kernel.row_total, mul_one]

end StrictFiniteMarkovKernel

namespace Uniformization

variable (rates : StrictFiniteMarkovRates State)

/-- Total continuous-time escape rate from a state. -/
def outgoingRate (x : State) : ℝ := ∑ y, rates.rate x y

omit [Fintype State] [Nonempty State] in
theorem rate_nonnegative (x y : State) : 0 <= rates.rate x y := by
  by_cases hxy : x = y
  · subst y
    rw [rates.diagonal_zero]
  · exact (rates.offDiagonal_positive x y hxy).le

omit [Nonempty State] in
theorem outgoingRate_nonnegative (x : State) : 0 <= outgoingRate rates x :=
  Finset.sum_nonneg fun y _ => rate_nonnegative rates x y

/-- A uniformization clock strictly above every escape rate. -/
structure Clock where
  frequency : ℝ
  dominates : forall x, outgoingRate rates x < frequency

namespace Clock

variable (clock : Clock rates)

theorem frequency_positive : 0 < clock.frequency :=
  lt_of_le_of_lt (outgoingRate_nonnegative rates (Classical.choice inferInstance))
    (clock.dominates (Classical.choice inferInstance))

/-- Uniformization converts the continuous-time rates into a normalized positive kernel. -/
noncomputable def kernel : StrictFiniteMarkovKernel State where
  transition x y := if y = x then
    1 - outgoingRate rates x / clock.frequency
  else rates.rate x y / clock.frequency
  positive x y := by
    by_cases hyx : y = x
    · subst y
      rw [if_pos rfl]
      exact sub_pos.mpr ((div_lt_one (clock.frequency_positive rates)).mpr
        (clock.dominates x))
    · rw [if_neg hyx]
      exact div_pos (rates.offDiagonal_positive x y (Ne.symm hyx))
        (clock.frequency_positive rates)
  row_total x := by
    classical
    let f : State -> ℝ := fun y => if y = x then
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
      have hyx : y ≠ x := by
        simpa only [Finset.mem_sdiff, Finset.mem_univ, true_and,
          Finset.mem_singleton] using hy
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

theorem transition_of_ne {x y : State} (hxy : x ≠ y) :
    (clock.kernel rates).transition x y =
      rates.rate x y / clock.frequency := by
  simp [kernel, Ne.symm hxy]

theorem preserves_detailedBalance
    (equilibrium : StrictProbabilityDistribution State)
    (hbalance : rates.DetailedBalance equilibrium) :
    (clock.kernel rates).DetailedBalance equilibrium := by
  intro x y
  by_cases hxy : x = y
  · subst y
    rfl
  · rw [clock.transition_of_ne rates hxy,
      clock.transition_of_ne rates (Ne.symm hxy)]
    calc
      equilibrium.probability x * (rates.rate x y / clock.frequency) =
          (equilibrium.probability x * rates.rate x y) / clock.frequency := by ring
      _ = (equilibrium.probability y * rates.rate y x) / clock.frequency := by
        rw [hbalance x y]
      _ = equilibrium.probability y * (rates.rate y x / clock.frequency) := by ring

theorem log_transition_ratio_of_localDetailedBalance
    (beta : ℝ) (energy : State -> ℝ)
    (hlocal : forall {x y : State}, x ≠ y ->
      Real.log (rates.rate x y / rates.rate y x) =
        -beta * (energy y - energy x))
    (x y : State) :
    Real.log ((clock.kernel rates).transition x y /
        (clock.kernel rates).transition y x) =
      -beta * (energy y - energy x) := by
  by_cases hxy : x = y
  · subst y
    have hpos := (clock.kernel rates).positive x x
    rw [div_self (ne_of_gt hpos), Real.log_one, sub_self, mul_zero]
  · rw [clock.transition_of_ne rates hxy,
      clock.transition_of_ne rates (Ne.symm hxy)]
    have hfrequency : clock.frequency ≠ 0 := ne_of_gt (clock.frequency_positive rates)
    have hrateYX : rates.rate y x ≠ 0 :=
      ne_of_gt (rates.offDiagonal_positive y x (Ne.symm hxy))
    convert hlocal hxy using 1
    field_simp

end Clock

end Uniformization

/-! ## Normalized finite path probabilities -/

/-- A trajectory with `steps` transitions and `steps + 1` visited states. -/
abbrev FinitePath (State : Type*) (steps : ℕ) := Fin (steps + 1) -> State

def reversePath {steps : ℕ} (path : FinitePath State steps) :
    FinitePath State steps := fun i => path i.rev

omit [Fintype State] [Nonempty State] [DecidableEq State] in
@[simp] theorem reversePath_reversePath {steps : ℕ}
    (path : FinitePath State steps) :
    reversePath (reversePath path) = path := by
  funext i
  simp [reversePath]

def reversePathEquiv (steps : ℕ) :
    FinitePath State steps ≃ FinitePath State steps where
  toFun := reversePath
  invFun := reversePath
  left_inv := reversePath_reversePath
  right_inv := reversePath_reversePath

/-- Probability of a finite Markov trajectory. -/
noncomputable def pathProbability {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) : ℝ :=
  initial.probability (path 0) *
    ∏ k : Fin steps, kernel.transition (path k.castSucc) (path k.succ)

omit [Nonempty State] [DecidableEq State] in
theorem pathProbability_positive {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) :
    0 < pathProbability initial kernel path := by
  unfold pathProbability
  exact mul_pos (initial.positive _) (Finset.prod_pos fun k _ => kernel.positive _ _)

/-- Split a path into its prefix and final state. -/
def pathSnocEquiv (steps : ℕ) :
    FinitePath State (steps + 1) ≃ FinitePath State steps × State where
  toFun path := (fun i => path i.castSucc, path (Fin.last steps).succ)
  invFun pair := Fin.lastCases pair.2 pair.1
  left_inv path := by
    funext i
    refine Fin.lastCases ?_ (fun j => ?_) i
    · simp
    · simp
  right_inv pair := by
    apply Prod.ext
    · funext i
      simp
    · simp

omit [Nonempty State] [DecidableEq State] in
theorem pathProbability_snoc {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State (steps + 1)) :
    pathProbability initial kernel path =
      pathProbability initial kernel (fun i => path i.castSucc) *
        kernel.transition
          (path (Fin.last steps).castSucc)
          (path (Fin.last steps).succ) := by
  unfold pathProbability
  rw [Fin.prod_univ_castSucc]
  simp only [Fin.succ_castSucc, Fin.castSucc_zero]
  ring

/- Finite Markov path probabilities sum to one; no path normalization is assumed. -/
omit [Nonempty State] [DecidableEq State] in
theorem pathProbability_total
    (initial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State) :
    forall steps, (∑ path : FinitePath State steps,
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
        (fun path : FinitePath State (steps + 1) =>
          pathProbability initial kernel path)
        (fun pair : FinitePath State steps × State =>
          pathProbability initial kernel pair.1 *
            kernel.transition (pair.1 (Fin.last steps)) pair.2)]
      · rw [Fintype.sum_prod_type]
        simp_rw [← Finset.mul_sum, kernel.row_total, mul_one]
        exact ih
      · intro path
        simpa [pathSnocEquiv] using pathProbability_snoc initial kernel path

/-- The normalized strict path distribution generated by an initial law and a kernel. -/
noncomputable def pathDistribution (steps : ℕ)
    (initial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State) :
    StrictProbabilityDistribution (FinitePath State steps) where
  probability := pathProbability initial kernel
  positive := pathProbability_positive initial kernel
  total := pathProbability_total initial kernel steps

/-! ## Forward/reverse ratios and the integral fluctuation theorem -/

/-- Logarithmic forward/reverse path-probability ratio. -/
noncomputable def pathEntropyProduction {Path : Type*} [Fintype Path]
    (reverse : Path ≃ Path)
    (forward backward : StrictProbabilityDistribution Path)
    (path : Path) : ℝ :=
  Real.log (forward.probability path /
    backward.probability (reverse path))

theorem crooks_path_ratio {Path : Type*} [Fintype Path]
    (reverse : Path ≃ Path)
    (forward backward : StrictProbabilityDistribution Path)
    (path : Path) :
    Real.exp (pathEntropyProduction reverse forward backward path) =
      forward.probability path /
        backward.probability (reverse path) := by
  unfold pathEntropyProduction
  exact Real.exp_log (div_pos (forward.positive path)
    (backward.positive (reverse path)))

/-- **Integral fluctuation theorem.**  This is an exact finite path identity, not an empirical
or asymptotic statement. -/
theorem integral_fluctuation_theorem {Path : Type*} [Fintype Path]
    (reverse : Path ≃ Path)
    (forward backward : StrictProbabilityDistribution Path) :
    (∑ path, forward.probability path *
      Real.exp (-pathEntropyProduction reverse forward backward path)) = 1 := by
  have hpoint : forall path,
      forward.probability path *
          Real.exp (-pathEntropyProduction reverse forward backward path) =
        backward.probability (reverse path) := by
    intro path
    have hf : forward.probability path ≠ 0 := ne_of_gt (forward.positive path)
    have hb : backward.probability (reverse path) ≠ 0 :=
      ne_of_gt (backward.positive (reverse path))
    rw [Real.exp_neg, crooks_path_ratio]
    field_simp
  simp_rw [hpoint]
  rw [Fintype.sum_equiv reverse
    (fun path => backward.probability (reverse path))
    backward.probability]
  · exact backward.total
  · intro path
    rfl

/-- Mean path entropy production is the KL divergence from the time-reversed backward ensemble
and is therefore nonnegative. -/
theorem mean_pathEntropyProduction_nonnegative {Path : Type*} [Fintype Path]
    (reverse : Path ≃ Path)
    (forward backward : StrictProbabilityDistribution Path) :
    0 <= ∑ path, forward.probability path *
      pathEntropyProduction reverse forward backward path := by
  let reversedBackward : StrictProbabilityDistribution Path :=
    { probability := fun path => backward.probability (reverse path)
      positive := fun path => backward.positive (reverse path)
      total := by
        rw [Fintype.sum_equiv reverse
          (fun path => backward.probability (reverse path))
          backward.probability]
        · exact backward.total
        · intro path
          rfl }
  exact forward.relativeEntropy_nonnegative reversedBackward

/-- Entropy production of an actual pair of finite Markov path ensembles. -/
noncomputable def markovPathEntropyProduction (steps : ℕ)
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) : ℝ :=
  pathEntropyProduction (reversePathEquiv steps)
    (pathDistribution steps forwardInitial kernel)
    (pathDistribution steps backwardInitial kernel) path

/- Crooks ratio for the normalized path laws generated from the kernel. -/
omit [Nonempty State] [DecidableEq State] in
theorem markov_crooks_path_ratio (steps : ℕ)
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) :
    Real.exp (markovPathEntropyProduction steps
      forwardInitial backwardInitial kernel path) =
      pathProbability forwardInitial kernel path /
        pathProbability backwardInitial kernel (reversePath path) := by
  exact crooks_path_ratio (reversePathEquiv steps)
    (pathDistribution steps forwardInitial kernel)
    (pathDistribution steps backwardInitial kernel) path

/- Integral fluctuation theorem for the actual normalized finite Markov trajectory law. -/
omit [Nonempty State] [DecidableEq State] in
theorem markov_integral_fluctuation_theorem (steps : ℕ)
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State) :
    (∑ path : FinitePath State steps,
      pathProbability forwardInitial kernel path *
        Real.exp (-markovPathEntropyProduction steps
          forwardInitial backwardInitial kernel path)) = 1 := by
  exact integral_fluctuation_theorem (reversePathEquiv steps)
    (pathDistribution steps forwardInitial kernel)
    (pathDistribution steps backwardInitial kernel)

/- The corresponding mean trajectory entropy production is nonnegative. -/
omit [Nonempty State] [DecidableEq State] in
theorem markov_mean_pathEntropyProduction_nonnegative (steps : ℕ)
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State) :
    0 <= ∑ path : FinitePath State steps,
      pathProbability forwardInitial kernel path *
        markovPathEntropyProduction steps
          forwardInitial backwardInitial kernel path := by
  exact mean_pathEntropyProduction_nonnegative (reversePathEquiv steps)
    (pathDistribution steps forwardInitial kernel)
    (pathDistribution steps backwardInitial kernel)

/-! ## Local detailed balance along oscillator paths -/

/-- Product of the forward transition probabilities along a path. -/
noncomputable def forwardTransitionProduct {steps : ℕ}
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) : ℝ :=
  ∏ k : Fin steps,
    kernel.transition (path k.castSucc) (path k.succ)

/-- Product of the reversed transition probabilities along the same oriented path. -/
noncomputable def reverseTransitionProduct {steps : ℕ}
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) : ℝ :=
  ∏ k : Fin steps,
    kernel.transition (path k.succ) (path k.castSucc)

omit [Nonempty State] [DecidableEq State] in
theorem forwardTransitionProduct_positive {steps : ℕ}
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) :
    0 < forwardTransitionProduct kernel path :=
  Finset.prod_pos fun _ _ => kernel.positive _ _

omit [Nonempty State] [DecidableEq State] in
theorem reverseTransitionProduct_positive {steps : ℕ}
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) :
    0 < reverseTransitionProduct kernel path :=
  Finset.prod_pos fun _ _ => kernel.positive _ _

/- Reversing a path swaps the forward and reverse transition products. -/
omit [Nonempty State] [DecidableEq State] in
theorem forwardTransitionProduct_reversePath {steps : ℕ}
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) :
    forwardTransitionProduct kernel (reversePath path) =
      reverseTransitionProduct kernel path := by
  unfold forwardTransitionProduct reverseTransitionProduct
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

/-- Medium entropy accumulated from transition log ratios. -/
noncomputable def mediumEntropy {steps : ℕ}
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) : ℝ :=
  ∑ k : Fin steps, Real.log
    (kernel.transition (path k.castSucc) (path k.succ) /
      kernel.transition (path k.succ) (path k.castSucc))

omit [Nonempty State] [DecidableEq State] in
theorem mediumEntropy_eq_log_transitionProductRatio {steps : ℕ}
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) :
    mediumEntropy kernel path =
      Real.log (forwardTransitionProduct kernel path /
        reverseTransitionProduct kernel path) := by
  unfold mediumEntropy forwardTransitionProduct reverseTransitionProduct
  rw [Real.log_div
    (ne_of_gt (Finset.prod_pos fun k _ => kernel.positive
      (path k.castSucc) (path k.succ)))
    (ne_of_gt (Finset.prod_pos fun k _ => kernel.positive
      (path k.succ) (path k.castSucc))),
    Real.log_prod (fun k _ => ne_of_gt (kernel.positive
      (path k.castSucc) (path k.succ))),
    Real.log_prod (fun k _ => ne_of_gt (kernel.positive
      (path k.succ) (path k.castSucc)))]
  simp_rw [Real.log_div (ne_of_gt (kernel.positive _ _))
    (ne_of_gt (kernel.positive _ _))]
  exact Finset.sum_sub_distrib
    (s := (Finset.univ : Finset (Fin steps)))
    (fun k => Real.log (kernel.transition (path k.castSucc) (path k.succ)))
    (fun k => Real.log (kernel.transition (path k.succ) (path k.castSucc)))

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem sum_path_energy_increments {steps : ℕ}
    (energy : State -> ℝ) (path : FinitePath State steps) :
    (∑ k : Fin steps,
      (energy (path k.succ) - energy (path k.castSucc))) =
      energy (path (Fin.last steps)) - energy (path 0) := by
  let f : ℕ -> ℝ := fun k =>
    if h : k < steps + 1 then energy (path ⟨k, h⟩) else 0
  have hconvert : (∑ k : Fin steps,
      (energy (path k.succ) - energy (path k.castSucc))) =
      ∑ k ∈ Finset.range steps, (f (k + 1) - f k) := by
    rw [← Fin.sum_univ_eq_sum_range (fun k => f (k + 1) - f k) steps]
    apply Finset.sum_congr rfl
    intro k _
    have hk : (k : ℕ) < steps + 1 := lt_trans k.isLt (Nat.lt_succ_self steps)
    have hks : (k : ℕ) + 1 < steps + 1 := Nat.succ_lt_succ k.isLt
    simp only [f, dif_pos hk, dif_pos hks]
    congr 2
  rw [hconvert, Finset.sum_range_sub]
  have hlast : f steps = energy (path (Fin.last steps)) := by
    simp only [f, dif_pos (Nat.lt_succ_self steps)]
    apply congrArg energy
    apply congrArg path
    apply Fin.ext
    rfl
  have hzero : f 0 = energy (path 0) := by
    simp [f]
  rw [hlast, hzero]

omit [Nonempty State] [DecidableEq State] in
theorem mediumEntropy_eq_negBeta_energyChange {steps : ℕ}
    (kernel : StrictFiniteMarkovKernel State)
    (beta : ℝ) (energy : State -> ℝ)
    (hlocal : forall x y,
      Real.log (kernel.transition x y / kernel.transition y x) =
        -beta * (energy y - energy x))
    (path : FinitePath State steps) :
    mediumEntropy kernel path =
      -beta * (energy (path (Fin.last steps)) - energy (path 0)) := by
  unfold mediumEntropy
  simp_rw [hlocal]
  rw [← Finset.mul_sum, sum_path_energy_increments]

/- Total trajectory entropy splits exactly into the boundary change of ensemble surprisal plus
the accumulated medium entropy. -/
omit [Nonempty State] [DecidableEq State] in
theorem markovPathEntropyProduction_eq_boundary_add_medium {steps : ℕ}
    (forwardInitial backwardInitial : StrictProbabilityDistribution State)
    (kernel : StrictFiniteMarkovKernel State)
    (path : FinitePath State steps) :
    markovPathEntropyProduction steps forwardInitial backwardInitial kernel path =
      Real.log (forwardInitial.probability (path 0) /
        backwardInitial.probability (path (Fin.last steps))) +
      mediumEntropy kernel path := by
  have hf0 : forwardInitial.probability (path 0) ≠ 0 :=
    ne_of_gt (forwardInitial.positive _)
  have hbN : backwardInitial.probability (path (Fin.last steps)) ≠ 0 :=
    ne_of_gt (backwardInitial.positive _)
  have hforward : forwardTransitionProduct kernel path ≠ 0 :=
    ne_of_gt (forwardTransitionProduct_positive kernel path)
  have hreverse : reverseTransitionProduct kernel path ≠ 0 :=
    ne_of_gt (reverseTransitionProduct_positive kernel path)
  unfold markovPathEntropyProduction pathEntropyProduction pathDistribution pathProbability
  change Real.log
      ((forwardInitial.probability (path 0) * forwardTransitionProduct kernel path) /
        (backwardInitial.probability ((reversePath path) 0) *
          forwardTransitionProduct kernel (reversePath path))) = _
  rw [forwardTransitionProduct_reversePath]
  simp only [reversePath, Fin.rev_zero]
  rw [mediumEntropy_eq_log_transitionProductRatio]
  rw [Real.log_div (mul_ne_zero hf0 hforward) (mul_ne_zero hbN hreverse),
    Real.log_mul hf0 hforward, Real.log_mul hbN hreverse,
    Real.log_div hf0 hbN, Real.log_div hforward hreverse]
  ring

/-- Uniformized finite noisy Kuramoto paths satisfy exact medium-entropy/energy accounting. -/
theorem finiteNoisyKuramoto_mediumEntropy {sites phaseCount steps : ℕ}
    [NeZero phaseCount]
    (K : Fin sites -> Fin sites -> ℝ)
    (phaseValue : Fin phaseCount -> ℝ)
    (attempts : SymmetricAttemptRates
      (FinitePhaseConfiguration sites phaseCount))
    (beta : ℝ)
    (clock : Uniformization.Clock
      (finiteNoisyKuramotoRates K phaseValue attempts beta))
    (path : FinitePath (FinitePhaseConfiguration sites phaseCount) steps) :
    mediumEntropy
        (clock.kernel (finiteNoisyKuramotoRates K phaseValue attempts beta)) path =
      -beta * (finiteKuramotoEnergy K phaseValue (path (Fin.last steps)) -
        finiteKuramotoEnergy K phaseValue (path 0)) := by
  apply mediumEntropy_eq_negBeta_energyChange
  exact clock.log_transition_ratio_of_localDetailedBalance
    (finiteNoisyKuramotoRates K phaseValue attempts beta)
    beta (finiteKuramotoEnergy K phaseValue)
    (fun hxy => finiteNoisyKuramoto_localDetailedBalance
      K phaseValue attempts beta hxy)

/-- The integral fluctuation theorem instantiated all the way down to the uniformized finite noisy
Kuramoto kernel.  Initial forward and backward ensembles remain explicit physical choices. -/
theorem finiteNoisyKuramoto_integralFluctuationTheorem
    {sites phaseCount : ℕ} [NeZero phaseCount]
    (K : Fin sites -> Fin sites -> ℝ)
    (phaseValue : Fin phaseCount -> ℝ)
    (attempts : SymmetricAttemptRates
      (FinitePhaseConfiguration sites phaseCount))
    (beta : ℝ)
    (clock : Uniformization.Clock
      (finiteNoisyKuramotoRates K phaseValue attempts beta))
    (steps : ℕ)
    (forwardInitial backwardInitial : StrictProbabilityDistribution
      (FinitePhaseConfiguration sites phaseCount)) :
    (∑ path : FinitePath (FinitePhaseConfiguration sites phaseCount) steps,
      pathProbability forwardInitial
          (clock.kernel (finiteNoisyKuramotoRates K phaseValue attempts beta)) path *
        Real.exp (-markovPathEntropyProduction steps
          forwardInitial backwardInitial
          (clock.kernel (finiteNoisyKuramotoRates K phaseValue attempts beta)) path)) = 1 :=
  markov_integral_fluctuation_theorem steps forwardInitial backwardInitial
    (clock.kernel (finiteNoisyKuramotoRates K phaseValue attempts beta))

/-! ## Registered proof nodes -/

def node_uniformization_preservesDetailedBalance : NodeMeta :=
  { decl := ``Uniformization.Clock.preserves_detailedBalance
    rung := 0
    kind := .proven
    root := .mathematics
    title := "UNIFORMIZED THERMAL DYNAMICS: a clock above every escape rate produces a strictly positive normalized Markov kernel and preserves exact detailed balance"
    paper := "Finite continuous-time Markov uniformization" }

def node_integralFluctuationTheorem : NodeMeta :=
  { decl := ``integral_fluctuation_theorem
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE INTEGRAL FLUCTUATION THEOREM: for normalized forward and time-reversed backward path ensembles, expectation exp(-Sigma) equals one exactly"
    paper := "Finite path-probability ratio theorem; runtime conformance deferred" }

def node_noisyKuramoto_pathEnergyLaw : NodeMeta :=
  { decl := ``finiteNoisyKuramoto_mediumEntropy
    rung := 0
    kind := .proven
    root := .rooted
    title := "NOISY KURAMOTO PATH LAW: every uniformized finite-phase trajectory has medium entropy equal to -beta times its exact certified Kuramoto-energy change"
    paper := "Finite thermal Kuramoto path accounting; continuum diffusion limit deferred" }

def node_noisyKuramoto_integralFluctuationTheorem : NodeMeta :=
  { decl := ``finiteNoisyKuramoto_integralFluctuationTheorem
    rung := 0
    kind := .proven
    root := .rooted
    title := "NOISY KURAMOTO INTEGRAL FLUCTUATION THEOREM: the constructed uniformized finite-phase oscillator path law satisfies expectation exp(-Sigma)=1 exactly"
    paper := "Finite thermal Kuramoto trajectories; initial reverse ensemble explicit" }

end FiniteOscillatorFluctuationTheorem

end Foundation.Rung0
