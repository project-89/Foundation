/-
Rung 0 — declaration-level resting point for the finite-to-continuum oscillator chain.

This module does not add a new dynamical argument.  It gives the existing
generator, Dynkin, clocked-word, Gibbs, local-characteristic, and equilibrium
limit theorems one common set of definitions.  The central parameter record
contains primitive data only; every scientific conclusion is derived below.

The equilibrium-law limit is a one-time marginal statement.  It is kept
separate from path-law convergence.  In particular, a common finite-word
marginal does not determine a timed or cadlag path law: arbitrary extra path
coordinates are a direct counterexample.  The missing dynamic binding is
therefore named at the end rather than wrapped in a vacuous conditional.
-/
import Foundation.Rung0_Substrate.ClockedFiniteWordLaw
import Foundation.Rung0_Substrate.DyadicKuramotoLocalCharacteristics
import Foundation.Rung0_Substrate.SparseKuramotoGibbsLimitBinding

namespace Foundation.Rung0

open Foundation.Meta Filter MeasureTheory ProbabilityTheory
open scoped BigOperators NNReal Topology

namespace OscillatorContinuumRestingPoint

open FiniteMarkovThermodynamics
open FiniteNonequilibriumFreeEnergy
open FiniteNoisyOscillatorThermodynamics
open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseUniformization
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open ClockedOscillatorIncrementBound
open DyadicClockedOscillatorBinding
open ClockedFiniteWordLaw
open FiniteGridDynkinMartingale
open FiniteFourierTaylorEnvelope
open FiniteFourierGeneratorAlgebra
open SparseKuramotoGibbsLimitBinding
open DyadicKuramotoLocalCharacteristics

noncomputable section

/-! ## One primitive parameter spine -/

/-- Primitive data for one nonempty finite oscillator system and one finite
Fourier test observable.  No theorem conclusion is stored in this record. -/
structure Parameters (ObservableMode : Type*) [Fintype ObservableMode] where
  sites : ℕ
  sites_positive : 0 < sites
  mobility : ℝ
  beta : ℝ
  coupling : Fin sites → Fin sites → ℝ
  observable : FourierPolynomial (Fin sites) ObservableMode
  mobility_positive : 0 < mobility
  beta_positive : 0 < beta

namespace Parameters

variable {ObservableMode : Type*} [Fintype ObservableMode]

abbrev State (system : Parameters ObservableMode) (level : ℕ) :=
  CyclicPhaseConfiguration system.sites (dyadicResolution level)

instance stateNonempty (system : Parameters ObservableMode) (level : ℕ) :
    Nonempty (system.State level) :=
  ⟨fun _site ↦ ⟨0, dyadicResolution_positive level⟩⟩

/-- The actual coordinatewise unit-phasor embedding used for every jump,
bracket, and drift declaration below. -/
def phasor (system : Parameters ObservableMode) (level : ℕ) :
    system.State level → (Fin system.sites → ℂ) :=
  configurationPhasorEmbedding

def energy (system : Parameters ObservableMode) (level : ℕ) :
    system.State level → ℝ :=
  finiteKuramotoEnergy system.coupling
    (cyclicPhaseValue (dyadicResolution level))

/-- The actual sparse dyadic Kuramoto rates for this system. -/
noncomputable def rates (system : Parameters ObservableMode) (level : ℕ) :
    ReversibleSparseMarkovRates (system.State level) :=
  @cyclicGridSparseKuramotoRates system.sites (dyadicResolution level)
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    system.mobility system.beta system.coupling
    system.mobility_positive system.beta_positive

/-- The canonical diffusion-scaled strict clock for those exact rates. -/
noncomputable def clock (system : Parameters ObservableMode) (level : ℕ) :
    Clock (system.rates level) := by
  simpa [rates] using
    (canonicalDyadicKuramotoClock level system.mobility system.beta
      system.coupling system.mobility_positive system.beta_positive)

