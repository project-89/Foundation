import Foundation.Rung0_Substrate.FiniteNoisyOscillatorThermodynamics

/-!
# Sparse reversible thermodynamics and local finite oscillator moves

The earlier finite noisy-oscillator construction deliberately used a complete transition graph.
This module removes that convenience.  Rates may vanish, but their positive support must be
reversible.  Logarithmic forces are evaluated only on supported edges.  Probability conservation,
nonnegative entropy production, detailed-balance stationarity, and the finite H theorem remain
exact.

The second half instantiates the sparse theory with a genuinely local phase dynamics: two finite
oscillator configurations are adjacent exactly when they differ at one site.  Unit symmetric
attempts on those edges, biased by the destination Boltzmann weight of Foundation's actual
Kuramoto energy, obey local detailed balance and the Gibbs H theorem.

This is still a finite-state jump process.  It is not a torus-valued Langevin diffusion, does not
prove a finite-grid diffusion limit, and does not assert runtime conformance.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace SparseNoisyOscillatorThermodynamics

open FiniteMarkovThermodynamics
open FiniteNonequilibriumFreeEnergy
open FiniteNoisyOscillatorThermodynamics

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]

/-! ## Sparse reversible continuous-time thermodynamics -/

/-- Finite jump rates with possibly sparse, but exactly reciprocal, positive support. -/
structure ReversibleSparseMarkovRates (State : Type*) where
  rate : State → State → ℝ
  diagonal_zero : ∀ x, rate x x = 0
  nonnegative : ∀ x y, 0 ≤ rate x y
  reciprocal_support : ∀ x y, 0 < rate x y ↔ 0 < rate y x

namespace ReversibleSparseMarkovRates

variable (rates : ReversibleSparseMarkovRates State)

def probabilityVelocity (p : StrictProbabilityDistribution State) (x : State) : ℝ :=
  ∑ y, (p.probability y * rates.rate y x - p.probability x * rates.rate x y)

omit [Nonempty State] [DecidableEq State] in
theorem probabilityVelocity_total_zero (p : StrictProbabilityDistribution State) :
    (∑ x, rates.probabilityVelocity p x) = 0 := by
  unfold probabilityVelocity
  rw [Finset.sum_comm]
  simp only [Finset.sum_sub_distrib]
  have hswap :
      (∑ x, ∑ y, p.probability y * rates.rate y x) =
        ∑ x, ∑ y, p.probability x * rates.rate x y := by
    rw [Finset.sum_comm]
  rw [hswap, sub_self]

def DetailedBalance (equilibrium : StrictProbabilityDistribution State) : Prop :=
  ∀ x y, equilibrium.probability x * rates.rate x y =
    equilibrium.probability y * rates.rate y x

omit [Nonempty State] [DecidableEq State] in
theorem stationary_of_detailedBalance
    (equilibrium : StrictProbabilityDistribution State)
    (hbalance : rates.DetailedBalance equilibrium) :
    ∀ x, rates.probabilityVelocity equilibrium x = 0 := by
  intro x
  unfold probabilityVelocity
  apply Finset.sum_eq_zero
  intro y _
  rw [hbalance y x]
  ring

def edgeActivity (p : StrictProbabilityDistribution State) (x y : State) : ℝ :=
  p.probability x * rates.rate x y

omit [Nonempty State] [DecidableEq State] in
theorem edgeActivity_positive (p : StrictProbabilityDistribution State)
    {x y : State} (hxy : 0 < rates.rate x y) :
    0 < rates.edgeActivity p x y := mul_pos (p.positive x) hxy

def probabilityCurrent (p : StrictProbabilityDistribution State) (x y : State) : ℝ :=
  rates.edgeActivity p x y - rates.edgeActivity p y x

noncomputable def thermodynamicForce
    (p : StrictProbabilityDistribution State) (x y : State) : ℝ :=
  Real.log (rates.edgeActivity p x y) - Real.log (rates.edgeActivity p y x)

/-- Unsupported edges contribute exactly zero; logarithms are used only on reciprocal support. -/
noncomputable def pairEntropyProduction
    (p : StrictProbabilityDistribution State) (x y : State) : ℝ :=
  if 0 < rates.rate x y then
    rates.probabilityCurrent p x y * rates.thermodynamicForce p x y
  else 0

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem rate_eq_zero_of_not_positive {x y : State} (h : ¬0 < rates.rate x y) :
    rates.rate x y = 0 := le_antisymm (le_of_not_gt h) (rates.nonnegative x y)

