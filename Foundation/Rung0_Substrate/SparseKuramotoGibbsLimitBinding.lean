import Foundation.Rung0_Substrate.DyadicKuramotoGeneratorDynkinBinding
import Foundation.Rung0_Substrate.TorusHaarGibbsLimit

/-!
# Sparse Kuramoto Gibbs / Haar-limit binding

This module identifies Foundation's actual finite sparse-Kuramoto Gibbs equilibrium with the
fixed-potential exponential tilt used by the dyadic product-grid / Haar theorem.  The binding is
exact: the torus potential is `-beta * energy`, its restriction to each cyclic grid is the
certified finite Kuramoto energy, and the uniform `q^(-sites)` cell factor cancels only after it is
accounted for explicitly.

The conclusion is weak convergence of the pushed-forward finite equilibrium laws to the
Haar-reference torus Gibbs law.  It is not process convergence, does not compare atomic finite
KL to Haar KL, and does not assert convergence of raw discrete Shannon entropy.  With at least one
site, finite grid laws remain atomic while Haar-reference torus laws are continuous; the zero-site
torus is instead a one-point degenerate case and is handled separately below.
-/

namespace Foundation.Rung0

open Foundation.Meta
open Set Filter
open scoped BigOperators Topology ENNReal BoundedContinuousFunction
open MeasureTheory ProbabilityTheory

namespace SparseKuramotoGibbsLimitBinding

open FiniteMarkovThermodynamics
open FiniteNonequilibriumFreeEnergy
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open PeriodicPhaseGridRemainder
open TorusHaarGibbsLimit
open DyadicKuramotoGeneratorDynkinBinding

noncomputable section

/-! ## The continuous torus energy -/

/-- Cosine descended to the physical phase circle. -/
noncomputable def phaseCircleCos : AddCircle phasePeriod → ℝ :=
  (show Function.Periodic Real.cos phasePeriod by
    intro theta
    unfold phasePeriod
    exact Real.cos_add_two_pi theta).lift

@[simp]
theorem phaseCircleCos_coe (theta : ℝ) :
    phaseCircleCos (theta : AddCircle phasePeriod) = Real.cos theta := by
  rfl