/-- The finite Gibbs equilibrium, used as the initial law at every level. -/
noncomputable def initial (system : Parameters ObservableMode) (level : ℕ) :
    StrictProbabilityDistribution (system.State level) :=
  gibbsEquilibrium system.beta (system.energy level)

/-- The actual uniformized kernel from the same rates and canonical clock. -/
noncomputable def kernel (system : Parameters ObservableMode) (level : ℕ) :
    ReversibleSparseMarkovKernel (system.State level) :=
  (system.clock level).kernel (system.rates level)

noncomputable def clockFrequencyNN (system : Parameters ObservableMode) (level : ℕ) : ℝ≥0 :=
  ⟨(system.clock level).frequency,
    ((system.clock level).frequency_positive (system.rates level)).le⟩

/-- Exact level-independent numerator of `frequency * mesh²`. -/
def clockConstant (system : Parameters ObservableMode) : ℝ :=
  (2 * (system.sites : ℝ) + 1) *
    dyadicKuramotoRateScale system.mobility system.beta system.coupling

/-- Explicit finite-Fourier image of the limiting generator.  Its mode type
is the concrete finite sum produced by the generator algebra. -/
def generatorImage (system : Parameters ObservableMode) :=
  finiteFourierTotalizedOperatorPolynomial system.mobility system.beta
    (kuramotoEnergyPolynomial system.coupling) system.observable

/-- The actual sparse generator applied to the same Fourier observable. -/
noncomputable def generator (system : Parameters ObservableMode) (level : ℕ)
    (configuration : system.State level) : ℝ :=
  dyadicSparseRateGenerator system.sites level system.mobility system.beta
    system.coupling system.mobility_positive system.beta_positive
    (system.observable.toPeriodicCoordinateFunction 4) configuration

/-- Exact Gibbs-initialized compensated finite word for the canonical clock. -/
noncomputable def compensated (system : Parameters ObservableMode) (level : ℕ)
    {steps : ℕ} (path : FinitePath (system.State level) steps) : ℝ :=
  dyadicPeriodicGridCompensated system.sites level system.mobility system.beta
    system.coupling system.mobility_positive system.beta_positive
    (system.clock level) (system.observable.toPeriodicCoordinateFunction 4) path

/-- The one joint PMF on Poisson counts and conditional Markov words. -/
noncomputable def wordPMF (system : Parameters ObservableMode) (level : ℕ)
    (duration : ℝ≥0) : PMF (ClockedFiniteWord (system.State level)) :=
  clockedFiniteWordPMF (system.clockFrequencyNN level) duration
    (system.initial level) (system.kernel level)

/-- Expected squared phasor jump variation under `wordPMF`. -/
noncomputable def wordExpectedSquaredJumpVariation
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) : ℝ :=
  letI : Nonempty (Fin system.sites) :=
    Fin.pos_iff_nonempty.mp system.sites_positive
  ClockedFiniteWordLaw.expectedSquaredJumpVariation
      (system.clockFrequencyNN level) duration (system.initial level)
      (system.kernel level) (system.phasor level)

/-! ## Derived declarations on that one spine -/

/-- The actual sparse generator converges configuration-uniformly to the
explicit finite-Fourier image carried by `system.observable`. -/
theorem generator_converges_uniformly_to_finiteFourierImage
    (system : Parameters ObservableMode) {epsilon : ℝ} (hepsilon : 0 < epsilon) :
    ∀ᶠ level in atTop,
      ∀ configuration : system.State level,
        |system.generator level configuration -
          system.generatorImage (embedCyclicConfiguration configuration)| < epsilon := by
  simpa [generator, generatorImage] using
    (actualDyadicSparseKuramotoGenerator_converges_to_finiteFourierImage
      system.mobility system.beta system.coupling system.mobility_positive
      system.beta_positive system.observable hepsilon)