omit [Nonempty State] [DecidableEq State] in
theorem pairEntropyProduction_nonnegative
    (p : StrictProbabilityDistribution State) (x y : State) :
    0 ≤ rates.pairEntropyProduction p x y := by
  classical
  by_cases hxy : 0 < rates.rate x y
  · rw [pairEntropyProduction, if_pos hxy]
    let a := rates.edgeActivity p x y
    let b := rates.edgeActivity p y x
    have ha : 0 < a := rates.edgeActivity_positive p hxy
    have hyx : 0 < rates.rate y x := (rates.reciprocal_support x y).mp hxy
    have hb : 0 < b := rates.edgeActivity_positive p hyx
    by_cases hab : a ≤ b
    · have hlog : Real.log a ≤ Real.log b :=
        Real.strictMonoOn_log.monotoneOn ha hb hab
      exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr hab) (sub_nonpos.mpr hlog)
    · have hba : b ≤ a := le_of_not_ge hab
      have hlog : Real.log b ≤ Real.log a :=
        Real.strictMonoOn_log.monotoneOn hb ha hba
      exact mul_nonneg (sub_nonneg.mpr hba) (sub_nonneg.mpr hlog)
  · simp [pairEntropyProduction, hxy]

noncomputable def entropyProduction (p : StrictProbabilityDistribution State) : ℝ :=
  (1 / 2 : ℝ) * ∑ x, ∑ y, rates.pairEntropyProduction p x y

omit [Nonempty State] [DecidableEq State] in
theorem entropyProduction_nonnegative (p : StrictProbabilityDistribution State) :
    0 ≤ rates.entropyProduction p := by
  unfold entropyProduction
  apply mul_nonneg (by norm_num)
  exact Finset.sum_nonneg fun x _ =>
    Finset.sum_nonneg fun y _ => rates.pairEntropyProduction_nonnegative p x y

omit [Nonempty State] [DecidableEq State] in
theorem pairEntropyProduction_eq_zero_iff
    (p : StrictProbabilityDistribution State) {x y : State}
    (hxy : 0 < rates.rate x y) :
    rates.pairEntropyProduction p x y = 0 ↔
      rates.edgeActivity p x y = rates.edgeActivity p y x := by
  rw [pairEntropyProduction, if_pos hxy]
  constructor
  · intro hzero
    rcases mul_eq_zero.mp hzero with hcurrent | hforce
    · exact sub_eq_zero.mp hcurrent
    · have hlog : Real.log (rates.edgeActivity p x y) =
          Real.log (rates.edgeActivity p y x) := sub_eq_zero.mp hforce
      have ha := rates.edgeActivity_positive p hxy
      have hb := rates.edgeActivity_positive p ((rates.reciprocal_support x y).mp hxy)
      calc
        rates.edgeActivity p x y = Real.exp (Real.log (rates.edgeActivity p x y)) :=
          (Real.exp_log ha).symm
        _ = Real.exp (Real.log (rates.edgeActivity p y x)) := by rw [hlog]
        _ = rates.edgeActivity p y x := Real.exp_log hb
  · intro hequal
    unfold probabilityCurrent
    rw [hequal, sub_self, zero_mul]

omit [Nonempty State] [DecidableEq State] in
theorem pairEntropyProduction_eq_zero_of_unsupported
    (p : StrictProbabilityDistribution State) {x y : State}
    (hxy : ¬0 < rates.rate x y) :
    rates.pairEntropyProduction p x y = 0 ∧
      rates.edgeActivity p x y = rates.edgeActivity p y x := by
  have hrate := rates.rate_eq_zero_of_not_positive hxy
  have hyx : ¬0 < rates.rate y x := by
    intro hyx
    exact hxy ((rates.reciprocal_support y x).mp hyx)
  have hreverse := rates.rate_eq_zero_of_not_positive hyx
  simp [pairEntropyProduction, edgeActivity, hrate, hreverse]

