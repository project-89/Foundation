import Foundation.Rung0_Substrate.OscillatorySystemRealization
import Foundation.Rung0_Substrate.CertifiedCoherenceGrowth

/-!
# Oscillator-derived coherence-capital growth

This module closes a specific missing bridge in the coherence-capital program.  It does not assume
that capital production is nonnegative.  Instead it chooses an explicit oscillator observable,

`phase alignment = energy ceiling - Kuramoto energy`,

and derives its rate from the reciprocal or gain-controlled nonreciprocal phase equation.  At a
fixed structural level the resulting capital rate is therefore an exact dissipation ledger:

* reciprocal flow: `C' = richness * ‖kuramotoGrad‖²`;
* directed flow: `C' = richness * (1/2 * ‖kuramotoGrad‖² - gain * residualPower)`.

The directed inequality is load-bearing.  A nonreciprocal current may spend the reciprocal
dissipation budget; excess residual power can reverse capital production.  No theorem here calls
that reversal learning.

The second half connects the derived continuous law to the existing certified execution algebra.
A lawful flow segment is accepted, a strictly productive segment strictly increases capital, and
an uncertified proposal is restored to the exact pre-step phase.  This is physical state equality,
not merely equality of a score.

Honest boundary: structural richness is fixed during each continuous epoch.  Topology-changing
growth remains a certified boundary transition governed by `CertifiedCoherenceGrowth`; this file
does not derive particle, atom, cell, or mind formation from arbitrary oscillator initial data.
-/

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace

namespace OscillatoryCoherenceCapitalGrowth

noncomputable section

variable {n : ℕ}

/-- The oscillator-facing phase-alignment observable: stored headroom above actual Kuramoto
energy.  Nonnegativity requires the separately visible ceiling certificate. -/
def energyReserveAlignment (ceiling : ℝ) (K : Fin n → Fin n → ℝ)
    (phase : EuclideanSpace ℝ (Fin n)) : ℝ :=
  ceiling - kuramotoEnergy K phase

