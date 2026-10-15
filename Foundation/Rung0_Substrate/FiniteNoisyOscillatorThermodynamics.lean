import Foundation.Rung0_Substrate.Kuramoto
import Foundation.Rung0_Substrate.FiniteMarkovThermodynamics
import Foundation.Rung0_Substrate.FiniteNonequilibriumFreeEnergy
import Foundation.Rung0_Substrate.CoherenceCapitalThermodynamics

/-!
# A finite noisy-oscillator thermodynamic realization

This module closes a precise finite-state version of the oscillator-to-thermodynamics bridge.
A finite phase alphabet is embedded into the actual Foundation Kuramoto energy.  Symmetric,
strictly positive attempt frequencies are biased by the destination Boltzmann weight.  The
resulting continuous-time jump rates obey local detailed balance and make the exact normalized
Gibbs distribution stationary.

The construction is a finite phase discretization, not the continuum Langevin diffusion on a
torus.  It does not claim that a runtime uses these rates.  Full-support attempts are explicit;
sparse local moves and a diffusion-limit theorem remain separate obligations.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace FiniteNoisyOscillatorThermodynamics

open FiniteMarkovThermodynamics
open FiniteNonequilibriumFreeEnergy
open CoherenceCapitalThermodynamics

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]

/-- A symmetric full-support attempt clock.  The diagonal is unused and fixed to zero. -/
structure SymmetricAttemptRates (State : Type*) where
  attempt : State -> State -> ℝ
  diagonal_zero : forall x, attempt x x = 0
  offDiagonal_positive : forall x y, x ≠ y -> 0 < attempt x y
  symmetric : forall x y, attempt x y = attempt y x

namespace SymmetricAttemptRates

variable (attempts : SymmetricAttemptRates State)

/-- Energy-biased continuous-time rates.  A proposed destination `y` receives Boltzmann weight
`exp (-beta * energy y)`.  Symmetry of the bare attempt clock then gives exact local detailed
balance. -/
noncomputable def boltzmannRates (beta : ℝ) (energy : State -> ℝ) :
    StrictFiniteMarkovRates State where
  rate x y := if x = y then 0 else
    attempts.attempt x y * Real.exp (-beta * energy y)
  diagonal_zero x := by simp
  offDiagonal_positive x y hxy := by
    rw [if_neg hxy]
    exact mul_pos (attempts.offDiagonal_positive x y hxy) (Real.exp_pos _)

omit [Fintype State] [Nonempty State] in
theorem boltzmannRates_apply_of_ne (beta : ℝ) (energy : State -> ℝ)
    {x y : State} (hxy : x ≠ y) :
    (attempts.boltzmannRates beta energy).rate x y =
      attempts.attempt x y * Real.exp (-beta * energy y) := by
  simp [boltzmannRates, hxy]

/- Exact local detailed balance at the rate level. -/
omit [Fintype State] [Nonempty State] in
theorem boltzmannRates_ratio (beta : ℝ) (energy : State -> ℝ)
    {x y : State} (hxy : x ≠ y) :
    (attempts.boltzmannRates beta energy).rate x y /
        (attempts.boltzmannRates beta energy).rate y x =
      Real.exp (-beta * (energy y - energy x)) := by
  rw [attempts.boltzmannRates_apply_of_ne beta energy hxy,
    attempts.boltzmannRates_apply_of_ne beta energy (Ne.symm hxy),
    attempts.symmetric x y]
  have hattempt : attempts.attempt y x ≠ 0 :=
    ne_of_gt (attempts.offDiagonal_positive y x (Ne.symm hxy))
  have hex : Real.exp (-beta * energy x) ≠ 0 := Real.exp_ne_zero _
  field_simp
  rw [← Real.exp_add]
  congr 1
  ring

/- Logarithmic local detailed balance, exposing the signed energy increment. -/
omit [Fintype State] [Nonempty State] in
theorem log_boltzmannRates_ratio (beta : ℝ) (energy : State -> ℝ)
    {x y : State} (hxy : x ≠ y) :
    Real.log ((attempts.boltzmannRates beta energy).rate x y /
        (attempts.boltzmannRates beta energy).rate y x) =
      -beta * (energy y - energy x) := by
  rw [attempts.boltzmannRates_ratio beta energy hxy, Real.log_exp]