omit [Nonempty State] [DecidableEq State] in
theorem entropyProduction_eq_zero_iff_edgeBalance
    (p : StrictProbabilityDistribution State) :
    rates.entropyProduction p = 0 ↔
      ∀ x y, rates.edgeActivity p x y = rates.edgeActivity p y x := by
  classical
  constructor
  · intro hzero x y
    have hsum : (∑ x, ∑ y, rates.pairEntropyProduction p x y) = 0 := by
      unfold entropyProduction at hzero
      rcases mul_eq_zero.mp hzero with hhalf | hsum
      · norm_num at hhalf
      · exact hsum
    have houter : ∀ x, 0 ≤ ∑ y, rates.pairEntropyProduction p x y := fun x =>
      Finset.sum_nonneg fun y _ => rates.pairEntropyProduction_nonnegative p x y
    have hinner : ∀ x, (∑ y, rates.pairEntropyProduction p x y) = 0 := fun x =>
      (Finset.sum_eq_zero_iff_of_nonneg (fun x _ => houter x)).mp hsum x (Finset.mem_univ x)
    have hpairs : ∀ x y, rates.pairEntropyProduction p x y = 0 := by
      intro a b
      exact (Finset.sum_eq_zero_iff_of_nonneg
        (fun y _ => rates.pairEntropyProduction_nonnegative p a y)).mp
          (hinner a) b (Finset.mem_univ b)
    by_cases hsupport : 0 < rates.rate x y
    · exact (rates.pairEntropyProduction_eq_zero_iff p hsupport).mp (hpairs x y)
    · exact (rates.pairEntropyProduction_eq_zero_of_unsupported p hsupport).2
  · intro hbalance
    unfold entropyProduction
    apply mul_eq_zero_of_right
    apply Finset.sum_eq_zero
    intro x _
    apply Finset.sum_eq_zero
    intro y _
    by_cases hsupport : 0 < rates.rate x y
    · exact (rates.pairEntropyProduction_eq_zero_iff p hsupport).mpr (hbalance x y)
    · exact (rates.pairEntropyProduction_eq_zero_of_unsupported p hsupport).1

omit [Nonempty State] [DecidableEq State] in
theorem entropyProduction_eq_zero_of_detailedBalance
    (equilibrium : StrictProbabilityDistribution State)
    (hbalance : rates.DetailedBalance equilibrium) :
    rates.entropyProduction equilibrium = 0 :=
  (rates.entropyProduction_eq_zero_iff_edgeBalance equilibrium).mpr hbalance

noncomputable def equilibriumLogDensity
    (p equilibrium : StrictProbabilityDistribution State) (x : State) : ℝ :=
  Real.log (p.probability x / equilibrium.probability x)

noncomputable def relativeEntropyVelocity
    (p equilibrium : StrictProbabilityDistribution State) : ℝ :=
  ∑ x, rates.probabilityVelocity p x * equilibriumLogDensity p equilibrium x

omit [Nonempty State] [DecidableEq State] in
theorem thermodynamicForce_eq_equilibriumLogDensity_sub
    (p equilibrium : StrictProbabilityDistribution State)
    (hbalance : rates.DetailedBalance equilibrium)
    {x y : State} (hxy : 0 < rates.rate x y) :
    rates.thermodynamicForce p x y = equilibriumLogDensity p equilibrium x -
      equilibriumLogDensity p equilibrium y := by
  have hpx : p.probability x ≠ 0 := ne_of_gt (p.positive x)
  have hpy : p.probability y ≠ 0 := ne_of_gt (p.positive y)
  have hex : equilibrium.probability x ≠ 0 := ne_of_gt (equilibrium.positive x)
  have hey : equilibrium.probability y ≠ 0 := ne_of_gt (equilibrium.positive y)
  have hqxy : rates.rate x y ≠ 0 := ne_of_gt hxy
  have hqyxpos : 0 < rates.rate y x := (rates.reciprocal_support x y).mp hxy
  have hqyx : rates.rate y x ≠ 0 := ne_of_gt hqyxpos
  have hbalanceLog :
      Real.log (equilibrium.probability x) + Real.log (rates.rate x y) =
        Real.log (equilibrium.probability y) + Real.log (rates.rate y x) := by
    rw [← Real.log_mul hex hqxy, ← Real.log_mul hey hqyx, hbalance x y]
  unfold thermodynamicForce edgeActivity equilibriumLogDensity
  rw [Real.log_mul hpx hqxy, Real.log_mul hpy hqyx,
    Real.log_div hpx hex, Real.log_div hpy hey]
  linarith