/-- Exact finite-prefix Dynkin identity under the same finite Gibbs initial
law, actual canonical kernel, and Fourier observable. -/
theorem gibbsCanonicalClock_prefixDynkin
    (system : Parameters ObservableMode) (level : ℕ) {steps : ℕ}
    (path : FinitePath (system.State level) steps) :
    (∑ next,
      SparseOscillatorFluctuationTheorem.pathProbability
          (system.initial level) (system.kernel level) (snocPath path next) *
        system.compensated level (snocPath path next)) =
      SparseOscillatorFluctuationTheorem.pathProbability
          (system.initial level) (system.kernel level) path *
        system.compensated level path := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  simpa [initial, energy, kernel, clock, rates, compensated] using
    (dyadicPeriodicGrid_prefixDynkin system.sites level system.mobility system.beta
      system.coupling system.mobility_positive system.beta_positive
      (canonicalDyadicKuramotoClock level system.mobility system.beta system.coupling
        system.mobility_positive system.beta_positive)
      (gibbsEquilibrium system.beta
        (finiteKuramotoEnergy system.coupling
          (cyclicPhaseValue (dyadicResolution level))))
      (system.observable.toPeriodicCoordinateFunction 4) path)

/-- The count marginal of the common word PMF is exactly its genuine Poisson
clock law. -/
theorem wordPMF_count_marginal
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    (system.wordPMF level duration).map ClockedFiniteWordLaw.count =
      poissonClockCountPMF (system.clockFrequencyNN level) duration := by
  simpa [wordPMF] using
    (clockedFiniteWordPMF_map_count (system.clockFrequencyNN level) duration
      (system.initial level) (system.kernel level))

/-- The QV expectation is computed from the preceding common PMF and has the
exact level-independent canonical-clock constant. -/
theorem wordExpectedSquaredJumpVariation_le_clockConstant
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    system.wordExpectedSquaredJumpVariation level duration ≤
      duration * system.clockConstant := by
  letI : Nonempty (Fin system.sites) :=
    Fin.pos_iff_nonempty.mp system.sites_positive
  have hvariation := ClockedFiniteWordLaw.expectedSquaredJumpVariation_le
    (system.rates level) (system.clock level) duration (system.initial level)
    (system.phasor level) (dyadicPhaseMesh level)
    (dyadicPhaseMesh_positive level)
    (fun configuration next hpositive ↦ by
      simpa [rates, phasor] using
        (dyadicCyclicGridSparseKuramoto_positiveRate_jump_le
          level system.mobility system.beta system.coupling
          system.mobility_positive system.beta_positive hpositive))
  have hclock := canonicalDyadicKuramotoClock_frequency_mul_mesh_sq
    (sites := system.sites) level system.mobility system.beta system.coupling
    system.mobility_positive system.beta_positive
  calc
    system.wordExpectedSquaredJumpVariation level duration ≤
        (system.clock level).frequency * duration * dyadicPhaseMesh level ^ 2 := by
      simpa [wordExpectedSquaredJumpVariation, clockFrequencyNN, kernel] using hvariation
    _ = duration *
        ((system.clock level).frequency * dyadicPhaseMesh level ^ 2) := by ring
    _ = duration * system.clockConstant := by
      rw [show (system.clock level).frequency * dyadicPhaseMesh level ^ 2 =
          system.clockConstant by
        simpa [clock, rates, clockConstant] using hclock]

/-- The actual rates nominate exactly `system.initial level` as a detailed-
balance Gibbs equilibrium. -/
theorem rates_nominate_initial
    (system : Parameters ObservableMode) (level : ℕ) :
    (system.rates level).DetailedBalance (system.initial level) := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  change IsSparseKuramotoGibbsEquilibrium system.mobility system.beta
    system.coupling system.mobility_positive system.beta_positive
  exact sparseKuramotoRates_nominate_finiteKuramotoGibbsEquilibrium
    system.mobility system.beta system.coupling
    system.mobility_positive system.beta_positive