/-- Coherence capital for a fixed-richness oscillator epoch. -/
def oscillatorCapital (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (phase : EuclideanSpace ℝ (Fin n)) : ℝ :=
  capital (energyReserveAlignment ceiling K phase) richness

theorem energyReserveAlignment_nonneg
    (ceiling : ℝ) (K : Fin n → Fin n → ℝ)
    (phase : EuclideanSpace ℝ (Fin n))
    (hceiling : kuramotoEnergy K phase ≤ ceiling) :
    0 ≤ energyReserveAlignment ceiling K phase := by
  unfold energyReserveAlignment
  linarith

theorem oscillatorCapital_nonneg
    (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (phase : EuclideanSpace ℝ (Fin n))
    (hceiling : kuramotoEnergy K phase ≤ ceiling) (hrichness : 0 ≤ richness) :
    0 ≤ oscillatorCapital ceiling richness K phase := by
  exact UniversalCoherence.capital_nonneg_of_factors
    (energyReserveAlignment_nonneg ceiling K phase hceiling) hrichness

/-! ## 1. Reciprocal oscillator production -/

theorem energyReserveAlignment_gradientFlow_hasDerivAt
    (ceiling : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (-(kuramotoGrad K (trajectory t))) t) :
    HasDerivAt (fun s => energyReserveAlignment ceiling K (trajectory s))
      (‖kuramotoGrad K (trajectory t)‖ ^ 2) t := by
  have henergy := gradientFlow_hasDerivAt
    (kuramoto_hasGradientAt K (trajectory t)) htrajectory
  change HasDerivAt (fun s => ceiling - kuramotoEnergy K (trajectory s))
    (‖kuramotoGrad K (trajectory t)‖ ^ 2) t
  convert (hasDerivAt_const (x := t) (c := ceiling)).sub henergy using 1
  ring

/-- Exact reciprocal capital-production identity.  This is the load-bearing continuous law, not
a renamed nonnegativity premise. -/
theorem oscillatorCapital_gradientFlow_hasDerivAt
    (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (-(kuramotoGrad K (trajectory t))) t) :
    HasDerivAt (fun s => oscillatorCapital ceiling richness K (trajectory s))
      (richness * ‖kuramotoGrad K (trajectory t)‖ ^ 2) t := by
  have halignment := energyReserveAlignment_gradientFlow_hasDerivAt
    ceiling K trajectory t htrajectory
  change HasDerivAt
    (fun s => energyReserveAlignment ceiling K (trajectory s) * richness)
    (richness * ‖kuramotoGrad K (trajectory t)‖ ^ 2) t
  convert halignment.mul_const richness using 1
  ring

theorem oscillatorCapital_gradientFlow_deriv_nonneg
    (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (-(kuramotoGrad K (trajectory t))) t)
    (hrichness : 0 ≤ richness) :
    0 ≤ deriv (fun s => oscillatorCapital ceiling richness K (trajectory s)) t := by
  rw [(oscillatorCapital_gradientFlow_hasDerivAt
    ceiling richness K trajectory t htrajectory).deriv]
  positivity

theorem oscillatorCapital_gradientFlow_deriv_pos
    (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (-(kuramotoGrad K (trajectory t))) t)
    (hrichness : 0 < richness)
    (hoffCritical : kuramotoGrad K (trajectory t) ≠ 0) :
    0 < deriv (fun s => oscillatorCapital ceiling richness K (trajectory s)) t := by
  rw [(oscillatorCapital_gradientFlow_hasDerivAt
    ceiling richness K trajectory t htrajectory).deriv]
  have hnorm : 0 < ‖kuramotoGrad K (trajectory t)‖ := norm_pos_iff.mpr hoffCritical
  positivity

/-! ## 2. Directed transport and the residual-power budget -/

/-- Available instantaneous reciprocal dissipation after paying for directed residual power. -/
def directedCapitalRate
    (gain : ℝ) (K : Fin n → Fin n → ℝ)
    (phase : EuclideanSpace ℝ (Fin n)) : ℝ :=
  (1 / 2 : ℝ) * ‖kuramotoGrad K phase‖ ^ 2 -
    gain * nonreciprocalResidualPower K phase

theorem energyReserveAlignment_gainControlled_hasDerivAt
    (ceiling gain : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (gainControlledNonreciprocalFlow gain K (trajectory t)) t) :
    HasDerivAt (fun s => energyReserveAlignment ceiling K (trajectory s))
      (directedCapitalRate gain K (trajectory t)) t := by
  have henergy := kuramotoEnergy_gainControlledNonreciprocalFlow_hasDerivAt
    gain K trajectory t htrajectory
  change HasDerivAt (fun s => ceiling - kuramotoEnergy K (trajectory s))
    (directedCapitalRate gain K (trajectory t)) t
  convert (hasDerivAt_const (x := t) (c := ceiling)).sub henergy using 1
  unfold directedCapitalRate
  ring

/-- Exact directed capital-production identity. -/
theorem oscillatorCapital_gainControlled_hasDerivAt
    (ceiling richness gain : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (gainControlledNonreciprocalFlow gain K (trajectory t)) t) :
    HasDerivAt (fun s => oscillatorCapital ceiling richness K (trajectory s))
      (richness * directedCapitalRate gain K (trajectory t)) t := by
  have halignment := energyReserveAlignment_gainControlled_hasDerivAt
    ceiling gain K trajectory t htrajectory
  change HasDerivAt
    (fun s => energyReserveAlignment ceiling K (trajectory s) * richness)
    (richness * directedCapitalRate gain K (trajectory t)) t
  convert halignment.mul_const richness using 1
  ring

theorem directedCapitalRate_nonneg_iff
    (gain : ℝ) (K : Fin n → Fin n → ℝ)
    (phase : EuclideanSpace ℝ (Fin n)) :
    0 ≤ directedCapitalRate gain K phase ↔
      gain * nonreciprocalResidualPower K phase ≤
        (1 / 2 : ℝ) * ‖kuramotoGrad K phase‖ ^ 2 := by
  unfold directedCapitalRate
  constructor <;> intro h <;> linarith

theorem oscillatorCapital_gainControlled_deriv_nonneg
    (ceiling richness gain : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (gainControlledNonreciprocalFlow gain K (trajectory t)) t)
    (hrichness : 0 ≤ richness)
    (hbudget : gain * nonreciprocalResidualPower K (trajectory t) ≤
      (1 / 2 : ℝ) * ‖kuramotoGrad K (trajectory t)‖ ^ 2) :
    0 ≤ deriv (fun s => oscillatorCapital ceiling richness K (trajectory s)) t := by
  rw [(oscillatorCapital_gainControlled_hasDerivAt
    ceiling richness gain K trajectory t htrajectory).deriv]
  exact mul_nonneg hrichness ((directedCapitalRate_nonneg_iff gain K _).2 hbudget)

theorem oscillatorCapital_gainControlled_deriv_pos
    (ceiling richness gain : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (gainControlledNonreciprocalFlow gain K (trajectory t)) t)
    (hrichness : 0 < richness)
    (hbudget : gain * nonreciprocalResidualPower K (trajectory t) <
      (1 / 2 : ℝ) * ‖kuramotoGrad K (trajectory t)‖ ^ 2) :
    0 < deriv (fun s => oscillatorCapital ceiling richness K (trajectory s)) t := by
  rw [(oscillatorCapital_gainControlled_hasDerivAt
    ceiling richness gain K trajectory t htrajectory).deriv]
  apply mul_pos hrichness
  unfold directedCapitalRate
  linarith

/-- Hostile boundary: excess directed residual power makes capital decrease when richness is
positive.  The power-budget premise in the ascent theorem is therefore mathematically necessary,
not ceremonial governance. -/
theorem oscillatorCapital_gainControlled_deriv_neg_of_excessPower
    (ceiling richness gain : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (gainControlledNonreciprocalFlow gain K (trajectory t)) t)
    (hrichness : 0 < richness)
    (hexcess : (1 / 2 : ℝ) * ‖kuramotoGrad K (trajectory t)‖ ^ 2 <
      gain * nonreciprocalResidualPower K (trajectory t)) :
    deriv (fun s => oscillatorCapital ceiling richness K (trajectory s)) t < 0 := by
  rw [(oscillatorCapital_gainControlled_hasDerivAt
    ceiling richness gain K trajectory t htrajectory).deriv]
  have hrate : directedCapitalRate gain K (trajectory t) < 0 := by
    unfold directedCapitalRate
    linarith
  exact mul_neg_of_pos_of_neg hrichness hrate

/-! ### Fixed NPD-depth specialization -/

/-- The same physical capital with the repository's explicit nested-depth richness model. -/
def nestedOscillatorCapital
    (ceiling base beta : ℝ) (depth : ℕ) (K : Fin n → Fin n → ℝ)
    (phase : EuclideanSpace ℝ (Fin n)) : ℝ :=
  oscillatorCapital ceiling
    (UniversalCoherence.nestedStructuralRichness base beta depth) K phase

theorem nestedOscillatorCapital_gainControlled_deriv_nonneg
    (ceiling base beta gain : ℝ) (depth : ℕ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (gainControlledNonreciprocalFlow gain K (trajectory t)) t)
    (hbase : 0 ≤ base) (hbeta : 0 ≤ beta)
    (hbudget : gain * nonreciprocalResidualPower K (trajectory t) ≤
      (1 / 2 : ℝ) * ‖kuramotoGrad K (trajectory t)‖ ^ 2) :
    0 ≤ deriv (fun s => nestedOscillatorCapital
      ceiling base beta depth K (trajectory s)) t := by
  exact oscillatorCapital_gainControlled_deriv_nonneg ceiling
    (UniversalCoherence.nestedStructuralRichness base beta depth) gain K trajectory t
    htrajectory (UniversalCoherence.nestedStructuralRichness_nonneg hbase hbeta) hbudget

theorem nestedStructuralRichness_pos
    {base beta : ℝ} {depth : ℕ} (hbase : 0 < base) (hbeta : 0 ≤ beta) :
    0 < UniversalCoherence.nestedStructuralRichness base beta depth := by
  unfold UniversalCoherence.nestedStructuralRichness UniversalCoherence.depthMultiplier
  have hmult : 0 < 1 + beta * (depth : ℝ) := by positivity
  exact mul_pos hbase hmult

theorem nestedOscillatorCapital_gainControlled_deriv_pos
    (ceiling base beta gain : ℝ) (depth : ℕ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) (t : ℝ)
    (htrajectory : HasDerivAt trajectory
      (gainControlledNonreciprocalFlow gain K (trajectory t)) t)
    (hbase : 0 < base) (hbeta : 0 ≤ beta)
    (hbudget : gain * nonreciprocalResidualPower K (trajectory t) <
      (1 / 2 : ℝ) * ‖kuramotoGrad K (trajectory t)‖ ^ 2) :
    0 < deriv (fun s => nestedOscillatorCapital
      ceiling base beta depth K (trajectory s)) t := by
  exact oscillatorCapital_gainControlled_deriv_pos ceiling
    (UniversalCoherence.nestedStructuralRichness base beta depth) gain K trajectory t
    htrajectory (nestedStructuralRichness_pos hbase hbeta) hbudget

/-- A whole fixed-structure epoch governed by the actual gain-controlled oscillator equation and
its explicit residual-power budget. -/
structure DirectedOscillatorCapitalLaw
    (ceiling richness gain : ℝ) (K : Fin n → Fin n → ℝ)
    (trajectory : ℝ → EuclideanSpace ℝ (Fin n)) : Prop where
  followsFlow : ∀ t, HasDerivAt trajectory
    (gainControlledNonreciprocalFlow gain K (trajectory t)) t
  richnessNonnegative : 0 ≤ richness
  energyBelowCeiling : ∀ t, kuramotoEnergy K (trajectory t) ≤ ceiling
  residualPowerWithinBudget : ∀ t,
    gain * nonreciprocalResidualPower K (trajectory t) ≤
      (1 / 2 : ℝ) * ‖kuramotoGrad K (trajectory t)‖ ^ 2

namespace DirectedOscillatorCapitalLaw

theorem capitalNonnegative
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    {trajectory : ℝ → EuclideanSpace ℝ (Fin n)}
    (law : DirectedOscillatorCapitalLaw ceiling richness gain K trajectory) (t : ℝ) :
    0 ≤ oscillatorCapital ceiling richness K (trajectory t) :=
  oscillatorCapital_nonneg ceiling richness K (trajectory t)
    (law.energyBelowCeiling t) law.richnessNonnegative

theorem capitalDifferentiable
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    {trajectory : ℝ → EuclideanSpace ℝ (Fin n)}
    (law : DirectedOscillatorCapitalLaw ceiling richness gain K trajectory) :
    Differentiable ℝ (fun t => oscillatorCapital ceiling richness K (trajectory t)) :=
  fun t => (oscillatorCapital_gainControlled_hasDerivAt
    ceiling richness gain K trajectory t (law.followsFlow t)).differentiableAt

theorem capitalDerivativeNonnegative
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    {trajectory : ℝ → EuclideanSpace ℝ (Fin n)}
    (law : DirectedOscillatorCapitalLaw ceiling richness gain K trajectory) (t : ℝ) :
    0 ≤ deriv (fun s => oscillatorCapital ceiling richness K (trajectory s)) t :=
  oscillatorCapital_gainControlled_deriv_nonneg ceiling richness gain K trajectory t
    (law.followsFlow t) law.richnessNonnegative (law.residualPowerWithinBudget t)

/-- The continuous capital-ascent theorem derived from oscillator dynamics and the explicit
directed-power budget. -/
theorem capitalMonotone
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    {trajectory : ℝ → EuclideanSpace ℝ (Fin n)}
    (law : DirectedOscillatorCapitalLaw ceiling richness gain K trajectory) :
    Monotone (fun t => oscillatorCapital ceiling richness K (trajectory t)) := by
  apply monotone_of_deriv_nonneg law.capitalDifferentiable
  exact law.capitalDerivativeNonnegative

theorem segmentCapitalLegal
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    {trajectory : ℝ → EuclideanSpace ℝ (Fin n)}
    (law : DirectedOscillatorCapitalLaw ceiling richness gain K trajectory)
    {startTime stopTime : ℝ} (htime : startTime ≤ stopTime) :
    CertifiedCoherenceGrowth.CapitalLegal
      (oscillatorCapital ceiling richness K)
      (trajectory startTime) (trajectory stopTime) :=
  law.capitalMonotone htime

theorem segmentCertifiedStep
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    {trajectory : ℝ → EuclideanSpace ℝ (Fin n)}
    (law : DirectedOscillatorCapitalLaw ceiling richness gain K trajectory)
    {startTime stopTime : ℝ} (htime : startTime ≤ stopTime) :
    CertifiedCoherenceGrowth.CertifiedStep
      (oscillatorCapital ceiling richness K)
      (trajectory startTime) (trajectory stopTime) :=
  CertifiedCoherenceGrowth.CertifiedStep.commit (law.segmentCapitalLegal htime)

end DirectedOscillatorCapitalLaw

/-! ## 3. The missing system-realization witness -/

variable {S : Type*}

/-- The central bridge from a system's declared capital channels to actual oscillator dynamics.

This record does not carry a conclusion.  It binds a system-state trajectory to a phase trajectory,
identifies the declared phase channel with the Kuramoto energy reserve, identifies the declared
richness channel with one fixed structural value for the epoch, and supplies the already-auditable
oscillator law.  `OscillatoryFullMathematicalRealization` can instantiate this interface using its
`statePhase`, `phaseIntegrity`, and nested-depth richness bindings; no such instantiation is claimed
for a runtime without a receipt. -/
structure OscillatoryCapitalProductionRealization
    (phaseAlignment structuralRichness : S → ℝ)
    (ceiling richness gain : ℝ) (K : Fin n → Fin n → ℝ) where
  stateTrajectory : ℝ → S
  phaseTrajectory : ℝ → EuclideanSpace ℝ (Fin n)
  phaseChannelBound : ∀ t,
    phaseAlignment (stateTrajectory t) =
      energyReserveAlignment ceiling K (phaseTrajectory t)
  richnessChannelBound : ∀ t,
    structuralRichness (stateTrajectory t) = richness
  oscillatorLaw : DirectedOscillatorCapitalLaw
    ceiling richness gain K phaseTrajectory

namespace OscillatoryCapitalProductionRealization

theorem declaredCapital_eq_oscillatorCapital
    {phaseAlignment structuralRichness : S → ℝ}
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    (realization : OscillatoryCapitalProductionRealization
      phaseAlignment structuralRichness ceiling richness gain K) (t : ℝ) :
    CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
        (realization.stateTrajectory t) =
      oscillatorCapital ceiling richness K (realization.phaseTrajectory t) := by
  unfold CertifiedCoherenceGrowth.stateCapital oscillatorCapital
  rw [realization.phaseChannelBound, realization.richnessChannelBound]

theorem declaredCapitalNonnegative
    {phaseAlignment structuralRichness : S → ℝ}
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    (realization : OscillatoryCapitalProductionRealization
      phaseAlignment structuralRichness ceiling richness gain K) (t : ℝ) :
    0 ≤ CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
      (realization.stateTrajectory t) := by
  rw [realization.declaredCapital_eq_oscillatorCapital]
  exact realization.oscillatorLaw.capitalNonnegative t

/-- The system-level capital-ascent theorem.  Its conclusion concerns the declared capital
channels, while its proof is the oscillator dissipation identity and residual-power budget. -/
theorem declaredCapitalMonotone
    {phaseAlignment structuralRichness : S → ℝ}
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    (realization : OscillatoryCapitalProductionRealization
      phaseAlignment structuralRichness ceiling richness gain K) :
    Monotone (fun t => CertifiedCoherenceGrowth.stateCapital
      phaseAlignment structuralRichness (realization.stateTrajectory t)) := by
  intro startTime stopTime htime
  change CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
      (realization.stateTrajectory startTime) ≤
    CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
      (realization.stateTrajectory stopTime)
  rw [realization.declaredCapital_eq_oscillatorCapital startTime,
    realization.declaredCapital_eq_oscillatorCapital stopTime]
  exact realization.oscillatorLaw.capitalMonotone htime

theorem declaredSegmentCapitalLegal
    {phaseAlignment structuralRichness : S → ℝ}
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    (realization : OscillatoryCapitalProductionRealization
      phaseAlignment structuralRichness ceiling richness gain K)
    {startTime stopTime : ℝ} (htime : startTime ≤ stopTime) :
    CertifiedCoherenceGrowth.CapitalLegal
      (CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness)
      (realization.stateTrajectory startTime)
      (realization.stateTrajectory stopTime) :=
  realization.declaredCapitalMonotone htime

theorem declaredSegmentCertifiedStep
    {phaseAlignment structuralRichness : S → ℝ}
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    (realization : OscillatoryCapitalProductionRealization
      phaseAlignment structuralRichness ceiling richness gain K)
    {startTime stopTime : ℝ} (htime : startTime ≤ stopTime) :
    CertifiedCoherenceGrowth.CertifiedStep
      (CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness)
      (realization.stateTrajectory startTime)
      (realization.stateTrajectory stopTime) :=
  CertifiedCoherenceGrowth.CertifiedStep.commit
    (realization.declaredSegmentCapitalLegal htime)

theorem declaredCapitalStrictMono
    {phaseAlignment structuralRichness : S → ℝ}
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    (realization : OscillatoryCapitalProductionRealization
      phaseAlignment structuralRichness ceiling richness gain K)
    (hrichness : 0 < richness)
    (hbudget : ∀ t,
      gain * nonreciprocalResidualPower K (realization.phaseTrajectory t) <
        (1 / 2 : ℝ) * ‖kuramotoGrad K (realization.phaseTrajectory t)‖ ^ 2) :
    StrictMono (fun t => CertifiedCoherenceGrowth.stateCapital
      phaseAlignment structuralRichness (realization.stateTrajectory t)) := by
  intro startTime stopTime htime
  change CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
      (realization.stateTrajectory startTime) <
    CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
      (realization.stateTrajectory stopTime)
  rw [realization.declaredCapital_eq_oscillatorCapital startTime,
    realization.declaredCapital_eq_oscillatorCapital stopTime]
  have hstrict : StrictMono
      (fun t => oscillatorCapital ceiling richness K (realization.phaseTrajectory t)) :=
    strictMono_of_deriv_pos fun t =>
      oscillatorCapital_gainControlled_deriv_pos
        ceiling richness gain K realization.phaseTrajectory t
        (realization.oscillatorLaw.followsFlow t) hrichness (hbudget t)
  exact hstrict htime


end OscillatoryCapitalProductionRealization

/-! ### Constructor from the joined six-layer realization -/

universe u v

namespace OscillatoryFullMathematicalRealization

variable {thermalState : Type u} [Fintype thermalState] [Nonempty thermalState]
  {Leaf candidate digest : Type v}
  [Fintype candidate] [Nonempty candidate] [LinearOrder digest]
  {T W branching contraction : ℕ}
  {aggregateResidual idealAction : candidate → ℝ}
  {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
  {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
  {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
  {referenceStrength : Fin 32 → ℝ}
  {State Address : Type*}

/-- Dynamics data needed to turn a joined static realization into a capital-production
realization.  Every remaining empirical/runtime obligation is a visible field. -/
structure CapitalProductionDynamics
    (realization : OscillatoryFullMathematicalRealization thermalState
      Leaf candidate digest T W branching contraction aggregateResidual
      idealAction nativeRank payloadDigest nativeEmission physicalEmission
      referenceStrength State Address) where
  stateTrajectory : ℝ → State
  phaseTrajectory : ℝ → EuclideanSpace ℝ
    (Fin (realization.memory.foldNPD.hierarchy.activeSize 0))
  statePhaseBound : ∀ t,
    realization.statePhase (stateTrajectory t) = phaseTrajectory t
  fixedHierarchyDepth : ∀ t,
    realization.stateDepth (stateTrajectory t) =
      realization.memory.foldNPD.hierarchy.depth
  ceiling : ℝ
  gain : ℝ
  phaseIntegrity_is_energyReserve : ∀ phase,
    realization.phaseIntegrity phase =
      energyReserveAlignment ceiling realization.core.substrate.totalCoupling phase
  followsFlow : ∀ t, HasDerivAt phaseTrajectory
    (gainControlledNonreciprocalFlow gain
      realization.core.substrate.totalCoupling (phaseTrajectory t)) t
  richnessBaseNonnegative : 0 ≤ realization.richnessBase
  richnessBetaNonnegative : 0 ≤ realization.richnessBeta
  energyBelowCeiling : ∀ t,
    kuramotoEnergy realization.core.substrate.totalCoupling (phaseTrajectory t) ≤ ceiling
  residualPowerWithinBudget : ∀ t,
    gain * nonreciprocalResidualPower realization.core.substrate.totalCoupling
        (phaseTrajectory t) ≤
      (1 / 2 : ℝ) *
        ‖kuramotoGrad realization.core.substrate.totalCoupling (phaseTrajectory t)‖ ^ 2

/-- Exact constructor closing the static-realization-to-dynamics seam. -/
def CapitalProductionDynamics.asCapitalProductionRealization
    (realization : OscillatoryFullMathematicalRealization thermalState
      Leaf candidate digest T W branching contraction aggregateResidual
      idealAction nativeRank payloadDigest nativeEmission physicalEmission
      referenceStrength State Address)
    (dynamics : CapitalProductionDynamics realization) :
    OscillatoryCapitalProductionRealization
      realization.core.capital.phaseAlignment
      realization.core.capital.structuralRichness
      dynamics.ceiling
      (UniversalCoherence.nestedStructuralRichness realization.richnessBase
        realization.richnessBeta realization.memory.foldNPD.hierarchy.depth)
      dynamics.gain realization.core.substrate.totalCoupling where
  stateTrajectory := dynamics.stateTrajectory
  phaseTrajectory := dynamics.phaseTrajectory
  phaseChannelBound t := by
    rw [realization.capitalAlignment_is_statePhase,
      dynamics.statePhaseBound, dynamics.phaseIntegrity_is_energyReserve]
  richnessChannelBound t := by
    rw [realization.capitalRichness_is_stateDepth, dynamics.fixedHierarchyDepth]
  oscillatorLaw :=
    { followsFlow := dynamics.followsFlow
      richnessNonnegative := UniversalCoherence.nestedStructuralRichness_nonneg
        dynamics.richnessBaseNonnegative dynamics.richnessBetaNonnegative
      energyBelowCeiling := dynamics.energyBelowCeiling
      residualPowerWithinBudget := dynamics.residualPowerWithinBudget }

/-- Capital monotonicity of the joined system, derived after supplying its explicit dynamics
receipt. -/
theorem CapitalProductionDynamics.declaredCapitalMonotone
    (realization : OscillatoryFullMathematicalRealization thermalState
      Leaf candidate digest T W branching contraction aggregateResidual
      idealAction nativeRank payloadDigest nativeEmission physicalEmission
      referenceStrength State Address)
    (dynamics : CapitalProductionDynamics realization) :
    Monotone (fun t => CertifiedCoherenceGrowth.stateCapital
      realization.core.capital.phaseAlignment
      realization.core.capital.structuralRichness (dynamics.stateTrajectory t)) :=
  (dynamics.asCapitalProductionRealization realization).declaredCapitalMonotone

end OscillatoryFullMathematicalRealization

/-! ## 4. Accepted increase and exact physical rollback -/

/-- Execute a proposed phase update against the oscillator-derived capital measure. -/
def executeCertifiedPhaseUpdate
    (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (before proposed : EuclideanSpace ℝ (Fin n)) :
    EuclideanSpace ℝ (Fin n) :=
  CertifiedCoherenceGrowth.legalityGate
    (oscillatorCapital ceiling richness K) before proposed

theorem executeCertifiedPhaseUpdate_eq_proposed_of_legal
    (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (before proposed : EuclideanSpace ℝ (Fin n))
    (hlegal : oscillatorCapital ceiling richness K before ≤
      oscillatorCapital ceiling richness K proposed) :
    executeCertifiedPhaseUpdate ceiling richness K before proposed = proposed := by
  simp [executeCertifiedPhaseUpdate, CertifiedCoherenceGrowth.legalityGate, hlegal]

/-- A flow-generated proposal is accepted rather than spuriously rolled back. -/
theorem executeCertifiedPhaseUpdate_accepts_lawful_segment
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    {trajectory : ℝ → EuclideanSpace ℝ (Fin n)}
    (law : DirectedOscillatorCapitalLaw ceiling richness gain K trajectory)
    {startTime stopTime : ℝ} (htime : startTime ≤ stopTime) :
    executeCertifiedPhaseUpdate ceiling richness K
      (trajectory startTime) (trajectory stopTime) = trajectory stopTime :=
  executeCertifiedPhaseUpdate_eq_proposed_of_legal _ _ _ _ _
    (law.segmentCapitalLegal htime)

theorem executeCertifiedPhaseUpdate_capitalLegal
    (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (before proposed : EuclideanSpace ℝ (Fin n)) :
    CertifiedCoherenceGrowth.CapitalLegal
      (oscillatorCapital ceiling richness K) before
      (executeCertifiedPhaseUpdate ceiling richness K before proposed) :=
  CertifiedCoherenceGrowth.legalityGate_capitalLegal _ _ _

theorem executeCertifiedPhaseUpdate_productionNonnegative
    (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (before proposed : EuclideanSpace ℝ (Fin n)) :
    0 ≤ CertifiedCoherenceGrowth.production
      (oscillatorCapital ceiling richness K) before
      (executeCertifiedPhaseUpdate ceiling richness K before proposed) :=
  CertifiedCoherenceGrowth.legalityGate_productionNonnegative _ _ _

/-- Rejected proposals restore the exact pre-step oscillator phase, not merely its capital. -/
theorem executeCertifiedPhaseUpdate_exactRollback
    (ceiling richness : ℝ) (K : Fin n → Fin n → ℝ)
    (before proposed : EuclideanSpace ℝ (Fin n))
    (hrejected : oscillatorCapital ceiling richness K proposed <
      oscillatorCapital ceiling richness K before) :
    executeCertifiedPhaseUpdate ceiling richness K before proposed = before := by
  simp [executeCertifiedPhaseUpdate, CertifiedCoherenceGrowth.legalityGate,
    not_le.mpr hrejected]

/-- Under strict budget slack at every time, a positive-richness flow is strictly productive. -/
theorem directedFlow_capitalStrictMono
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    {trajectory : ℝ → EuclideanSpace ℝ (Fin n)}
    (hflow : ∀ t, HasDerivAt trajectory
      (gainControlledNonreciprocalFlow gain K (trajectory t)) t)
    (hrichness : 0 < richness)
    (hbudget : ∀ t, gain * nonreciprocalResidualPower K (trajectory t) <
      (1 / 2 : ℝ) * ‖kuramotoGrad K (trajectory t)‖ ^ 2) :
    StrictMono (fun t => oscillatorCapital ceiling richness K (trajectory t)) := by
  apply strictMono_of_deriv_pos
  intro t
  exact oscillatorCapital_gainControlled_deriv_pos
    ceiling richness gain K trajectory t (hflow t) hrichness (hbudget t)

/-- The promised hybrid law: a genuinely productive oscillator segment is accepted and has
strictly greater capital; any capital-decreasing proposal restores the exact old phase. -/
theorem acceptedProductiveStep_and_exactRollback
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    {trajectory : ℝ → EuclideanSpace ℝ (Fin n)}
    (hflow : ∀ t, HasDerivAt trajectory
      (gainControlledNonreciprocalFlow gain K (trajectory t)) t)
    (hrichness : 0 < richness)
    (hbudget : ∀ t, gain * nonreciprocalResidualPower K (trajectory t) <
      (1 / 2 : ℝ) * ‖kuramotoGrad K (trajectory t)‖ ^ 2)
    {startTime stopTime : ℝ} (htime : startTime < stopTime)
    (badProposal : EuclideanSpace ℝ (Fin n))
    (hbad : oscillatorCapital ceiling richness K badProposal <
      oscillatorCapital ceiling richness K (trajectory stopTime)) :
    (executeCertifiedPhaseUpdate ceiling richness K
        (trajectory startTime) (trajectory stopTime) = trajectory stopTime ∧
      oscillatorCapital ceiling richness K (trajectory startTime) <
        oscillatorCapital ceiling richness K (trajectory stopTime)) ∧
      executeCertifiedPhaseUpdate ceiling richness K
        (trajectory stopTime) badProposal = trajectory stopTime := by
  have hstrict := directedFlow_capitalStrictMono (ceiling := ceiling)
    hflow hrichness hbudget htime
  constructor
  · exact ⟨executeCertifiedPhaseUpdate_eq_proposed_of_legal _ _ _ _ _ hstrict.le,
      hstrict⟩
  · exact executeCertifiedPhaseUpdate_exactRollback _ _ _ _ _ hbad

/-! ### Whole-state execution through a realization witness -/

/-- Run the same legality gate on the complete system state.  Consequently rollback is exact
equality of `S`, not merely equality of the oscillator projection or capital scalar. -/
def executeCertifiedStateUpdate
    (phaseAlignment structuralRichness : S → ℝ) (before proposed : S) : S :=
  CertifiedCoherenceGrowth.legalityGate
    (CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness)
    before proposed

theorem executeCertifiedStateUpdate_exactRollback
    (phaseAlignment structuralRichness : S → ℝ) (before proposed : S)
    (hrejected :
      CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness proposed <
        CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness before) :
    executeCertifiedStateUpdate phaseAlignment structuralRichness before proposed = before := by
  simp [executeCertifiedStateUpdate, CertifiedCoherenceGrowth.legalityGate,
    not_le.mpr hrejected]

theorem executeCertifiedStateUpdate_accepts_realizedSegment
    {phaseAlignment structuralRichness : S → ℝ}
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    (realization : OscillatoryCapitalProductionRealization
      phaseAlignment structuralRichness ceiling richness gain K)
    {startTime stopTime : ℝ} (htime : startTime ≤ stopTime) :
    executeCertifiedStateUpdate phaseAlignment structuralRichness
        (realization.stateTrajectory startTime)
        (realization.stateTrajectory stopTime) =
      realization.stateTrajectory stopTime := by
  have hlegal :
      CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
          (realization.stateTrajectory startTime) ≤
        CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
          (realization.stateTrajectory stopTime) :=
    realization.declaredSegmentCapitalLegal htime
  unfold executeCertifiedStateUpdate CertifiedCoherenceGrowth.legalityGate
  rw [if_pos hlegal]

/-- System-level form of the hybrid result: strict oscillator production makes the complete-state
proposal acceptable and strictly raises declared capital; an uncertified later proposal restores
the complete accepted state exactly. -/
theorem realizedAcceptedProductiveStep_and_exactRollback
    {phaseAlignment structuralRichness : S → ℝ}
    {ceiling richness gain : ℝ} {K : Fin n → Fin n → ℝ}
    (realization : OscillatoryCapitalProductionRealization
      phaseAlignment structuralRichness ceiling richness gain K)
    (hrichness : 0 < richness)
    (hbudget : ∀ t,
      gain * nonreciprocalResidualPower K (realization.phaseTrajectory t) <
        (1 / 2 : ℝ) * ‖kuramotoGrad K (realization.phaseTrajectory t)‖ ^ 2)
    {startTime stopTime : ℝ} (htime : startTime < stopTime)
    (badProposal : S)
    (hbad : CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
        badProposal <
      CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
        (realization.stateTrajectory stopTime)) :
    (executeCertifiedStateUpdate phaseAlignment structuralRichness
        (realization.stateTrajectory startTime)
        (realization.stateTrajectory stopTime) =
          realization.stateTrajectory stopTime ∧
      CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
          (realization.stateTrajectory startTime) <
        CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness
          (realization.stateTrajectory stopTime)) ∧
      executeCertifiedStateUpdate phaseAlignment structuralRichness
        (realization.stateTrajectory stopTime) badProposal =
          realization.stateTrajectory stopTime := by
  have hstrict := realization.declaredCapitalStrictMono hrichness hbudget htime
  constructor
  · exact ⟨executeCertifiedStateUpdate_accepts_realizedSegment realization htime.le,
      hstrict⟩
  · exact executeCertifiedStateUpdate_exactRollback _ _ _ _ hbad

/-! ## Theorem metadata -/

def node_oscillatorCapital_directed_rate : NodeMeta :=
  { decl := ``oscillatorCapital_gainControlled_hasDerivAt
    rung := 0
    kind := .proven
    root := .rooted
    title := "OSCILLATOR-DERIVED CAPITAL RATE: for energy-reserve alignment and fixed structural richness, gain-controlled directed phase flow gives C' = richness * (half gradient dissipation - gain times residual power) exactly"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md" }

def node_oscillatorCapital_system_monotone : NodeMeta :=
  { decl := ``OscillatoryCapitalProductionRealization.declaredCapitalMonotone
    rung := 0
    kind := .proven
    root := .unrooted
    title := "SYSTEM CAPITAL ASCENT FROM OSCILLATORS: a channel-binding realization plus the explicit directed residual-power budget derives monotonicity of the system's declared coherence capital"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md" }

def node_fullRealization_capital_monotone : NodeMeta :=
  { decl := ``OscillatoryFullMathematicalRealization.CapitalProductionDynamics.declaredCapitalMonotone
    rung := 0
    kind := .proven
    root := .unrooted
    imports := ["receipt: EmittedNativeScoreReceipt", "receipt: EmittedPhysicalScoreReceipt"]
    title := "JOINED REALIZATION CAPITAL LAW: an explicit dynamics receipt instantiates the six-layer OscillatoryFullMathematicalRealization as an oscillator capital-production realization and derives monotonic declared capital"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md" }

def node_oscillatorCapital_hybrid_restore : NodeMeta :=
  { decl := ``realizedAcceptedProductiveStep_and_exactRollback
    rung := 0
    kind := .proven
    root := .rooted
    title := "OSCILLATORY HYBRID LAW: strict dissipation-budget slack accepts a strictly capital-producing whole-state step; a capital-decreasing proposal restores the complete pre-step state exactly"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md" }

def node_oscillatorCapital_excess_power_control : NodeMeta :=
  { decl := ``oscillatorCapital_gainControlled_deriv_neg_of_excessPower
    rung := 0
    kind := .proven
    root := .rooted
    title := "HOSTILE POWER BOUNDARY: positive richness plus directed residual power above the reciprocal half-gradient budget forces negative coherence-capital production"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md" }

end

end OscillatoryCoherenceCapitalGrowth

end Foundation.Rung0