omit [Nonempty State] [DecidableEq State] in
theorem pairEntropyProduction_eq_relativeLogDensity
    (p equilibrium : StrictProbabilityDistribution State)
    (hbalance : rates.DetailedBalance equilibrium) (x y : State) :
    rates.pairEntropyProduction p x y = rates.probabilityCurrent p x y *
      (equilibriumLogDensity p equilibrium x -
        equilibriumLogDensity p equilibrium y) := by
  classical
  by_cases hxy : 0 < rates.rate x y
  · rw [pairEntropyProduction, if_pos hxy,
      rates.thermodynamicForce_eq_equilibriumLogDensity_sub p equilibrium hbalance hxy]
  · have hzero := rates.pairEntropyProduction_eq_zero_of_unsupported p hxy
    rw [hzero.1]
    unfold probabilityCurrent
    rw [hzero.2, sub_self, zero_mul]

omit [Nonempty State] [DecidableEq State] in
theorem relativeEntropyVelocity_eq_neg_entropyProduction
    (p equilibrium : StrictProbabilityDistribution State)
    (hbalance : rates.DetailedBalance equilibrium) :
    rates.relativeEntropyVelocity p equilibrium = -(rates.entropyProduction p) := by
  classical
  let activity : State → State → ℝ := fun x y => rates.edgeActivity p x y
  let logDensity : State → ℝ := fun x => equilibriumLogDensity p equilibrium x
  have hpair : ∀ x y, rates.pairEntropyProduction p x y =
      (activity x y - activity y x) * (logDensity x - logDensity y) := by
    intro x y
    exact rates.pairEntropyProduction_eq_relativeLogDensity p equilibrium hbalance x y
  have hswap :
      (∑ x, ∑ y, activity y x * (logDensity x - logDensity y)) =
        -(∑ x, ∑ y, activity x y * (logDensity x - logDensity y)) := by
    rw [Finset.sum_comm]
    simp_rw [show ∀ x y, activity x y * (logDensity y - logDensity x) =
        -(activity x y * (logDensity x - logDensity y)) by intro x y; ring]
    simp only [Finset.sum_neg_distrib]
  have hproduction : rates.entropyProduction p =
      ∑ x, ∑ y, activity x y * (logDensity x - logDensity y) := by
    unfold entropyProduction
    simp_rw [hpair, sub_mul, Finset.sum_sub_distrib]
    rw [hswap]
    ring
  have hvelocity : rates.relativeEntropyVelocity p equilibrium =
      -(∑ x, ∑ y, activity x y * (logDensity x - logDensity y)) := by
    unfold relativeEntropyVelocity probabilityVelocity
    change (∑ x, (∑ y, (activity y x - activity x y)) * logDensity x) = _
    simp_rw [Finset.sum_mul, sub_mul, Finset.sum_sub_distrib]
    have hinflow : (∑ x, ∑ y, activity y x * logDensity x) =
        ∑ x, ∑ y, activity x y * logDensity y := by rw [Finset.sum_comm]
    rw [hinflow]
    simp_rw [mul_sub, Finset.sum_sub_distrib]
    ring
  rw [hvelocity, hproduction]

omit [Nonempty State] [DecidableEq State] in
theorem relativeEntropyVelocity_nonpositive
    (p equilibrium : StrictProbabilityDistribution State)
    (hbalance : rates.DetailedBalance equilibrium) :
    rates.relativeEntropyVelocity p equilibrium ≤ 0 := by
  rw [rates.relativeEntropyVelocity_eq_neg_entropyProduction p equilibrium hbalance]
  exact neg_nonpos.mpr (rates.entropyProduction_nonnegative p)

/-! ## Time-dependent sparse H theorem -/

noncomputable def relativeEntropyAlong
    (trajectory : ℝ → State → ℝ)
    (equilibrium : StrictProbabilityDistribution State) (t : ℝ) : ℝ :=
  ∑ x, trajectory t x * Real.log (trajectory t x / equilibrium.probability x)

