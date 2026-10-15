import Foundation.Rung0_Substrate.PeriodicPhaseGridRemainder
import Foundation.Rung0_Substrate.SparseOscillatorFluctuationTheorem

/-!
# Honest thermodynamic transfer through the phase-grid limit

The finite cyclic Kuramoto grids already have exact Gibbs detailed balance, stationarity,
nonnegative entropy production, the finite H-theorem, and the nonequilibrium-free-energy
identity.  This module records those facts in a scalar ledger and proves that they survive any
continuum limit in which the corresponding scalar observables actually converge.

The limit hypotheses are load-bearing.  Generator consistency alone does not supply convergence
of invariant measures, entropy production, relative entropy, path measures, or their uniform
integrability.  Consequently no theorem below asserts a Fokker--Planck equation, a diffusion path
law, interchange of time derivative and limit, or convergence of Gibbs measures without an
explicit convergence receipt.

There is also a necessary reference-measure boundary.  On an `N`-oscillator grid with `q` phases,
the raw counting partition generally carries a `q^N` cell-count factor; a Haar/Riemann limit uses
the corresponding cell-volume normalization (equivalently `q^{-N}` when Haar probability is the
chosen convention).  Raw discrete Shannon entropy likewise carries an `N * log q` cell offset.
Moreover, a finite atomic grid law is singular with respect to continuous Haar measure, so its
measure-theoretic `KL(grid || Haar)` is infinite.  For this reason the ledger transfers a
free-energy *gap*, not a raw partition function or raw Shannon entropy, and convergence of its KL
scalar must be supplied through compatible cell-mass discretizations, a common dominating
reference, or an explicitly renormalized observable.  Naive atomic-to-Haar KL convergence is not
one of the premises and cannot be inferred.

The dyadic specialization is concrete: its finite ledgers are built from
`cyclicGridSparseKuramotoRates` on resolution `4 * 2^level`, so their thermodynamic laws are
derived from Foundation's sparse finite-state theorems rather than entered as assumptions.
-/

namespace Foundation.Rung0

open Foundation.Meta
open Filter Set
open scoped Topology BigOperators

namespace ContinuumThermodynamicLimitTransfer

open FiniteMarkovThermodynamics
open FiniteNonequilibriumFreeEnergy
open FiniteNoisyOscillatorThermodynamics
open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open PeriodicPhaseGridRemainder

noncomputable section

/-! ## Scalar thermodynamic ledgers -/

/-- The scalar observables whose limits can be discussed without identifying varying finite state
spaces.  `stationarityResidual` is the sum of absolute master-equation velocities at equilibrium;
its vanishing is exact finite stationarity. -/
structure ThermodynamicScalars where
  freeEnergyGap : ℝ
  negentropy : ℝ
  entropyProduction : ℝ
  entropyVelocity : ℝ
  stationarityResidual : ℝ
  equilibriumEntropyProduction : ℝ

/-- A common additive cell counterterm cancels from a free-energy gap.  This is why the gap is the
stable scalar to transfer even when raw discrete free energies contain a mesh-dependent counting
offset. -/
theorem commonFreeEnergyCounterterm_cancels (free equilibrium counterterm : ℝ) :
    (free + counterterm) - (equilibrium + counterterm) = free - equilibrium := by
  ring

/-- A finite thermodynamic receipt.  The laws are proof fields here, but the dyadic constructor
below fills them from the existing finite Gibbs and sparse Markov theorems. -/
structure FiniteThermodynamicLedger (beta : ℝ) extends ThermodynamicScalars where
  freeEnergy_identity : freeEnergyGap = (1 / beta) * negentropy
  freeEnergyGap_nonnegative : 0 ≤ freeEnergyGap
  negentropy_nonnegative : 0 ≤ negentropy
  entropyProduction_nonnegative : 0 ≤ entropyProduction
  hTheorem_identity : entropyVelocity = -entropyProduction
  stationarityResidual_zero : stationarityResidual = 0
  equilibriumEntropyProduction_zero : equilibriumEntropyProduction = 0