/-- The exact finite Gibbs distribution satisfies detailed balance for the constructed rates. -/
theorem boltzmannRates_detailedBalance (beta : ℝ) (energy : State -> ℝ) :
    (attempts.boltzmannRates beta energy).DetailedBalance
      (gibbsEquilibrium beta energy) := by
  intro x y
  by_cases hxy : x = y
  · subst y
    rfl
  · rw [attempts.boltzmannRates_apply_of_ne beta energy hxy,
      attempts.boltzmannRates_apply_of_ne beta energy (Ne.symm hxy)]
    change (Real.exp (-beta * energy x) / gibbsPartition beta energy) *
        (attempts.attempt x y * Real.exp (-beta * energy y)) =
      (Real.exp (-beta * energy y) / gibbsPartition beta energy) *
        (attempts.attempt y x * Real.exp (-beta * energy x))
    rw [attempts.symmetric x y]
    ring

theorem boltzmannRates_stationary (beta : ℝ) (energy : State -> ℝ) :
    forall x, (attempts.boltzmannRates beta energy).probabilityVelocity
      (gibbsEquilibrium beta energy) x = 0 :=
  (attempts.boltzmannRates beta energy).stationary_of_detailedBalance
    (gibbsEquilibrium beta energy)
    (attempts.boltzmannRates_detailedBalance beta energy)

theorem boltzmannRates_equilibrium_entropyProduction_zero
    (beta : ℝ) (energy : State -> ℝ) :
    (attempts.boltzmannRates beta energy).entropyProduction
      (gibbsEquilibrium beta energy) = 0 :=
  (attempts.boltzmannRates beta energy).entropyProduction_eq_zero_of_detailedBalance
    (gibbsEquilibrium beta energy)
    (attempts.boltzmannRates_detailedBalance beta energy)

/-- The existing finite H-theorem now fires on an explicitly energy-generated noisy system. -/
theorem boltzmannRates_relativeEntropyVelocity
    (beta : ℝ) (energy : State -> ℝ)
    (p : StrictProbabilityDistribution State) :
    (attempts.boltzmannRates beta energy).relativeEntropyVelocity p
        (gibbsEquilibrium beta energy) =
      -((attempts.boltzmannRates beta energy).entropyProduction p) :=
  (attempts.boltzmannRates beta energy).relativeEntropyVelocity_eq_neg_entropyProduction
    p (gibbsEquilibrium beta energy)
    (attempts.boltzmannRates_detailedBalance beta energy)

end SymmetricAttemptRates

/-! ## The actual finite Kuramoto energy landscape -/

/-- A finite oscillator configuration: each site occupies one point of a finite phase alphabet. -/
abbrev FinitePhaseConfiguration (sites phaseCount : ℕ) :=
  Fin sites -> Fin phaseCount

/-- Embed a finite phase word into Foundation's Euclidean Kuramoto phase space. -/
def finitePhaseVector {sites phaseCount : ℕ}
    (phaseValue : Fin phaseCount -> ℝ)
    (configuration : FinitePhaseConfiguration sites phaseCount) :
    EuclideanSpace ℝ (Fin sites) :=
  WithLp.toLp 2 (fun i => phaseValue (configuration i))

/-- The actual certified Kuramoto energy restricted to a finite phase alphabet. -/
noncomputable def finiteKuramotoEnergy {sites phaseCount : ℕ}
    (K : Fin sites -> Fin sites -> ℝ)
    (phaseValue : Fin phaseCount -> ℝ)
    (configuration : FinitePhaseConfiguration sites phaseCount) : ℝ :=
  kuramotoEnergy K (finitePhaseVector phaseValue configuration)

variable {sites phaseCount : ℕ} [NeZero phaseCount]

/-- Noisy finite Kuramoto jump rates obtained by applying the energy-biased construction to the
actual restricted Kuramoto energy. -/
noncomputable def finiteNoisyKuramotoRates
    (K : Fin sites -> Fin sites -> ℝ)
    (phaseValue : Fin phaseCount -> ℝ)
    (attempts : SymmetricAttemptRates
      (FinitePhaseConfiguration sites phaseCount))
    (beta : ℝ) : StrictFiniteMarkovRates
      (FinitePhaseConfiguration sites phaseCount) :=
  attempts.boltzmannRates beta (finiteKuramotoEnergy K phaseValue)

omit [NeZero phaseCount] in
theorem finiteNoisyKuramoto_localDetailedBalance
    (K : Fin sites -> Fin sites -> ℝ)
    (phaseValue : Fin phaseCount -> ℝ)
    (attempts : SymmetricAttemptRates
      (FinitePhaseConfiguration sites phaseCount))
    (beta : ℝ) {x y : FinitePhaseConfiguration sites phaseCount}
    (hxy : x ≠ y) :
    Real.log ((finiteNoisyKuramotoRates K phaseValue attempts beta).rate x y /
        (finiteNoisyKuramotoRates K phaseValue attempts beta).rate y x) =
      -beta * (finiteKuramotoEnergy K phaseValue y -
        finiteKuramotoEnergy K phaseValue x) :=
  attempts.log_boltzmannRates_ratio beta
    (finiteKuramotoEnergy K phaseValue) hxy