omit [Nonempty State] [DecidableEq State] in
theorem relativeEntropyAlong_hasDerivAt
    (p equilibrium : StrictProbabilityDistribution State)
    (trajectory : ℝ → State → ℝ) (t : ℝ)
    (hvalue : ∀ x, trajectory t x = p.probability x)
    (hfollows : ∀ x, HasDerivAt (fun s => trajectory s x)
      (rates.probabilityVelocity p x) t) :
    HasDerivAt (fun s => relativeEntropyAlong trajectory equilibrium s)
      (rates.relativeEntropyVelocity p equilibrium) t := by
  have hterm : ∀ x, HasDerivAt
      (fun s => trajectory s x *
        Real.log (trajectory s x / equilibrium.probability x))
      (rates.probabilityVelocity p x *
        (equilibriumLogDensity p equilibrium x + 1)) t := by
    intro x
    have heq : equilibrium.probability x ≠ 0 := ne_of_gt (equilibrium.positive x)
    have hp : p.probability x ≠ 0 := ne_of_gt (p.positive x)
    have hquot := (hfollows x).div_const (equilibrium.probability x)
    have hquotValue : trajectory t x / equilibrium.probability x ≠ 0 := by
      rw [hvalue x]
      exact div_ne_zero hp heq
    have hlog := hquot.log hquotValue
    have hproduct := (hfollows x).fun_mul hlog
    convert hproduct using 1
    rw [hvalue x]
    unfold equilibriumLogDensity
    field_simp
  have hsum := HasDerivAt.fun_sum
    (u := Finset.univ) (fun x _ => hterm x)
  change HasDerivAt (fun s => relativeEntropyAlong trajectory equilibrium s)
    (rates.relativeEntropyVelocity p equilibrium) t
  convert hsum using 1
  unfold relativeEntropyVelocity
  simp_rw [mul_add, Finset.sum_add_distrib, mul_one]
  rw [rates.probabilityVelocity_total_zero p, add_zero]

omit [Nonempty State] [DecidableEq State] in
theorem relativeEntropyAlong_hasDerivAt_eq_neg_entropyProduction
    (p equilibrium : StrictProbabilityDistribution State)
    (hbalance : rates.DetailedBalance equilibrium)
    (trajectory : ℝ → State → ℝ) (t : ℝ)
    (hvalue : ∀ x, trajectory t x = p.probability x)
    (hfollows : ∀ x, HasDerivAt (fun s => trajectory s x)
      (rates.probabilityVelocity p x) t) :
    HasDerivAt (fun s => relativeEntropyAlong trajectory equilibrium s)
      (-(rates.entropyProduction p)) t := by
  rw [← rates.relativeEntropyVelocity_eq_neg_entropyProduction p equilibrium hbalance]
  exact rates.relativeEntropyAlong_hasDerivAt p equilibrium trajectory t hvalue hfollows

omit [Nonempty State] [DecidableEq State] in
theorem relativeEntropyAlong_deriv_nonpositive
    (p equilibrium : StrictProbabilityDistribution State)
    (hbalance : rates.DetailedBalance equilibrium)
    (trajectory : ℝ → State → ℝ) (t : ℝ)
    (hvalue : ∀ x, trajectory t x = p.probability x)
    (hfollows : ∀ x, HasDerivAt (fun s => trajectory s x)
      (rates.probabilityVelocity p x) t) :
    deriv (fun s => relativeEntropyAlong trajectory equilibrium s) t ≤ 0 := by
  rw [(rates.relativeEntropyAlong_hasDerivAt_eq_neg_entropyProduction
    p equilibrium hbalance trajectory t hvalue hfollows).deriv]
  exact neg_nonpos.mpr (rates.entropyProduction_nonnegative p)

end ReversibleSparseMarkovRates

/-! ## Symmetric sparse attempts and Gibbs rates -/

/-- A symmetric attempt clock supported on a nominated reversible move relation. -/
structure SymmetricSupportedAttempts (State : Type*) (Allowed : State → State → Prop) where
  attempt : State → State → ℝ
  zero_of_forbidden : ∀ x y, ¬Allowed x y → attempt x y = 0
  positive_of_allowed : ∀ x y, Allowed x y → 0 < attempt x y
  symmetric : ∀ x y, attempt x y = attempt y x
  allowed_symmetric : ∀ x y, Allowed x y ↔ Allowed y x
  allowed_irrefl : ∀ x, ¬Allowed x x

namespace SymmetricSupportedAttempts