/-- The continuum scalar law inherited from convergent finite ledgers.  It deliberately says
nothing about a continuum density, PDE, stochastic process, or derivative in physical time. -/
structure ContinuumThermodynamicLaw (beta : ℝ) (values : ThermodynamicScalars) : Prop where
  freeEnergy_identity : values.freeEnergyGap = (1 / beta) * values.negentropy
  freeEnergyGap_nonnegative : 0 ≤ values.freeEnergyGap
  negentropy_nonnegative : 0 ≤ values.negentropy
  entropyProduction_nonnegative : 0 ≤ values.entropyProduction
  hTheorem_identity : values.entropyVelocity = -values.entropyProduction
  stationarityResidual_zero : values.stationarityResidual = 0
  equilibriumEntropyProduction_zero : values.equilibriumEntropyProduction = 0

/-- Explicit convergence receipt for all scalar entries of a finite thermodynamic ledger. -/
structure ThermodynamicScalarLimits {α : Type*} (l : Filter α) (beta : ℝ)
    (ledger : α → FiniteThermodynamicLedger beta) where
  values : ThermodynamicScalars
  freeEnergyGap_tendsto :
    Tendsto (fun a ↦ (ledger a).freeEnergyGap) l (𝓝 values.freeEnergyGap)
  negentropy_tendsto : Tendsto (fun a ↦ (ledger a).negentropy) l (𝓝 values.negentropy)
  entropyProduction_tendsto :
    Tendsto (fun a ↦ (ledger a).entropyProduction) l (𝓝 values.entropyProduction)
  entropyVelocity_tendsto :
    Tendsto (fun a ↦ (ledger a).entropyVelocity) l (𝓝 values.entropyVelocity)
  stationarityResidual_tendsto :
    Tendsto (fun a ↦ (ledger a).stationarityResidual) l
      (𝓝 values.stationarityResidual)
  equilibriumEntropyProduction_tendsto :
    Tendsto (fun a ↦ (ledger a).equilibriumEntropyProduction) l
      (𝓝 values.equilibriumEntropyProduction)

/-- Closedness of the finite thermodynamic laws under scalar convergence.  Equalities pass by
uniqueness of limits; inequalities pass through the closed order on `ℝ`. -/
theorem ThermodynamicScalarLimits.continuumLaw {α : Type*} {l : Filter α} [NeBot l]
    {beta : ℝ} {ledger : α → FiniteThermodynamicLedger beta}
    (limits : ThermodynamicScalarLimits l beta ledger) :
    ContinuumThermodynamicLaw beta limits.values := by
  have hfreeModel : Tendsto (fun a ↦ (1 / beta) * (ledger a).negentropy) l
      (𝓝 ((1 / beta) * limits.values.negentropy)) :=
    limits.negentropy_tendsto.const_mul (1 / beta)
  have hfree : limits.values.freeEnergyGap = (1 / beta) * limits.values.negentropy := by
    apply tendsto_nhds_unique limits.freeEnergyGap_tendsto
    apply hfreeModel.congr'
    filter_upwards [] with a
    exact (ledger a).freeEnergy_identity.symm
  have hvelocityModel : Tendsto (fun a ↦ -(ledger a).entropyProduction) l
      (𝓝 (-limits.values.entropyProduction)) := limits.entropyProduction_tendsto.neg
  have hvelocity : limits.values.entropyVelocity = -limits.values.entropyProduction := by
    apply tendsto_nhds_unique limits.entropyVelocity_tendsto
    apply hvelocityModel.congr'
    filter_upwards [] with a
    exact (ledger a).hTheorem_identity.symm
  have hstationary : limits.values.stationarityResidual = 0 := by
    apply tendsto_nhds_unique limits.stationarityResidual_tendsto
    apply tendsto_const_nhds.congr'
    filter_upwards [] with a
    exact (ledger a).stationarityResidual_zero.symm
  have hequilibriumProduction : limits.values.equilibriumEntropyProduction = 0 := by
    apply tendsto_nhds_unique limits.equilibriumEntropyProduction_tendsto
    apply tendsto_const_nhds.congr'
    filter_upwards [] with a
    exact (ledger a).equilibriumEntropyProduction_zero.symm
  exact
    { freeEnergy_identity := hfree
      freeEnergyGap_nonnegative :=
        ge_of_tendsto limits.freeEnergyGap_tendsto
          (Eventually.of_forall fun a ↦ (ledger a).freeEnergyGap_nonnegative)
      negentropy_nonnegative :=
        ge_of_tendsto limits.negentropy_tendsto
          (Eventually.of_forall fun a ↦ (ledger a).negentropy_nonnegative)
      entropyProduction_nonnegative :=
        ge_of_tendsto limits.entropyProduction_tendsto
          (Eventually.of_forall fun a ↦ (ledger a).entropyProduction_nonnegative)
      hTheorem_identity := hvelocity
      stationarityResidual_zero := hstationary
      equilibriumEntropyProduction_zero := hequilibriumProduction }

