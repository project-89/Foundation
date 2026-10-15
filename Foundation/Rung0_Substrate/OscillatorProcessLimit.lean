import Foundation.Rung0_Substrate.PeriodicPhaseGridRemainder
import Mathlib.MeasureTheory.Measure.ProbabilityMeasure
import Mathlib.Topology.Compactness.Compact

/-!
# Weak process limits for the periodic oscillator grid

`PeriodicPhaseGridRemainder` proves deterministic convergence of the local finite-grid generator.
Generator convergence alone does not imply convergence of the associated Markov processes.  The
missing probabilistic ingredients are compactness (usually obtained from tightness), identification
of every subsequential limit, and uniqueness of the identified limiting law.

This module formalizes that boundary without pretending that Mathlib already supplies a torus SDE
or martingale-problem construction.  A `WeakProcessLimitCertificate` records exactly those three
probabilistic obligations.  Compactness plus identification plus uniqueness then proves convergence
of the whole sequence of path laws, convergence after every continuous observation, and convergence
of expectations of every bounded continuous path functional.

The fixed-center consistency theorem in `PeriodicPhaseGridRemainder` is deliberately *not* composed
with this result: an honest generator-to-process theorem first needs a multivariate torus generator
limit with the uniformity or core control required by the martingale-identification argument.  This
module therefore does **not** assert that a runtime, a discrete chain, or a candidate SDE satisfies
the certificate.  That requires a checked construction of tightness, identification, and uniqueness.
-/

namespace Foundation.Rung0

open Foundation.Meta
open Filter MeasureTheory Set
open scoped BoundedContinuousFunction Topology

namespace OscillatorProcessLimit

noncomputable section

/-! ## Compactness, identification, and uniqueness -/

/-- The exact probabilistic seam between generator convergence and convergence of process laws.

`solvesLimitProblem` is intentionally abstract: in the intended application it says that an
interpolated path law solves the limiting torus-diffusion martingale problem.  The certificate must
show that every cluster point solves that problem and that its solution law is unique.  Neither
conclusion is smuggled in as a final `Tendsto` field, and compactness of the torus state space is not
misused as compactness of the path-law family. -/
structure WeakProcessLimitCertificate
    (Path : Type*) [TopologicalSpace Path] [MeasurableSpace Path] [OpensMeasurableSpace Path]
    (laws : ℕ → ProbabilityMeasure Path) (limit : ProbabilityMeasure Path) where
  compactCarrier : Set (ProbabilityMeasure Path)
  compactCarrier_isCompact : IsCompact compactCarrier
  eventually_mem_compactCarrier : ∀ᶠ level in atTop, laws level ∈ compactCarrier
  solvesLimitProblem : ProbabilityMeasure Path → Prop
  cluster_solvesLimitProblem :
    ∀ μ ∈ compactCarrier, MapClusterPt μ atTop laws → solvesLimitProblem μ
  unique_limitProblem_solution :
    ∀ μ ∈ compactCarrier, solvesLimitProblem μ → μ = limit

/-- Compactness, subsequential identification, and uniqueness force weak convergence of the entire
sequence of process laws. -/
theorem WeakProcessLimitCertificate.tendsto
    {Path : Type*} [TopologicalSpace Path] [MeasurableSpace Path] [OpensMeasurableSpace Path]
    {laws : ℕ → ProbabilityMeasure Path} {limit : ProbabilityMeasure Path}
    (certificate : WeakProcessLimitCertificate Path laws limit) :
    Tendsto laws atTop (𝓝 limit) := by
  exact certificate.compactCarrier_isCompact.tendsto_nhds_of_unique_mapClusterPt
    certificate.eventually_mem_compactCarrier fun μ hμ hcluster ↦
      certificate.unique_limitProblem_solution μ hμ
        (certificate.cluster_solvesLimitProblem μ hμ hcluster)

/-! ## Consequences for observations -/

/-- Weak convergence of process laws gives convergence of every bounded continuous path
functional's expectation. -/
theorem WeakProcessLimitCertificate.boundedContinuous_expectation_tendsto
    {Path : Type*} [TopologicalSpace Path] [MeasurableSpace Path] [BorelSpace Path]
    {laws : ℕ → ProbabilityMeasure Path} {limit : ProbabilityMeasure Path}
    (certificate : WeakProcessLimitCertificate Path laws limit)
    (observable : Path →ᵇ ℝ) :
    Tendsto
      (fun level ↦ ∫ path, observable path ∂(laws level : Measure Path))
      atTop
      (𝓝 (∫ path, observable path ∂(limit : Measure Path))) := by
  exact ProbabilityMeasure.tendsto_iff_forall_integral_tendsto.mp certificate.tendsto observable

/-- Every continuous observation of the path process also converges weakly.  This is the
probability-measure form of the continuous mapping theorem. -/
theorem WeakProcessLimitCertificate.continuous_observation_tendsto
    {Path Observation : Type*}
    [TopologicalSpace Path] [MeasurableSpace Path] [BorelSpace Path]
    [TopologicalSpace Observation] [MeasurableSpace Observation] [BorelSpace Observation]
    {laws : ℕ → ProbabilityMeasure Path} {limit : ProbabilityMeasure Path}
    (certificate : WeakProcessLimitCertificate Path laws limit)
    (observe : Path → Observation) (hobserve : Continuous observe) :
    Tendsto
      (fun level ↦
        (laws level).map hobserve.measurable.aemeasurable)
      atTop
      (𝓝 (limit.map hobserve.measurable.aemeasurable)) := by
  exact ProbabilityMeasure.tendsto_map_of_tendsto_of_continuous
    laws limit certificate.tendsto hobserve

/-- A registered proof node for the exact compactness-identification-uniqueness implication. -/
def node_oscillatorProcess_compactIdentifiedUnique : NodeMeta :=
  { decl := ``WeakProcessLimitCertificate.tendsto
    rung := 0
    kind := .proven
    root := .mathematics
    imports := ["receipt: OscillatorProcessLimit.WeakProcessLimitCertificate"]
    title := "WEAK OSCILLATOR-PROCESS LIMIT: compact path-law confinement, identification of every cluster law, and uniqueness force convergence of the full law sequence"
    paper := "Compactness-identification-uniqueness closure for periodic oscillator process laws" }

end

end OscillatorProcessLimit

end Foundation.Rung0