variable {Allowed : State → State → Prop}

noncomputable def boltzmannRates
    (attempts : SymmetricSupportedAttempts State Allowed)
    (beta : ℝ) (energy : State → ℝ) : ReversibleSparseMarkovRates State := by
  classical
  exact
    { rate := fun x y => if h : Allowed x y then
        attempts.attempt x y * Real.exp (-beta * energy y) else 0
      diagonal_zero := fun x => by simp [attempts.allowed_irrefl x]
      nonnegative := fun x y => by
        split_ifs with h
        · exact mul_nonneg (le_of_lt (attempts.positive_of_allowed x y h))
            (Real.exp_pos _).le
        · exact le_rfl
      reciprocal_support := fun x y => by
        constructor
        · intro hpos
          have hallowed : Allowed x y := by
            by_contra hnot
            simp [hnot] at hpos
          have hreverse := (attempts.allowed_symmetric x y).mp hallowed
          split
          · exact mul_pos (attempts.positive_of_allowed y x hreverse) (Real.exp_pos _)
          · rename_i hnot
            exact (hnot hreverse).elim
        · intro hpos
          have hallowed : Allowed y x := by
            by_contra hnot
            simp [hnot] at hpos
          have hforward := (attempts.allowed_symmetric x y).mpr hallowed
          split
          · exact mul_pos (attempts.positive_of_allowed x y hforward) (Real.exp_pos _)
          · rename_i hnot
            exact (hnot hforward).elim }

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem boltzmannRates_apply_of_allowed
    (attempts : SymmetricSupportedAttempts State Allowed)
    (beta : ℝ) (energy : State → ℝ)
    {x y : State} (hxy : Allowed x y) :
    (attempts.boltzmannRates beta energy).rate x y =
      attempts.attempt x y * Real.exp (-beta * energy y) := by
  simp [boltzmannRates, hxy]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem log_boltzmannRates_ratio
    (attempts : SymmetricSupportedAttempts State Allowed)
    (beta : ℝ) (energy : State → ℝ)
    {x y : State} (hxy : Allowed x y) :
    Real.log ((attempts.boltzmannRates beta energy).rate x y /
      (attempts.boltzmannRates beta energy).rate y x) =
      -beta * (energy y - energy x) := by
  rw [attempts.boltzmannRates_apply_of_allowed beta energy hxy,
    attempts.boltzmannRates_apply_of_allowed beta energy
      ((attempts.allowed_symmetric x y).mp hxy), attempts.symmetric x y]
  have hattempt : attempts.attempt y x ≠ 0 :=
    ne_of_gt (attempts.positive_of_allowed y x ((attempts.allowed_symmetric x y).mp hxy))
  have hex : Real.exp (-beta * energy x) ≠ 0 := Real.exp_ne_zero _
  rw [show (attempts.attempt y x * Real.exp (-beta * energy y)) /
      (attempts.attempt y x * Real.exp (-beta * energy x)) =
      Real.exp (-beta * (energy y - energy x)) by
        field_simp
        rw [← Real.exp_add]
        congr 1
        ring, Real.log_exp]

omit [DecidableEq State] in
theorem boltzmannRates_detailedBalance
    (attempts : SymmetricSupportedAttempts State Allowed)
    (beta : ℝ) (energy : State → ℝ) :
    (attempts.boltzmannRates beta energy).DetailedBalance
      (gibbsEquilibrium beta energy) := by
  intro x y
  by_cases hxy : Allowed x y
  · rw [attempts.boltzmannRates_apply_of_allowed beta energy hxy,
      attempts.boltzmannRates_apply_of_allowed beta energy
        ((attempts.allowed_symmetric x y).mp hxy)]
    change (Real.exp (-beta * energy x) / gibbsPartition beta energy) *
        (attempts.attempt x y * Real.exp (-beta * energy y)) =
      (Real.exp (-beta * energy y) / gibbsPartition beta energy) *
        (attempts.attempt y x * Real.exp (-beta * energy x))
    rw [attempts.symmetric x y]
    ring
  · have hyx : ¬Allowed y x := by
      intro hyx
      exact hxy ((attempts.allowed_symmetric x y).mpr hyx)
    simp [boltzmannRates, hxy, hyx]

end SymmetricSupportedAttempts

/-! ## Exact single-site finite phase moves -/