/-! ## Concrete finite sparse Gibbs snapshots -/

/-- A finite Gibbs system with reciprocal sparse rates and a nominated nonequilibrium state. -/
structure SparseFiniteGibbsSnapshot (State : Type*) [Fintype State] [Nonempty State]
    [DecidableEq State] (beta : ℝ) where
  energy : State → ℝ
  rates : ReversibleSparseMarkovRates State
  distribution : StrictProbabilityDistribution State
  detailedBalance : rates.DetailedBalance (gibbsEquilibrium beta energy)

namespace SparseFiniteGibbsSnapshot

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
  {beta : ℝ}

def stationarityResidual (snapshot : SparseFiniteGibbsSnapshot State beta) : ℝ :=
  ∑ x, |snapshot.rates.probabilityVelocity
    (gibbsEquilibrium beta snapshot.energy) x|

def scalars (snapshot : SparseFiniteGibbsSnapshot State beta) : ThermodynamicScalars where
  freeEnergyGap := nonequilibriumFreeEnergy beta snapshot.energy snapshot.distribution -
    equilibriumFreeEnergy beta snapshot.energy
  negentropy := thermodynamicNegentropy beta snapshot.energy snapshot.distribution
  entropyProduction := snapshot.rates.entropyProduction snapshot.distribution
  entropyVelocity := snapshot.rates.relativeEntropyVelocity snapshot.distribution
    (gibbsEquilibrium beta snapshot.energy)
  stationarityResidual := snapshot.stationarityResidual
  equilibriumEntropyProduction := snapshot.rates.entropyProduction
    (gibbsEquilibrium beta snapshot.energy)

theorem stationarityResidual_eq_zero (snapshot : SparseFiniteGibbsSnapshot State beta) :
    snapshot.stationarityResidual = 0 := by
  unfold stationarityResidual
  apply Finset.sum_eq_zero
  intro x _
  rw [snapshot.rates.stationary_of_detailedBalance
    (gibbsEquilibrium beta snapshot.energy) snapshot.detailedBalance x, abs_zero]

/-- Every concrete sparse Gibbs snapshot produces the complete finite ledger from existing
Foundation theorems. -/
def ledger (snapshot : SparseFiniteGibbsSnapshot State beta) (hbeta : 0 < beta) :
    FiniteThermodynamicLedger beta where
  toThermodynamicScalars := snapshot.scalars
  freeEnergy_identity := freeEnergy_sub_equilibrium_eq_relativeEntropy
    beta (ne_of_gt hbeta) snapshot.energy snapshot.distribution
  freeEnergyGap_nonnegative := by
    exact sub_nonneg.mpr
      (equilibriumFreeEnergy_le beta hbeta snapshot.energy snapshot.distribution)
  negentropy_nonnegative :=
    thermodynamicNegentropy_nonnegative beta snapshot.energy snapshot.distribution
  entropyProduction_nonnegative := snapshot.rates.entropyProduction_nonnegative
    snapshot.distribution
  hTheorem_identity := snapshot.rates.relativeEntropyVelocity_eq_neg_entropyProduction
    snapshot.distribution (gibbsEquilibrium beta snapshot.energy) snapshot.detailedBalance
  stationarityResidual_zero := snapshot.stationarityResidual_eq_zero
  equilibriumEntropyProduction_zero :=
    snapshot.rates.entropyProduction_eq_zero_of_detailedBalance
      (gibbsEquilibrium beta snapshot.energy) snapshot.detailedBalance