/-- The pushed one-time equilibrium laws converge to the Haar-reference torus
Gibbs law.  This is not a dynamic path-law limit. -/
theorem pushedEquilibriumLaw_tendsto_torusHaarGibbs
    (system : Parameters ObservableMode) :
    Tendsto (fun level ↦
        @pushedFiniteKuramotoGibbsLaw system.sites (dyadicResolution level)
          ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
          system.beta system.coupling)
      atTop
      (𝓝 (torusHaarKuramotoGibbsLaw system.sites system.beta system.coupling)) :=
  dyadicPhysicalSparseKuramotoGibbsLaw_tendsto system.sites system.beta
    system.beta_positive system.coupling

/-- Local statewise phasor bracket-density bound for the same actual rates. -/
theorem statewise_phasorBracket_le
    (system : Parameters ObservableMode) (level : ℕ)
    (configuration : system.State level) :
    rateSquaredIncrement (system.rates level) (system.phasor level) configuration ≤
      2 * (system.sites : ℝ) *
        dyadicKuramotoRateScale system.mobility system.beta system.coupling := by
  simpa [rates, phasor] using
    (dyadicPhasorRateSquaredIncrement_le level system.mobility system.beta
      system.coupling system.mobility_positive system.beta_positive configuration)

/-- Uniform all-level statewise drift bound for the same actual phasor
embedding and rates. -/
theorem exists_uniform_statewise_phasorDrift_bound
    (system : Parameters ObservableMode) :
    ∃ bound : ℝ, 0 ≤ bound ∧
      ∀ level (configuration : system.State level),
        ‖rateDrift (system.rates level) (system.phasor level) configuration‖ ≤ bound := by
  simpa [rates, phasor] using
    (exists_uniform_dyadicPhasorRateDrift_bound system.mobility system.beta
      system.coupling system.mobility_positive system.beta_positive)

end Parameters

/-! ## Concrete non-vacuity witness -/

/-- A one-site positive-temperature system with zero coupling and the zero
Fourier observable.  This witnesses that the primitive parameter spine is
inhabited without storing any theorem conclusion in it. -/
def unitParameters : Parameters Unit where
  sites := 1
  sites_positive := by norm_num
  mobility := 1
  beta := 1
  coupling := fun _ _ ↦ 0
  observable :=
    { coefficient := fun _ ↦ 0
      frequency := fun _ _ ↦ 0
      phaseShift := fun _ ↦ 0 }
  mobility_positive := by norm_num
  beta_positive := by norm_num

/-! ## Explicit zero-site equilibrium boundary -/

/-- The excluded zero-site system is a one-point boundary: its pushed finite
equilibrium already equals its Haar-reference equilibrium at every resolution. -/
theorem zeroSite_equilibrium_boundary
    (resolution : ℕ) [NeZero resolution] (beta : ℝ)
    (coupling : Fin 0 → Fin 0 → ℝ) :
    pushedFiniteKuramotoGibbsLaw 0 resolution beta coupling =
      torusHaarKuramotoGibbsLaw 0 beta coupling :=
  zeroSite_pushedFiniteKuramotoGibbsLaw_eq_torusHaarKuramotoGibbsLaw
    resolution beta coupling

/-! ## Coherent derived bundle -/