variable {sites phaseCount : ℕ} [NeZero phaseCount]

/-- Two configurations are adjacent when one, and only one required witness site, changes.
All other coordinates are exactly preserved. -/
def SingleSiteMove
    (x y : FinitePhaseConfiguration sites phaseCount) : Prop :=
  ∃ i, x i ≠ y i ∧ ∀ j, j ≠ i → x j = y j

omit [NeZero phaseCount] in
theorem singleSiteMove_irrefl
    (x : FinitePhaseConfiguration sites phaseCount) : ¬SingleSiteMove x x := by
  rintro ⟨i, hne, _⟩
  exact hne rfl

omit [NeZero phaseCount] in
theorem singleSiteMove_symmetric
    (x y : FinitePhaseConfiguration sites phaseCount) :
    SingleSiteMove x y ↔ SingleSiteMove y x := by
  constructor <;> rintro ⟨i, hne, hsame⟩
  · exact ⟨i, Ne.symm hne, fun j hji => (hsame j hji).symm⟩
  · exact ⟨i, Ne.symm hne, fun j hji => (hsame j hji).symm⟩

/-- Unit attempts on exactly the single-site edges. -/
noncomputable def unitSingleSiteAttempts :
    SymmetricSupportedAttempts (FinitePhaseConfiguration sites phaseCount)
      SingleSiteMove := by
  classical
  exact
    { attempt := fun x y => if SingleSiteMove x y then 1 else 0
      zero_of_forbidden := fun x y h => by simp [h]
      positive_of_allowed := fun x y h => by simp [h]
      symmetric := fun x y => by
        by_cases h : SingleSiteMove x y
        · simp [h, (singleSiteMove_symmetric x y).mp h]
        · have hr : ¬SingleSiteMove y x :=
            fun hyx => h ((singleSiteMove_symmetric x y).mpr hyx)
          simp [h, hr]
      allowed_symmetric := singleSiteMove_symmetric
      allowed_irrefl := singleSiteMove_irrefl }

/-- Sparse, local, thermally biased dynamics on the actual finite Kuramoto landscape. -/
noncomputable def sparseNoisyKuramotoRates
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ) (beta : ℝ) :
    ReversibleSparseMarkovRates (FinitePhaseConfiguration sites phaseCount) :=
  unitSingleSiteAttempts.boltzmannRates beta (finiteKuramotoEnergy K phaseValue)

omit [NeZero phaseCount] in
theorem sparseNoisyKuramoto_forbidden_rate_zero
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ) (beta : ℝ)
    {x y : FinitePhaseConfiguration sites phaseCount}
    (hxy : ¬SingleSiteMove x y) :
    (sparseNoisyKuramotoRates K phaseValue beta).rate x y = 0 := by
  simp [sparseNoisyKuramotoRates, SymmetricSupportedAttempts.boltzmannRates, hxy]

omit [NeZero phaseCount] in
theorem sparseNoisyKuramoto_rate_positive_iff_singleSiteMove
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ) (beta : ℝ)
    (x y : FinitePhaseConfiguration sites phaseCount) :
    0 < (sparseNoisyKuramotoRates K phaseValue beta).rate x y ↔
      SingleSiteMove x y := by
  constructor
  · intro hpositive
    by_contra hforbidden
    rw [sparseNoisyKuramoto_forbidden_rate_zero K phaseValue beta hforbidden] at hpositive
    exact (lt_irrefl 0) hpositive
  · intro hmove
    simp [sparseNoisyKuramotoRates, SymmetricSupportedAttempts.boltzmannRates,
      hmove, unitSingleSiteAttempts, Real.exp_pos]

omit [NeZero phaseCount] in
theorem sparseNoisyKuramoto_localDetailedBalance
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ) (beta : ℝ)
    {x y : FinitePhaseConfiguration sites phaseCount}
    (hxy : SingleSiteMove x y) :
    Real.log ((sparseNoisyKuramotoRates K phaseValue beta).rate x y /
      (sparseNoisyKuramotoRates K phaseValue beta).rate y x) =
      -beta * (finiteKuramotoEnergy K phaseValue y -
        finiteKuramotoEnergy K phaseValue x) :=
  SymmetricSupportedAttempts.log_boltzmannRates_ratio unitSingleSiteAttempts beta
    (finiteKuramotoEnergy K phaseValue) hxy