end SparseFiniteGibbsSnapshot

/-! ## The actual dyadic sparse Kuramoto family -/

theorem dyadicResolution_ne_zero (level : ℕ) : dyadicResolution level ≠ 0 :=
  Nat.ne_of_gt (dyadicResolution_positive level)

instance dyadicResolution_neZero (level : ℕ) : NeZero (dyadicResolution level) :=
  ⟨dyadicResolution_ne_zero level⟩

/-- The exact sparse Gibbs snapshot at dyadic phase resolution `4 * 2^level`. -/
def dyadicSparseKuramotoSnapshot (sites level : ℕ) (mobility beta : ℝ)
    (K : Fin sites → Fin sites → ℝ) (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (distribution : StrictProbabilityDistribution
      (CyclicPhaseConfiguration sites (dyadicResolution level))) :
    SparseFiniteGibbsSnapshot
      (CyclicPhaseConfiguration sites (dyadicResolution level)) beta := by
  letI : NeZero (dyadicResolution level) := ⟨dyadicResolution_ne_zero level⟩
  exact
    { energy := finiteKuramotoEnergy K (cyclicPhaseValue (dyadicResolution level))
      rates := cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta
      distribution := distribution
      detailedBalance := cyclicGridSparseKuramoto_gibbsDetailedBalance
        mobility beta K hmobility hbeta }

/-- The derived finite thermodynamic ledger on each actual dyadic sparse Kuramoto grid. -/
def dyadicSparseKuramotoLedger (sites : ℕ) (mobility beta : ℝ)
    (K : Fin sites → Fin sites → ℝ) (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (distribution : ∀ level, StrictProbabilityDistribution
      (CyclicPhaseConfiguration sites (dyadicResolution level)))
    (level : ℕ) : FiniteThermodynamicLedger beta :=
  (dyadicSparseKuramotoSnapshot sites level mobility beta K hmobility hbeta
    (distribution level)).ledger hbeta

/-- Continuum inheritance for the actual dyadic sparse Kuramoto ledgers.  The analytic premise
not supplied by the finite theory is the explicit convergence receipt for the six scalar
observables.  In particular, its negentropy receipt must use compatible cell masses/common
reference densities; it is not the infinite KL of an atomic grid measure against Haar measure. -/
theorem dyadicSparseKuramoto_continuumLaw
    (sites : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (distribution : ∀ level, StrictProbabilityDistribution
      (CyclicPhaseConfiguration sites (dyadicResolution level)))
    (limits : ThermodynamicScalarLimits atTop beta
      (dyadicSparseKuramotoLedger sites mobility beta K hmobility hbeta distribution)) :
    ContinuumThermodynamicLaw beta limits.values :=
  limits.continuumLaw

/-! ## Sampled detailed balance and fluctuation identities -/

/-- Forward equilibrium activity on a sampled ordered edge of the actual dyadic sparse grid. -/
def dyadicForwardEquilibriumActivity
    (sites : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (x y : ∀ level, CyclicPhaseConfiguration sites (dyadicResolution level))
    (level : ℕ) : ℝ :=
  let energy := finiteKuramotoEnergy K (cyclicPhaseValue (dyadicResolution level))
  let rates := cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta
  (gibbsEquilibrium beta energy).probability (x level) * rates.rate (x level) (y level)

/-- Reverse equilibrium activity for the same sampled dyadic edge. -/
def dyadicReverseEquilibriumActivity
    (sites : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (x y : ∀ level, CyclicPhaseConfiguration sites (dyadicResolution level))
    (level : ℕ) : ℝ :=
  let energy := finiteKuramotoEnergy K (cyclicPhaseValue (dyadicResolution level))
  let rates := cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta
  (gibbsEquilibrium beta energy).probability (y level) * rates.rate (y level) (x level)

theorem dyadicEquilibriumActivities_eq
    (sites : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (x y : ∀ level, CyclicPhaseConfiguration sites (dyadicResolution level))
    (level : ℕ) :
    dyadicForwardEquilibriumActivity sites mobility beta K hmobility hbeta x y level =
      dyadicReverseEquilibriumActivity sites mobility beta K hmobility hbeta x y level := by
  exact cyclicGridSparseKuramoto_gibbsDetailedBalance mobility beta K hmobility hbeta
    (x level) (y level)

/-- Detailed balance survives on any sampled pair of states whose two activity observables have
limits.  This is an observable statement; it does not manufacture a continuum transition kernel. -/
theorem sampledDetailedBalance_limit {α : Type*} {l : Filter α} [NeBot l]
    (forwardActivity reverseActivity : α → ℝ) (forwardLimit reverseLimit : ℝ)
    (hbalance : ∀ a, forwardActivity a = reverseActivity a)
    (hforward : Tendsto forwardActivity l (𝓝 forwardLimit))
    (hreverse : Tendsto reverseActivity l (𝓝 reverseLimit)) :
    forwardLimit = reverseLimit := by
  apply tendsto_nhds_unique hforward
  apply hreverse.congr'
  filter_upwards [] with a
  exact (hbalance a).symm

/-- Concrete sampled detailed balance on the dyadic sparse Kuramoto grids survives whenever both
sampled equilibrium activities converge. -/
theorem dyadicSampledDetailedBalance_limit
    (sites : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (x y : ∀ level, CyclicPhaseConfiguration sites (dyadicResolution level))
    (forwardLimit reverseLimit : ℝ)
    (hforward : Tendsto
      (dyadicForwardEquilibriumActivity sites mobility beta K hmobility hbeta x y)
      atTop (𝓝 forwardLimit))
    (hreverse : Tendsto
      (dyadicReverseEquilibriumActivity sites mobility beta K hmobility hbeta x y)
      atTop (𝓝 reverseLimit)) :
    forwardLimit = reverseLimit :=
  sampledDetailedBalance_limit _ _ forwardLimit reverseLimit
    (dyadicEquilibriumActivities_eq sites mobility beta K hmobility hbeta x y)
    hforward hreverse

/-- Scalar stationarity transfer: exact zero finite residual plus convergence forces zero
continuum residual. -/
theorem exactZero_limit {α : Type*} {l : Filter α} [NeBot l]
    (observable : α → ℝ) (limit : ℝ) (hzero : ∀ a, observable a = 0)
    (hlimit : Tendsto observable l (𝓝 limit)) : limit = 0 := by
  apply tendsto_nhds_unique hlimit
  apply tendsto_const_nhds.congr'
  filter_upwards [] with a
  exact (hzero a).symm

/-- An exact finite integral fluctuation identity passes to a continuum scalar moment whenever
that moment is known to converge. -/
theorem integralFluctuation_limit_eq_one {α : Type*} {l : Filter α} [NeBot l]
    (finiteMoment : α → ℝ) (limitMoment : ℝ)
    (hfinite : ∀ a, finiteMoment a = 1)
    (hlimit : Tendsto finiteMoment l (𝓝 limitMoment)) :
    limitMoment = 1 := by
  apply tendsto_nhds_unique hlimit
  apply tendsto_const_nhds.congr'
  filter_upwards [] with a
  exact (hfinite a).symm

/-- Concrete finite path ensembles supply the `= 1` premise of the preceding transfer theorem
from Foundation's integral fluctuation theorem. -/
theorem finitePathFluctuationMoment_eq_one {Path : Type*} [Fintype Path]
    (reverse : Path ≃ Path)
    (forward backward : StrictProbabilityDistribution Path) :
    (∑ path, forward.probability path *
      Real.exp (-pathEntropyProduction reverse forward backward path)) = 1 :=
  integral_fluctuation_theorem reverse forward backward

/-- Direct indexed transfer of Foundation's finite integral fluctuation theorem.  State spaces and
time-reversal maps may vary with the approximation index. -/
theorem finitePathFluctuationMoments_limit_eq_one
    {α : Type*} {l : Filter α} [NeBot l]
    (Path : α → Type*) [∀ a, Fintype (Path a)]
    (reverse : ∀ a, Path a ≃ Path a)
    (forward backward : ∀ a, StrictProbabilityDistribution (Path a))
    (limitMoment : ℝ)
    (hlimit : Tendsto (fun a ↦
      ∑ path, (forward a).probability path *
        Real.exp (-pathEntropyProduction (reverse a) (forward a) (backward a) path))
      l (𝓝 limitMoment)) :
    limitMoment = 1 := by
  apply integralFluctuation_limit_eq_one (l := l) (fun a ↦
    ∑ path, (forward a).probability path *
      Real.exp (-pathEntropyProduction (reverse a) (forward a) (backward a) path)) limitMoment
  · intro a
    exact finitePathFluctuationMoment_eq_one (reverse a) (forward a) (backward a)
  · exact hlimit

/-! ## Joining the analytic and thermodynamic receipts -/

/-- Along the same dyadic refinement index, the four local generator errors of an explicitly
supplied periodic scalar lift vanish and the actual sparse-Kuramoto thermodynamic ledgers inherit
the continuum scalar laws.  The scalar lift is not yet proved to be the multivariate energy of the
same sparse Kuramoto ledger, so this is an index-sharing conjunction, not a same-system binding or
a process-convergence theorem. -/
theorem dyadicGeneratorConsistency_and_thermodynamicInheritance
    (sites : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (energy : PeriodicSmoothLift 3) (observable : PeriodicSmoothLift 4) (center : ℝ)
    (distribution : ∀ level, StrictProbabilityDistribution
      (CyclicPhaseConfiguration sites (dyadicResolution level)))
    (limits : ThermodynamicScalarLimits atTop beta
      (dyadicSparseKuramotoLedger sites mobility beta K hmobility hbeta distribution)) :
    Tendsto (fun level ↦
      fourErrorTotal mobility beta energy observable center (dyadicPhaseMesh level))
        atTop (𝓝 0) ∧
      ContinuumThermodynamicLaw beta limits.values := by
  exact ⟨fourErrorTotal_dyadic_tendsto_zero mobility beta (ne_of_gt hbeta)
      energy observable center,
    limits.continuumLaw⟩

/-! ## Registered proof nodes -/

def node_continuumThermodynamicScalarInheritance : NodeMeta :=
  { decl := ``ThermodynamicScalarLimits.continuumLaw
    rung := 0
    kind := .proven
    root := .mathematics
    imports := ["receipt: ContinuumThermodynamicLimitTransfer.FiniteThermodynamicLedger"]
    title := "CONTINUUM THERMODYNAMIC SCALAR TRANSFER: convergent finite free-energy-gap, named negentropy, production, velocity, and equilibrium-residual scalars inherit the ledger identities and inequalities"
    paper := "Closed-limit transfer from finite stochastic thermodynamics; process and PDE convergence remain explicit premises" }

def node_dyadicSparseKuramotoThermodynamicInheritance : NodeMeta :=
  { decl := ``dyadicSparseKuramoto_continuumLaw
    rung := 0
    kind := .proven
    root := .rooted
    title := "DYADIC KURAMOTO THERMODYNAMIC INHERITANCE: the actual sparse cyclic Gibbs grids transfer their finite thermodynamic laws to every explicitly certified scalar continuum limit"
    paper := "Finite phase-grid to continuum thermodynamics; Gibbs-measure convergence and uniform integrability are not inferred" }

def node_integralFluctuationLimitTransfer : NodeMeta :=
  { decl := ``integralFluctuation_limit_eq_one
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FLUCTUATION-IDENTITY LIMIT TRANSFER: a convergent sequence of exact finite integral-fluctuation moments retains expectation one"
    paper := "Scalar limit closure of the finite integral fluctuation theorem; path-law convergence remains a premise" }

end

end ContinuumThermodynamicLimitTransfer

end Foundation.Rung0