structure TheoremBundle
    {ObservableMode : Type*} [Fintype ObservableMode]
    (system : Parameters ObservableMode) : Prop where
  generator_convergence : ∀ epsilon > 0,
    ∀ᶠ level in atTop, ∀ configuration : system.State level,
      |system.generator level configuration -
        system.generatorImage (embedCyclicConfiguration configuration)| < epsilon
  prefix_dynkin : ∀ level steps (path : FinitePath (system.State level) steps),
    (∑ next,
      SparseOscillatorFluctuationTheorem.pathProbability
          (system.initial level) (system.kernel level) (snocPath path next) *
        system.compensated level (snocPath path next)) =
      SparseOscillatorFluctuationTheorem.pathProbability
          (system.initial level) (system.kernel level) path *
        system.compensated level path
  count_marginal : ∀ level duration,
    (system.wordPMF level duration).map ClockedFiniteWordLaw.count =
      poissonClockCountPMF (system.clockFrequencyNN level) duration
  word_qv : ∀ level duration,
    system.wordExpectedSquaredJumpVariation level duration ≤
      duration * system.clockConstant
  detailed_balance : ∀ level,
    (system.rates level).DetailedBalance (system.initial level)
  equilibrium_limit :
    Tendsto (fun level ↦
        @pushedFiniteKuramotoGibbsLaw system.sites (dyadicResolution level)
          ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
          system.beta system.coupling)
      atTop
      (𝓝 (torusHaarKuramotoGibbsLaw system.sites system.beta system.coupling))
  bracket : ∀ level (configuration : system.State level),
    rateSquaredIncrement (system.rates level) (system.phasor level) configuration ≤
      2 * (system.sites : ℝ) *
        dyadicKuramotoRateScale system.mobility system.beta system.coupling
  drift : ∃ bound : ℝ, 0 ≤ bound ∧
    ∀ level (configuration : system.State level),
      ‖rateDrift (system.rates level) (system.phasor level) configuration‖ ≤ bound

/-- Assemble all declaration-level results from definitions of one shared
system. -/
theorem restingPointBundle
    {ObservableMode : Type*} [Fintype ObservableMode]
    (system : Parameters ObservableMode) : TheoremBundle system where
  generator_convergence := fun _epsilon hepsilon ↦
    system.generator_converges_uniformly_to_finiteFourierImage hepsilon
  prefix_dynkin := fun level _steps path ↦ system.gibbsCanonicalClock_prefixDynkin level path
  count_marginal := fun level duration ↦ system.wordPMF_count_marginal level duration
  word_qv := fun level duration ↦
    system.wordExpectedSquaredJumpVariation_le_clockConstant level duration
  detailed_balance := system.rates_nominate_initial
  equilibrium_limit := system.pushedEquilibriumLaw_tendsto_torusHaarGibbs
  bracket := system.statewise_phasorBracket_le
  drift := system.exists_uniform_statewise_phasorDrift_bound

/-- The declaration-level resting point is inhabited by explicit primitive
data, rather than only conditionally available. -/
theorem exists_restingPointBundle :
    ∃ system : Parameters Unit, TheoremBundle system :=
  ⟨unitParameters, restingPointBundle unitParameters⟩

def node_oscillatorContinuumRestingPoint : NodeMeta :=
  { decl := ``restingPointBundle
    rung := 0
    kind := .proven
    root := .unrooted
    title := "OSCILLATOR CONTINUUM RESTING POINT: one nonempty positive-temperature finite-Fourier Kuramoto system definitionally binds actual sparse rates, canonical clocks, Gibbs initials, generator/Dynkin laws, a common Poisson finite-word PMF, exact clock-scaled QV, Gibbs/Haar equilibrium limits, and local bracket/drift bounds"
    paper := "Declaration-level composition only; equilibrium marginal convergence remains separate from future path-law convergence" }

def oscillatorContinuumRestingPointScope : String :=
  "one shared nonempty finite Kuramoto system; mobility>0; beta>0; finite Fourier observable; actual cyclicGridSparseKuramotoRates; canonicalDyadicKuramotoClock; finite Gibbs initial distribution; phasor embedding; uniform generator convergence to explicit finite-Fourier image; exact finite-prefix Dynkin identity; one Poisson clocked-word PMF and exact level-independent QV constant; actual Gibbs nomination and pushed Haar-Gibbs equilibrium convergence; statewise bracket and uniform drift bounds; zero-site equilibrium boundary explicit; no dynamic path convergence: a future non-vacuous binding must prove equality to an actual timed/cadlag dyadic law, evaluation and Gibbs initial-marginal identities, and the Fourier martingale-problem identity before tightness, cluster identification, and uniqueness can be applied"

end


end OscillatorContinuumRestingPoint

end Foundation.Rung0