theorem sparseNoisyKuramoto_gibbsDetailedBalance
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ) (beta : ℝ) :
    (sparseNoisyKuramotoRates K phaseValue beta).DetailedBalance
      (gibbsEquilibrium beta (finiteKuramotoEnergy K phaseValue)) :=
  SymmetricSupportedAttempts.boltzmannRates_detailedBalance unitSingleSiteAttempts beta
    (finiteKuramotoEnergy K phaseValue)

theorem sparseNoisyKuramoto_gibbsStationary
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ) (beta : ℝ) :
    ∀ x, (sparseNoisyKuramotoRates K phaseValue beta).probabilityVelocity
      (gibbsEquilibrium beta (finiteKuramotoEnergy K phaseValue)) x = 0 :=
  (sparseNoisyKuramotoRates K phaseValue beta).stationary_of_detailedBalance
    (gibbsEquilibrium beta (finiteKuramotoEnergy K phaseValue))
    (sparseNoisyKuramoto_gibbsDetailedBalance K phaseValue beta)

theorem sparseNoisyKuramoto_relativeEntropyVelocity
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ) (beta : ℝ)
    (p : StrictProbabilityDistribution (FinitePhaseConfiguration sites phaseCount)) :
    (sparseNoisyKuramotoRates K phaseValue beta).relativeEntropyVelocity p
      (gibbsEquilibrium beta (finiteKuramotoEnergy K phaseValue)) =
      -((sparseNoisyKuramotoRates K phaseValue beta).entropyProduction p) :=
  (sparseNoisyKuramotoRates K phaseValue beta).relativeEntropyVelocity_eq_neg_entropyProduction
    p (gibbsEquilibrium beta (finiteKuramotoEnergy K phaseValue))
    (sparseNoisyKuramoto_gibbsDetailedBalance K phaseValue beta)

theorem passive_sparseNoisyKuramoto_capitalRate_nonpositive
    (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ)
    (beta scale capitalRate : ℝ)
    (p : StrictProbabilityDistribution (FinitePhaseConfiguration sites phaseCount))
    (hscale : 0 < scale)
    (hcalibrated : scale * capitalRate ≤
      (sparseNoisyKuramotoRates K phaseValue beta).relativeEntropyVelocity p
        (gibbsEquilibrium beta (finiteKuramotoEnergy K phaseValue))) :
    capitalRate ≤ 0 := by
  rw [sparseNoisyKuramoto_relativeEntropyVelocity] at hcalibrated
  have hproduction :=
    (sparseNoisyKuramotoRates K phaseValue beta).entropyProduction_nonnegative p
  by_contra hnot
  have hcapital : 0 < capitalRate := lt_of_not_ge hnot
  have hpositive : 0 < scale * capitalRate := mul_pos hscale hcapital
  linarith

/-! ## Registered proof nodes -/

def node_sparseMarkov_secondLaw : NodeMeta :=
  { decl := ``ReversibleSparseMarkovRates.entropyProduction_nonnegative
    rung := 0
    kind := .proven
    root := .unrooted
    title := "SPARSE REVERSIBLE SECOND LAW: reciprocal positive support suffices for nonnegative finite entropy production; absent edges contribute exactly zero"
    paper := "Sparse finite-state stochastic thermodynamics" }

def node_sparseNoisyKuramoto_localDetailedBalance : NodeMeta :=
  { decl := ``sparseNoisyKuramoto_localDetailedBalance
    rung := 0
    kind := .proven
    root := .unrooted
    title := "LOCAL NOISY KURAMOTO LAW: exact one-site phase moves obey Boltzmann local detailed balance on the certified finite Kuramoto energy landscape"
    paper := "Local finite oscillator thermalization; continuum limit deferred" }

def node_sparseNoisyKuramoto_hTheorem : NodeMeta :=
  { decl := ``sparseNoisyKuramoto_relativeEntropyVelocity
    rung := 0
    kind := .proven
    root := .unrooted
    title := "LOCAL OSCILLATOR H THEOREM: single-site noisy Kuramoto dynamics dissipate relative entropy exactly as minus sparse entropy production"
    paper := "Oscillatory-system thermodynamics program" }

end SparseNoisyOscillatorThermodynamics

end Foundation.Rung0