theorem phaseCircleCos_continuous : Continuous phaseCircleCos := by
  rw [isQuotientMap_quotient_mk'.continuous_iff]
  change Continuous (fun theta : ℝ ↦ phaseCircleCos (theta : AddCircle phasePeriod))
  simpa only [phaseCircleCos_coe] using Real.continuous_cos

/-- The same double-sum Kuramoto energy, now intrinsically defined on the phase torus. -/
noncomputable def torusKuramotoEnergy {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) (phase : Fin sites → AddCircle phasePeriod) : ℝ :=
  -∑ i : Fin sites, ∑ j : Fin sites, K i j * phaseCircleCos (phase i - phase j)

theorem torusKuramotoEnergy_continuous {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) : Continuous (torusKuramotoEnergy K) := by
  unfold torusKuramotoEnergy
  apply Continuous.neg
  apply continuous_finsetSum
  intro i _hi
  apply continuous_finsetSum
  intro j _hj
  exact continuous_const.mul
    (phaseCircleCos_continuous.comp ((continuous_apply i).sub (continuous_apply j)))

/-- Restricting the intrinsic torus energy to the `q`-point cyclic configuration gives exactly
Foundation's certified finite Kuramoto energy.  This includes the `0 = 2*pi` seam because cosine
was descended through the quotient rather than evaluated on a chosen half-open representative. -/
theorem torusKuramotoEnergy_configurationGridPoint_eq_finiteKuramotoEnergy
    {sites q : ℕ} (K : Fin sites → Fin sites → ℝ)
    (configuration : CyclicPhaseConfiguration sites q) :
    torusKuramotoEnergy K (configurationGridPoint sites phasePeriod q configuration) =
      finiteKuramotoEnergy K (cyclicPhaseValue q) configuration := by
  rw [← periodicKuramotoEnergy_embed_eq_finiteKuramotoEnergy]
  unfold torusKuramotoEnergy periodicKuramotoEnergy realKuramotoEnergy
    configurationGridPoint gridPoint embedCyclicConfiguration cyclicPhaseValue
  congr 1
  apply Finset.sum_congr rfl
  intro i _hi
  apply Finset.sum_congr rfl
  intro j _hj
  rw [← AddCircle.coe_sub, phaseCircleCos_coe]
  congr 2
  unfold phasePeriod
  ring

/-! ## The exact physical Gibbs potential -/

/-- Boltzmann potential with the sign convention used by `gibbsEquilibrium`:
`exp potential = exp (-beta * energy)`. -/
noncomputable def torusKuramotoGibbsPotential {sites : ℕ}
    (beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (phase : Fin sites → AddCircle phasePeriod) : ℝ :=
  -beta * torusKuramotoEnergy K phase

theorem torusKuramotoGibbsPotential_continuous {sites : ℕ}
    (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    Continuous (torusKuramotoGibbsPotential beta K) := by
  exact continuous_const.mul (torusKuramotoEnergy_continuous K)

theorem torusKuramotoGibbsPotential_configurationGridPoint
    {sites q : ℕ} (beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (configuration : CyclicPhaseConfiguration sites q) :
    torusKuramotoGibbsPotential beta K
        (configurationGridPoint sites phasePeriod q configuration) =
      -beta * finiteKuramotoEnergy K (cyclicPhaseValue q) configuration := by
  unfold torusKuramotoGibbsPotential
  rw [torusKuramotoEnergy_configurationGridPoint_eq_finiteKuramotoEnergy]

/-! ## Foundation's strict finite distribution as a probability measure -/

/-- Canonical PMF associated with Foundation's real-valued full-support finite distribution. -/
noncomputable def strictDistributionPMF
    {State : Type*} [Fintype State] (p : StrictProbabilityDistribution State) : PMF State :=
  PMF.ofFintype (fun state ↦ ENNReal.ofReal (p.probability state)) (by
    rw [← ENNReal.ofReal_sum_of_nonneg (fun state _ ↦ (p.positive state).le), p.total]
    norm_num)

@[simp]
theorem strictDistributionPMF_apply
    {State : Type*} [Fintype State] (p : StrictProbabilityDistribution State)
    (state : State) :
    strictDistributionPMF p state = ENNReal.ofReal (p.probability state) := by
  rfl

/-- Canonical probability measure associated with a strict finite distribution. -/
noncomputable def strictDistributionProbabilityMeasure
    {State : Type*} [Fintype State] [MeasurableSpace State]
    (p : StrictProbabilityDistribution State) : ProbabilityMeasure State :=
  ⟨(strictDistributionPMF p).toMeasure, inferInstance⟩

theorem strictDistributionProbabilityMeasure_integral
    {State : Type*} [Fintype State] [MeasurableSpace State]
    [MeasurableSingletonClass State]
    (p : StrictProbabilityDistribution State) (observable : State → ℝ) :
    ∫ state, observable state ∂(strictDistributionProbabilityMeasure p) =
      ∑ state, p.probability state * observable state := by
  rw [show (strictDistributionProbabilityMeasure p : Measure State) =
    (strictDistributionPMF p).toMeasure by rfl]
  rw [PMF.integral_eq_sum]
  apply Finset.sum_congr rfl
  intro state _hstate
  rw [strictDistributionPMF_apply, ENNReal.toReal_ofReal (p.positive state).le]
  simp only [smul_eq_mul]

theorem strictDistributionProbabilityMeasure_map_integral
    {State X : Type*} [Fintype State] [MeasurableSpace State]
    [MeasurableSingletonClass State] [MeasurableSpace X]
    (p : StrictProbabilityDistribution State) (embedding : State → X)
    (hembedding : Measurable embedding) (observable : X → ℝ)
    (hobservable : AEStronglyMeasurable observable
      ((strictDistributionProbabilityMeasure p : Measure State).map embedding)) :
    ∫ x, observable x ∂((strictDistributionProbabilityMeasure p).map
        hembedding.aemeasurable) =
      ∑ state, p.probability state * observable (embedding state) := by
  rw [ProbabilityMeasure.toMeasure_map,
    MeasureTheory.integral_map hembedding.aemeasurable hobservable]
  exact strictDistributionProbabilityMeasure_integral p (observable ∘ embedding)

/-! ## Exact finite partitions and laws -/

/-- Foundation's actual normalized finite Gibbs equilibrium, viewed as a probability measure. -/
noncomputable def finiteKuramotoGibbsLaw
    (sites q : ℕ) [NeZero q] (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    ProbabilityMeasure (CyclicPhaseConfiguration sites q) :=
  strictDistributionProbabilityMeasure
    (gibbsEquilibrium beta (finiteKuramotoEnergy K (cyclicPhaseValue q)))

/-- The actual finite Gibbs equilibrium embedded in the physical phase torus. -/
noncomputable def pushedFiniteKuramotoGibbsLaw
    (sites q : ℕ) [NeZero q] (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    ProbabilityMeasure (Fin sites → AddCircle phasePeriod) :=
  (finiteKuramotoGibbsLaw sites q beta K).map
    (measurable_of_finite (f := configurationGridPoint sites phasePeriod q)).aemeasurable

/-- Product-grid exponential tilt by the exact physical Boltzmann potential. -/
noncomputable def productGridKuramotoGibbsLaw
    (sites q : ℕ) [NeZero q] (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    ProbabilityMeasure (Fin sites → AddCircle phasePeriod) :=
  @productGridGibbsLaw sites phasePeriod ⟨phasePeriod_pos⟩ q _
    (torusKuramotoGibbsPotential beta K)
    (torusKuramotoGibbsPotential_continuous beta K)

/-- Haar-reference continuum Gibbs law for the same fixed Kuramoto potential. -/
noncomputable def torusHaarKuramotoGibbsLaw
    (sites : ℕ) (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    ProbabilityMeasure (Fin sites → AddCircle phasePeriod) :=
  @torusHaarGibbsLaw sites phasePeriod ⟨phasePeriod_pos⟩
    (torusKuramotoGibbsPotential beta K)
    (torusKuramotoGibbsPotential_continuous beta K)

/-- The raw product-grid Boltzmann partition is exactly Foundation's finite Gibbs partition.  No
cell-volume factor occurs in either raw counting sum. -/
theorem rawGridKuramotoPartition_eq_gibbsPartition
    (sites q : ℕ) [NeZero q] (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    rawGridPartition sites phasePeriod q (torusKuramotoGibbsPotential beta K) =
      gibbsPartition beta (finiteKuramotoEnergy K (cyclicPhaseValue q)) := by
  unfold rawGridPartition gibbsPartition
  apply Finset.sum_congr rfl
  intro configuration _hconfiguration
  rw [torusKuramotoGibbsPotential_configurationGridPoint]

/-- The normalized grid partition contains exactly the uniform cell factor `q^(-sites)`. -/
theorem normalizedGridKuramotoPartition_eq_gibbsPartition_div_qPow
    (sites q : ℕ) [NeZero q] (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    normalizedGridPartition sites phasePeriod q (torusKuramotoGibbsPotential beta K) =
      gibbsPartition beta (finiteKuramotoEnergy K (cyclicPhaseValue q)) / (q : ℝ) ^ sites := by
  rw [normalizedGridPartition_eq_qPow_normalized sites phasePeriod q _
    (torusKuramotoGibbsPotential_continuous beta K)]
  exact congrArg (fun value : ℝ ↦ value / (q : ℝ) ^ sites)
    (rawGridKuramotoPartition_eq_gibbsPartition sites q beta K)

/-- The raw/normalized log-partition offset is exactly `sites * log q`. -/
theorem gibbsLogPartition_eq_cellOffset_add_normalizedGridLogPartition
    (sites q : ℕ) [NeZero q] (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    Real.log (gibbsPartition beta (finiteKuramotoEnergy K (cyclicPhaseValue q))) =
      (sites : ℝ) * Real.log q +
        Real.log (normalizedGridPartition sites phasePeriod q
          (torusKuramotoGibbsPotential beta K)) := by
  rw [← rawGridKuramotoPartition_eq_gibbsPartition sites q beta K]
  exact raw_logPartition_eq_cellOffset_add_normalized sites phasePeriod_pos q _
    (torusKuramotoGibbsPotential_continuous beta K)

theorem pushedFiniteKuramotoGibbsLaw_integral
    (sites q : ℕ) [NeZero q] (beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (observable : (Fin sites → AddCircle phasePeriod) →ᵇ ℝ) :
    ∫ phase, observable phase ∂(pushedFiniteKuramotoGibbsLaw sites q beta K) =
      ∑ configuration : CyclicPhaseConfiguration sites q,
        (Real.exp (-beta * finiteKuramotoEnergy K (cyclicPhaseValue q) configuration) /
          gibbsPartition beta (finiteKuramotoEnergy K (cyclicPhaseValue q))) *
            observable (configurationGridPoint sites phasePeriod q configuration) := by
  have hintegral := strictDistributionProbabilityMeasure_map_integral
    (gibbsEquilibrium beta (finiteKuramotoEnergy K (cyclicPhaseValue q)))
    (configurationGridPoint sites phasePeriod q)
    (measurable_of_finite (f := configurationGridPoint sites phasePeriod q))
    (fun phase ↦ observable phase) observable.continuous.aestronglyMeasurable
  simpa [pushedFiniteKuramotoGibbsLaw, finiteKuramotoGibbsLaw,
    gibbsEquilibrium] using hintegral

theorem productGridKuramotoGibbsLaw_integral
    (sites q : ℕ) [NeZero q] (beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (observable : (Fin sites → AddCircle phasePeriod) →ᵇ ℝ) :
    ∫ phase, observable phase ∂(productGridKuramotoGibbsLaw sites q beta K) =
      (∑ configuration : CyclicPhaseConfiguration sites q,
        observable (configurationGridPoint sites phasePeriod q configuration) *
          Real.exp (-beta * finiteKuramotoEnergy K (cyclicPhaseValue q) configuration)) /
        gibbsPartition beta (finiteKuramotoEnergy K (cyclicPhaseValue q)) := by
  letI : Fact (0 < phasePeriod) := ⟨phasePeriod_pos⟩
  unfold productGridKuramotoGibbsLaw productGridGibbsLaw
  rw [probabilityTilt_integral]
  rw [productGridLaw_integral sites phasePeriod q
    (fun phase ↦ observable phase *
      Real.exp (torusKuramotoGibbsPotential beta K phase))
    (observable.continuous.mul
      (Real.continuous_exp.comp (torusKuramotoGibbsPotential_continuous beta K)))]
  rw [productGridLaw_integral sites phasePeriod q
    (fun phase ↦ Real.exp (torusKuramotoGibbsPotential beta K phase))
    (Real.continuous_exp.comp (torusKuramotoGibbsPotential_continuous beta K))]
  simp_rw [torusKuramotoGibbsPotential_configurationGridPoint]
  rw [show (∑ configuration : CyclicPhaseConfiguration sites q,
      Real.exp (-beta * finiteKuramotoEnergy K (cyclicPhaseValue q) configuration)) =
        gibbsPartition beta (finiteKuramotoEnergy K (cyclicPhaseValue q)) by rfl]
  have hq : (q : ℝ) ≠ 0 := by exact_mod_cast (NeZero.ne q)
  have hqPow : (q : ℝ) ^ sites ≠ 0 := pow_ne_zero sites hq
  have hZ : gibbsPartition beta (finiteKuramotoEnergy K (cyclicPhaseValue q)) ≠ 0 :=
    (gibbsPartition_positive beta _).ne'
  field_simp

/-- Measure-level identity: Foundation's actual finite Gibbs equilibrium, after physical phase
embedding, is exactly the exponential tilt of the uniform product grid.  The equality holds for
every real `beta`; `beta > 0` is additionally required by the physical diffusion-rate family. -/
theorem pushedFiniteKuramotoGibbsLaw_eq_productGridKuramotoGibbsLaw
    (sites q : ℕ) [NeZero q] (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    pushedFiniteKuramotoGibbsLaw sites q beta K =
      productGridKuramotoGibbsLaw sites q beta K := by
  apply Subtype.ext
  have hfinite :
      (pushedFiniteKuramotoGibbsLaw sites q beta K).toFiniteMeasure =
        (productGridKuramotoGibbsLaw sites q beta K).toFiniteMeasure := by
    apply FiniteMeasure.ext_of_forall_integral_eq
    intro observable
    change
      ∫ phase, observable phase ∂(pushedFiniteKuramotoGibbsLaw sites q beta K) =
        ∫ phase, observable phase ∂(productGridKuramotoGibbsLaw sites q beta K)
    rw [pushedFiniteKuramotoGibbsLaw_integral,
      productGridKuramotoGibbsLaw_integral, Finset.sum_div]
    apply Finset.sum_congr rfl
    intro configuration _hconfiguration
    ring
  exact congrArg
    (fun mu : FiniteMeasure (Fin sites → AddCircle phasePeriod) ↦
      (mu : Measure (Fin sites → AddCircle phasePeriod))) hfinite

/-- The finite Gibbs distribution used in the measure binding is exactly the equilibrium
nominated by Foundation's already-certified sparse cyclic thermal rates. -/
def IsSparseKuramotoGibbsEquilibrium
    {sites q : ℕ} [NeZero q] (mobility beta : ℝ)
    (K : Fin sites → Fin sites → ℝ) (hmobility : 0 < mobility) (hbeta : 0 < beta) : Prop :=
  (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).DetailedBalance
    (gibbsEquilibrium beta (finiteKuramotoEnergy K (cyclicPhaseValue q)))

theorem sparseKuramotoRates_nominate_finiteKuramotoGibbsEquilibrium
    {sites q : ℕ} [NeZero q] (mobility beta : ℝ)
    (K : Fin sites → Fin sites → ℝ) (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    @IsSparseKuramotoGibbsEquilibrium sites q _ mobility beta K hmobility hbeta :=
  cyclicGridSparseKuramoto_gibbsDetailedBalance mobility beta K hmobility hbeta

/-- At zero sites the state space and torus are both singletons, so the finite and continuum laws
are already equal at every resolution.  This is why atomic/Haar singularity must be stated only
for a nonempty oscillator family. -/
theorem zeroSite_pushedFiniteKuramotoGibbsLaw_eq_torusHaarKuramotoGibbsLaw
    (q : ℕ) [NeZero q] (beta : ℝ) (K : Fin 0 → Fin 0 → ℝ) :
    pushedFiniteKuramotoGibbsLaw 0 q beta K = torusHaarKuramotoGibbsLaw 0 beta K := by
  apply Subtype.ext
  apply Measure.ext
  intro event _hevent
  by_cases hnonempty : event.Nonempty
  · obtain ⟨phase, hphase⟩ := hnonempty
    have hevent : event = Set.univ := by
      apply Set.eq_univ_of_forall
      intro other
      have heq : other = phase := by
        funext site
        exact Fin.elim0 site
      simpa [heq] using hphase
    rw [hevent]
    simp
  · rw [Set.not_nonempty_iff_eq_empty.mp hnonempty]
    simp

/-- The actual dyadic sparse-Kuramoto equilibrium laws converge weakly, after embedding, to the
Haar-reference torus Gibbs law for the same fixed energy and the exact potential `-beta * E`. -/
theorem dyadicPushedFiniteKuramotoGibbsLaw_tendsto_torusHaarKuramotoGibbsLaw
    (sites : ℕ) (beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    Tendsto (fun level ↦
        @pushedFiniteKuramotoGibbsLaw sites (dyadicResolution level)
          ⟨(dyadicResolution_positive level).ne'⟩ beta K)
      atTop (nhds (torusHaarKuramotoGibbsLaw sites beta K)) := by
  have htilted := dyadicProductGridGibbsLaw_tendsto_torusHaarGibbsLaw
    sites phasePeriod_pos (torusKuramotoGibbsPotential beta K)
      (torusKuramotoGibbsPotential_continuous beta K)
  have hproduct :
      Tendsto (fun level ↦
          @productGridKuramotoGibbsLaw sites (dyadicResolution level)
            ⟨(dyadicResolution_positive level).ne'⟩ beta K)
        atTop (nhds (torusHaarKuramotoGibbsLaw sites beta K)) := by
    simpa [productGridKuramotoGibbsLaw, torusHaarKuramotoGibbsLaw,
      dyadicProductGridGibbsLaw] using htilted
  apply hproduct.congr'
  exact Filter.Eventually.of_forall fun level ↦
    (@pushedFiniteKuramotoGibbsLaw_eq_productGridKuramotoGibbsLaw
      sites (dyadicResolution level) ⟨(dyadicResolution_positive level).ne'⟩ beta K).symm

/-- Physical positive-temperature specialization.  Positivity is not used to manufacture the
measure identity; it records the additional hypothesis required by the certified sparse thermal
jump rates that nominate this equilibrium. -/
theorem dyadicPhysicalSparseKuramotoGibbsLaw_tendsto
    (sites : ℕ) (beta : ℝ) (_hbeta : 0 < beta)
    (K : Fin sites → Fin sites → ℝ) :
    Tendsto (fun level ↦
        @pushedFiniteKuramotoGibbsLaw sites (dyadicResolution level)
          ⟨(dyadicResolution_positive level).ne'⟩ beta K)
      atTop (nhds (torusHaarKuramotoGibbsLaw sites beta K)) :=
  dyadicPushedFiniteKuramotoGibbsLaw_tendsto_torusHaarKuramotoGibbsLaw sites beta K

/-- Complete physical receipt: each dyadic law is the detailed-balance equilibrium of the actual
sparse thermal rates, and those same equilibria converge weakly after physical embedding. -/
theorem dyadicSparseKuramotoRateEquilibria_tendsto
    (sites : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    (∀ level,
      @IsSparseKuramotoGibbsEquilibrium sites (dyadicResolution level)
        ⟨(dyadicResolution_positive level).ne'⟩
        mobility beta K hmobility hbeta) ∧
      Tendsto (fun level ↦
          @pushedFiniteKuramotoGibbsLaw sites (dyadicResolution level)
            ⟨(dyadicResolution_positive level).ne'⟩ beta K)
        atTop (nhds (torusHaarKuramotoGibbsLaw sites beta K)) := by
  constructor
  · intro level
    exact @sparseKuramotoRates_nominate_finiteKuramotoGibbsEquilibrium
      sites (dyadicResolution level) ⟨(dyadicResolution_positive level).ne'⟩
      mobility beta K hmobility hbeta
  · exact dyadicPhysicalSparseKuramotoGibbsLaw_tendsto sites beta hbeta K

/-! ## Registered proof nodes -/

def node_sparseKuramotoGibbs_exactFiniteBinding : NodeMeta :=
  { decl := ``pushedFiniteKuramotoGibbsLaw_eq_productGridKuramotoGibbsLaw
    rung := 0
    kind := .proven
    root := .unrooted
    title := "SPARSE KURAMOTO GIBBS BINDING: the actual finite Gibbs equilibrium pushes forward exactly to the product-grid exponential tilt with potential -beta*E and explicit q^(-N) normalization"
    paper := "Finite sparse-Kuramoto equilibrium / Haar-limit bridge; no entropy or process convergence" }

def node_sparseKuramotoGibbs_weakHaarLimit : NodeMeta :=
  { decl := ``dyadicSparseKuramotoRateEquilibria_tendsto
    rung := 0
    kind := .proven
    root := .unrooted
    title := "ACTUAL SPARSE KURAMOTO EQUILIBRIUM LIMIT: the detailed-balance equilibria of the certified dyadic sparse thermal rates converge weakly, after phase embedding, to the same Haar-reference torus Gibbs law"
    paper := "Fixed finite site count, positive mobility/inverse temperature; weak equilibrium convergence only" }

end

end SparseKuramotoGibbsLimitBinding

end Foundation.Rung0