theorem finiteNoisyKuramoto_gibbsDetailedBalance
    (K : Fin sites -> Fin sites -> ℝ)
    (phaseValue : Fin phaseCount -> ℝ)
    (attempts : SymmetricAttemptRates
      (FinitePhaseConfiguration sites phaseCount))
    (beta : ℝ) :
    (finiteNoisyKuramotoRates K phaseValue attempts beta).DetailedBalance
      (gibbsEquilibrium beta (finiteKuramotoEnergy K phaseValue)) :=
  attempts.boltzmannRates_detailedBalance beta
    (finiteKuramotoEnergy K phaseValue)

theorem finiteNoisyKuramoto_relativeEntropyVelocity
    (K : Fin sites -> Fin sites -> ℝ)
    (phaseValue : Fin phaseCount -> ℝ)
    (attempts : SymmetricAttemptRates
      (FinitePhaseConfiguration sites phaseCount))
    (beta : ℝ)
    (p : StrictProbabilityDistribution
      (FinitePhaseConfiguration sites phaseCount)) :
    (finiteNoisyKuramotoRates K phaseValue attempts beta).relativeEntropyVelocity p
        (gibbsEquilibrium beta (finiteKuramotoEnergy K phaseValue)) =
      -((finiteNoisyKuramotoRates K phaseValue attempts beta).entropyProduction p) :=
  attempts.boltzmannRates_relativeEntropyVelocity beta
    (finiteKuramotoEnergy K phaseValue) p

/-- Infinitesimal passive boundary for calibrated coherence capital.  If its scaled production
rate fits inside the changing Gibbs negentropy, passive detailed-balance relaxation cannot make
that capital rate positive. -/
theorem passive_noisyKuramoto_capitalRate_nonpositive
    (K : Fin sites -> Fin sites -> ℝ)
    (phaseValue : Fin phaseCount -> ℝ)
    (attempts : SymmetricAttemptRates
      (FinitePhaseConfiguration sites phaseCount))
    (beta scale capitalRate : ℝ)
    (p : StrictProbabilityDistribution
      (FinitePhaseConfiguration sites phaseCount))
    (hscale : 0 < scale)
    (hcalibrated : scale * capitalRate <=
      (finiteNoisyKuramotoRates K phaseValue attempts beta).relativeEntropyVelocity p
        (gibbsEquilibrium beta (finiteKuramotoEnergy K phaseValue))) :
    capitalRate <= 0 := by
  rw [finiteNoisyKuramoto_relativeEntropyVelocity] at hcalibrated
  have hproduction :=
    (finiteNoisyKuramotoRates K phaseValue attempts beta).entropyProduction_nonnegative p
  by_contra hnot
  have hcapital : 0 < capitalRate := lt_of_not_ge hnot
  have hpositive : 0 < scale * capitalRate := mul_pos hscale hcapital
  linarith

/-! ## Registered proof nodes -/

def node_finiteNoisyOscillator_localDetailedBalance : NodeMeta :=
  { decl := ``SymmetricAttemptRates.log_boltzmannRates_ratio
    rung := 0
    kind := .proven
    root := .unrooted
    title := "FINITE NOISY-OSCILLATOR LOCAL DETAILED BALANCE: symmetric attempts biased by destination Boltzmann weight obey log(q_xy/q_yx) = -beta(E_y-E_x)"
    paper := "Finite-state thermal jump realization; continuum Langevin limit deferred" }

def node_finiteNoisyKuramoto_gibbsStationary : NodeMeta :=
  { decl := ``finiteNoisyKuramoto_gibbsDetailedBalance
    rung := 0
    kind := .proven
    root := .unrooted
    title := "FINITE NOISY KURAMOTO GIBBS LAW: the actual certified Kuramoto energy restricted to a finite phase alphabet generates detailed-balance jump dynamics with exact Gibbs equilibrium"
    paper := "Finite phase discretization of thermal Kuramoto dynamics" }

def node_passiveNoisyKuramoto_capitalRate : NodeMeta :=
  { decl := ``passive_noisyKuramoto_capitalRate_nonpositive
    rung := 0
    kind := .proven
    root := .unrooted
    title := "PASSIVE OSCILLATOR CAPITAL BOUNDARY: calibrated coherence-capital rate cannot be positive under unpowered detailed-balance relaxation because Gibbs negentropy dissipates as -entropy production"
    paper := "Oscillatory-system thermodynamics program; calibration remains explicit" }

end FiniteNoisyOscillatorThermodynamics

end Foundation.Rung0
