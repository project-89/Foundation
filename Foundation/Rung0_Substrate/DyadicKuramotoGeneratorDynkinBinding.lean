import Foundation.Rung0_Substrate.UniformTorusGeneratorConsistency
import Foundation.Rung0_Substrate.FiniteGridDynkinMartingale

/-!
# Dyadic Kuramoto rate-generator / Dynkin binding

This module identifies the rate generator of Foundation's actual diffusion-scaled sparse cyclic
Kuramoto chain with the seam-safe multivariate thermal grid generator.  The proof enumerates the
complete nearest-neighbor support, embeds every stored cyclic phase in the real periodic lift, and
accounts exactly for the `0 = 2*pi` seam by integer windings.  Consequently the finite-prefix
Dynkin identity and the configuration-uniform generator consistency theorem concern one and the
same generator.

No path interpolation, tightness, martingale-problem identification, SDE construction, or weak
process convergence is inferred here.
-/

namespace Foundation.Rung0

open Foundation.Meta
open Set Filter
open scoped BigOperators Topology

namespace DyadicKuramotoGeneratorDynkinBinding

open FiniteNoisyOscillatorThermodynamics
open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open FinitePhaseGridGeneratorConsistency
open PeriodicPhaseGridRemainder
open FinitePeriodicGeneratorConvergence
open UniformTorusGeneratorConsistency
open FiniteGridDynkinMartingale

noncomputable section

/-! ## Exact cyclic arithmetic -/

theorem cyclicSucc_ne_self {resolution : ℕ} (hresolution : 2 ≤ resolution)
    (phase : Fin resolution) :
    cyclicSucc (by omega) phase ≠ phase := by
  let hpositive : 0 < resolution := by omega
  letI : NeZero resolution := ⟨Nat.ne_of_gt hpositive⟩
  let unit : Fin resolution := ⟨1, hresolution⟩
  let zero : Fin resolution := ⟨0, hpositive⟩
  have hsucc : cyclicSucc hpositive phase = phase + unit := by
    apply Fin.ext
    rfl
  intro heq
  have heq' : phase + unit = phase + zero := by
    rw [← hsucc, heq]
    apply Fin.ext
    simp [zero]
  have hunit : unit = zero := add_left_cancel heq'
  have := congrArg Fin.val hunit
  simp [unit, zero] at this

theorem cyclicPred_ne_self {resolution : ℕ} (hresolution : 2 ≤ resolution)
    (phase : Fin resolution) :
    cyclicPred (by omega) phase ≠ phase := by
  let hpositive : 0 < resolution := by omega
  letI : NeZero resolution := ⟨Nat.ne_of_gt hpositive⟩
  let unit : Fin resolution := ⟨1, hresolution⟩
  let zero : Fin resolution := ⟨0, hpositive⟩
  have hpred : cyclicPred hpositive phase = phase - unit := by
    apply Fin.ext
    simp only [cyclicPred, Fin.sub_def, unit]
    congr 1
    omega
  intro heq
  have heq' : phase - unit = phase - zero := by
    rw [← hpred, heq]
    apply Fin.ext
    simp [zero]
  have hunit : unit = zero := sub_right_inj.mp heq'
  have := congrArg Fin.val hunit
  simp [unit, zero] at this

theorem cyclicSucc_pred {resolution : ℕ} (hresolution : 2 ≤ resolution)
    (phase : Fin resolution) :
    cyclicSucc (by omega) (cyclicPred (by omega) phase) = phase := by
  let hpositive : 0 < resolution := by omega
  letI : NeZero resolution := ⟨Nat.ne_of_gt hpositive⟩
  let unit : Fin resolution := ⟨1, hresolution⟩
  have hsucc (a : Fin resolution) : cyclicSucc hpositive a = a + unit := by
    apply Fin.ext
    rfl
  have hpred (a : Fin resolution) : cyclicPred hpositive a = a - unit := by
    apply Fin.ext
    simp only [cyclicPred, Fin.sub_def, unit]
    congr 1
    omega
  rw [hpred, hsucc]
  simp

theorem cyclicPred_succ {resolution : ℕ} (hresolution : 2 ≤ resolution)
    (phase : Fin resolution) :
    cyclicPred (by omega) (cyclicSucc (by omega) phase) = phase := by
  let hpositive : 0 < resolution := by omega
  letI : NeZero resolution := ⟨Nat.ne_of_gt hpositive⟩
  let unit : Fin resolution := ⟨1, hresolution⟩
  have hsucc (a : Fin resolution) : cyclicSucc hpositive a = a + unit := by
    apply Fin.ext
    rfl
  have hpred (a : Fin resolution) : cyclicPred hpositive a = a - unit := by
    apply Fin.ext
    simp only [cyclicPred, Fin.sub_def, unit]
    congr 1
    omega
  rw [hsucc, hpred]
  simp

theorem cyclicSucc_ne_pred {resolution : ℕ} (hresolution : 3 ≤ resolution)
    (phase : Fin resolution) :
    cyclicSucc (by omega) phase ≠ cyclicPred (by omega) phase := by
  let hpositive : 0 < resolution := by omega
  let htwo : 2 ≤ resolution := by omega
  letI : NeZero resolution := ⟨Nat.ne_of_gt hpositive⟩
  let unit : Fin resolution := ⟨1, htwo⟩
  have hsucc (a : Fin resolution) : cyclicSucc hpositive a = a + unit := by
    apply Fin.ext
    rfl
  have hpred (a : Fin resolution) : cyclicPred hpositive a = a - unit := by
    apply Fin.ext
    simp only [cyclicPred, Fin.sub_def, unit]
    congr 1
    omega
  intro heq
  rw [hsucc, hpred] at heq
  have hunit : unit = -unit := add_left_cancel
    (show phase + unit = phase + (-unit) by simpa [sub_eq_add_neg] using heq)
  have hdouble : unit + unit = 0 := by
    calc
      unit + unit = -unit + unit := congrArg (fun x => x + unit) hunit
      _ = 0 := neg_add_cancel unit
  have hvalue := congrArg Fin.val hdouble
  change (2 % resolution = 0) at hvalue
  rw [Nat.mod_eq_of_lt (show 2 < resolution by omega)] at hvalue
  omega

/-! ## Stored cyclic representatives and seam witnesses -/

/-- The real representative used to embed a cyclic phase configuration. -/
def embedCyclicConfiguration {sites resolution : ℕ}
    (configuration : CyclicPhaseConfiguration sites resolution) : Fin sites → ℝ :=
  fun i => cyclicPhaseValue resolution (configuration i)

/-- Every stored cyclic successor is an integer-wound representative of the raw forward Taylor
point.  The winding is `0` off the seam and `-1` at the last grid point. -/
def cyclicForwardWoundRepresentative {resolution : ℕ}
    (hresolution : 0 < resolution) (phase : Fin resolution) :
    WoundRepresentative
      (cyclicPhaseValue resolution phase + cyclicPhaseMesh resolution)
      (cyclicPhaseValue resolution (cyclicSucc hresolution phase)) := by
  by_cases hinterior : phase.val + 1 < resolution
  · refine ⟨0, ?_⟩
    unfold cyclicPhaseValue cyclicPhaseMesh cyclicSucc phasePeriod
    simp [Nat.mod_eq_of_lt hinterior]
    ring
  · have hlast : phase.val + 1 = resolution := by omega
    refine ⟨-1, ?_⟩
    unfold cyclicPhaseValue cyclicPhaseMesh cyclicSucc phasePeriod
    simp [hlast]
    field_simp
    have hlast_real : (phase.val : ℝ) + 1 = resolution := by exact_mod_cast hlast
    rw [← hlast_real]
    ring

/-- Every stored cyclic predecessor is an integer-wound representative of the raw backward
Taylor point.  It is derived from the successor witness and the exact inverse law. -/
def cyclicBackwardWoundRepresentative {resolution : ℕ}
    (hresolution : 2 ≤ resolution) (phase : Fin resolution) :
    WoundRepresentative
      (cyclicPhaseValue resolution phase - cyclicPhaseMesh resolution)
      (cyclicPhaseValue resolution (cyclicPred (by omega) phase)) := by
  let predecessor := cyclicPred (show 0 < resolution by omega) phase
  let forward := cyclicForwardWoundRepresentative (show 0 < resolution by omega) predecessor
  refine ⟨-forward.winding, ?_⟩
  have hstored := forward.stored_eq
  have hinverse : cyclicSucc (show 0 < resolution by omega) predecessor = phase := by
    exact cyclicSucc_pred hresolution phase
  have hvalue := congrArg (cyclicPhaseValue resolution) hinverse
  have hstored' :
      cyclicPhaseValue resolution phase =
        cyclicPhaseValue resolution predecessor + cyclicPhaseMesh resolution +
          (forward.winding : ℝ) * phasePeriod := hvalue.symm.trans hstored
  change cyclicPhaseValue resolution predecessor =
    cyclicPhaseValue resolution phase - cyclicPhaseMesh resolution +
      ((-forward.winding : ℤ) : ℝ) * phasePeriod
  rw [Int.cast_neg]
  linarith

/-- The two exact winding witnesses form the seam-safe stencil at every cyclic phase, not merely
at the two displayed endpoint examples. -/
def cyclicPeriodicStencil {order resolution : ℕ}
    (hresolution : 2 ≤ resolution) (lift : PeriodicSmoothLift order)
    (phase : Fin resolution) :
    PeriodicStencil lift (cyclicPhaseValue resolution phase) (cyclicPhaseMesh resolution)
      (cyclicPhaseValue resolution (cyclicSucc (by omega) phase))
      (cyclicPhaseValue resolution (cyclicPred (by omega) phase)) where
  forward := cyclicForwardWoundRepresentative (by omega) phase
  backward := cyclicBackwardWoundRepresentative hresolution phase

/-! ## The actual Kuramoto energy as a periodic smooth real lift -/

/-- Coordinate form of Foundation's double-sum Kuramoto energy on real phases. -/
noncomputable def realKuramotoEnergy {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) (phase : Fin sites → ℝ) : ℝ :=
  -∑ i : Fin sites, ∑ j : Fin sites, K i j * Real.cos (phase i - phase j)

theorem realKuramotoEnergy_update_periodic {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) (phase : Fin sites → ℝ) (site : Fin sites)
    (theta : ℝ) :
    realKuramotoEnergy K (Function.update phase site (theta + phasePeriod)) =
      realKuramotoEnergy K (Function.update phase site theta) := by
  unfold realKuramotoEnergy
  congr 1
  apply Finset.sum_congr rfl
  intro i _hi
  apply Finset.sum_congr rfl
  intro j _hj
  by_cases his : i = site
  · subst i
    by_cases hjs : j = site
    · subst j
      simp
    · simp only [Function.update_self, Function.update_of_ne hjs]
      rw [show theta + phasePeriod - phase j = (theta - phase j) + 2 * Real.pi by
        simp [phasePeriod]; ring]
      rw [Real.cos_add_two_pi]
  · by_cases hjs : j = site
    · subst j
      simp only [Function.update_self, Function.update_of_ne his]
      rw [show phase i - (theta + phasePeriod) = (phase i - theta) - 2 * Real.pi by
        simp [phasePeriod]; ring]
      rw [Real.cos_sub_two_pi]
    · simp [Function.update_of_ne his, Function.update_of_ne hjs]

/-- The exact Kuramoto energy packaged as the `C³` periodic-coordinate object consumed by the
uniform finite-torus generator theorem. -/
noncomputable def periodicKuramotoEnergy {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) :
    PeriodicCoordinateFunction (Coordinate := Fin sites) 3 where
  toFun := realKuramotoEnergy K
  coordinate_periodic := by
    intro phase site theta
    exact realKuramotoEnergy_update_periodic K phase site theta
  coordinate_smooth := by
    intro phase site
    unfold realKuramotoEnergy
    have hcoordinate (i : Fin sites) :
        ContDiff ℝ 3 (fun theta : ℝ => Function.update phase site theta i) := by
      by_cases hi : i = site
      · subst i
        simp only [Function.update_self]
        fun_prop
      · simp only [Function.update_of_ne hi]
        fun_prop
    refine (ContDiff.sum (s := Finset.univ) fun i _ =>
      ContDiff.sum (s := Finset.univ) fun j _ => ?_).neg
    exact contDiff_const.mul ((hcoordinate i).sub (hcoordinate j)).cos

/-- The periodic real lift agrees exactly with Foundation's certified finite Kuramoto energy after
embedding the stored cyclic phase word. -/
theorem periodicKuramotoEnergy_embed_eq_finiteKuramotoEnergy
    {sites resolution : ℕ} (K : Fin sites → Fin sites → ℝ)
    (configuration : CyclicPhaseConfiguration sites resolution) :
    periodicKuramotoEnergy K (embedCyclicConfiguration configuration) =
      finiteKuramotoEnergy K (cyclicPhaseValue resolution) configuration := by
  unfold periodicKuramotoEnergy realKuramotoEnergy finiteKuramotoEnergy kuramotoEnergy
    finitePhaseVector embedCyclicConfiguration
  rfl

/-! ## Complete enumeration of the sparse cyclic support -/

/-- `true` selects the positive cyclic move and `false` the negative cyclic move. -/
def indexedCyclicNeighbor {sites resolution : ℕ}
    (hresolution : 0 < resolution)
    (configuration : CyclicPhaseConfiguration sites resolution)
    (index : Fin sites × Bool) : CyclicPhaseConfiguration sites resolution :=
  if index.2 then cyclicForwardConfiguration hresolution configuration index.1
  else cyclicBackwardConfiguration hresolution configuration index.1

theorem indexedCyclicNeighbor_allowed {sites resolution : ℕ}
    (hresolution : 2 ≤ resolution)
    (configuration : CyclicPhaseConfiguration sites resolution)
    (index : Fin sites × Bool) :
    CyclicNearestNeighborMove (by omega) configuration
      (indexedCyclicNeighbor (by omega) configuration index) := by
  rcases index with ⟨site, direction⟩
  cases direction with
  | false =>
      refine ⟨site, ?_, Or.inr ?_, ?_⟩
      · intro heq
        have hsite := congrFun heq site
        simp [indexedCyclicNeighbor, cyclicBackwardConfiguration] at hsite
        exact cyclicPred_ne_self hresolution (configuration site) hsite.symm
      · simp [indexedCyclicNeighbor, cyclicBackwardConfiguration,
          cyclicSucc_pred hresolution]
      · intro other hother
        simp [indexedCyclicNeighbor, cyclicBackwardConfiguration, Function.update_of_ne hother]
  | true =>
      refine ⟨site, ?_, Or.inl ?_, ?_⟩
      · intro heq
        have hsite := congrFun heq site
        simp [indexedCyclicNeighbor, cyclicForwardConfiguration] at hsite
        exact cyclicSucc_ne_self hresolution (configuration site) hsite.symm
      · simp [indexedCyclicNeighbor, cyclicForwardConfiguration]
      · intro other hother
        simp [indexedCyclicNeighbor, cyclicForwardConfiguration, Function.update_of_ne hother]

theorem indexedCyclicNeighbor_injective {sites resolution : ℕ}
    (hresolution : 3 ≤ resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) :
    Function.Injective (indexedCyclicNeighbor (by omega) configuration) := by
  rintro ⟨site, direction⟩ ⟨other, otherDirection⟩ heq
  have hsite : site = other := by
    by_contra hne
    have hvalue := congrFun heq site
    cases direction <;> cases otherDirection <;>
      simp [indexedCyclicNeighbor, cyclicForwardConfiguration, cyclicBackwardConfiguration,
        Function.update_of_ne hne] at hvalue
    · exact cyclicPred_ne_self (by omega) (configuration site) hvalue
    · exact cyclicPred_ne_self (by omega) (configuration site) hvalue
    · exact cyclicSucc_ne_self (by omega) (configuration site) hvalue
    · exact cyclicSucc_ne_self (by omega) (configuration site) hvalue
  subst other
  congr 1
  cases direction <;> cases otherDirection
  · rfl
  · exfalso
    have hvalue := congrFun heq site
    simp [indexedCyclicNeighbor, cyclicBackwardConfiguration,
      cyclicForwardConfiguration] at hvalue
    exact (cyclicSucc_ne_pred hresolution (configuration site)) hvalue.symm
  · exfalso
    have hvalue := congrFun heq site
    simp [indexedCyclicNeighbor, cyclicForwardConfiguration,
      cyclicBackwardConfiguration] at hvalue
    exact (cyclicSucc_ne_pred hresolution (configuration site)) hvalue
  · rfl

theorem indexedCyclicNeighbor_surjective_allowed {sites resolution : ℕ}
    (hresolution : 2 ≤ resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) :
    Function.Surjective (fun index : Fin sites × Bool =>
      (⟨indexedCyclicNeighbor (by omega) configuration index,
        indexedCyclicNeighbor_allowed hresolution configuration index⟩ :
        {next // CyclicNearestNeighborMove (by omega) configuration next})) := by
  rintro ⟨next, site, hne, hneighbor, hother⟩
  rcases hneighbor with hforward | hreverse
  · refine ⟨⟨site, true⟩, Subtype.ext ?_⟩
    funext i
    by_cases hi : i = site
    · subst i
      simpa [indexedCyclicNeighbor, cyclicForwardConfiguration] using hforward.symm
    · simp [indexedCyclicNeighbor, cyclicForwardConfiguration, Function.update_of_ne hi,
        (hother i hi).symm]
  · refine ⟨⟨site, false⟩, Subtype.ext ?_⟩
    have hbackward : next site = cyclicPred (show 0 < resolution by omega) (configuration site) := by
      have := congrArg (cyclicPred (show 0 < resolution by omega)) hreverse
      simpa [cyclicPred_succ hresolution] using this.symm
    funext i
    by_cases hi : i = site
    · subst i
      simpa [indexedCyclicNeighbor, cyclicBackwardConfiguration] using hbackward.symm
    · simp [indexedCyclicNeighbor, cyclicBackwardConfiguration, Function.update_of_ne hi,
        (hother i hi).symm]

/-- The `2 * sites` explicitly indexed moves are exactly, and without duplication, the complete
support of `CyclicNearestNeighborMove`. -/
noncomputable def cyclicNeighborEquiv {sites resolution : ℕ}
    (hresolution : 3 ≤ resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) :
    (Fin sites × Bool) ≃
      {next // CyclicNearestNeighborMove (by omega) configuration next} :=
  Equiv.ofBijective
    (fun index => ⟨indexedCyclicNeighbor (by omega) configuration index,
      indexedCyclicNeighbor_allowed (by omega) configuration index⟩)
    ⟨fun _ _ h => indexedCyclicNeighbor_injective hresolution configuration (Subtype.ext_iff.mp h),
      indexedCyclicNeighbor_surjective_allowed (by omega) configuration⟩

/-! ## The actual sparse rate generator is the complete coordinate-move sum -/

theorem cyclicGridSparseKuramotoRate_eq_zero_of_forbidden
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    {configuration next : CyclicPhaseConfiguration sites resolution}
    (hforbidden : ¬CyclicNearestNeighborMove (NeZero.pos resolution) configuration next) :
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate
      configuration next = 0 := by
  simp [cyclicGridSparseKuramotoRates, SymmetricSupportedAttempts.boltzmannRates,
    diffusionScaledSupportedAttempts, hforbidden]

/-- Reindex the all-destination `rateGenerator` sum by the exact `2 * sites` cyclic support. -/
theorem cyclicSparseRateGenerator_eq_indexedNeighbors
    {sites resolution : ℕ} (hresolution : 3 ≤ resolution)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (observable : CyclicPhaseConfiguration sites resolution → ℝ)
    (configuration : CyclicPhaseConfiguration sites resolution) :
    letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
    rateGenerator (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        observable configuration =
      ∑ index : Fin sites × Bool,
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate configuration
            (indexedCyclicNeighbor (by omega) configuration index) *
          (observable (indexedCyclicNeighbor (by omega) configuration index) -
            observable configuration) := by
  letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
  classical
  let rates : ReversibleSparseMarkovRates
      (CyclicPhaseConfiguration sites resolution) :=
    cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta
  let allowed : CyclicPhaseConfiguration sites resolution → Prop :=
    fun next => CyclicNearestNeighborMove (NeZero.pos resolution) configuration next
  let summand : CyclicPhaseConfiguration sites resolution → ℝ := fun next =>
    rates.rate configuration next * (observable next - observable configuration)
  change (∑ next, summand next) = _
  calc
    (∑ next, summand next) =
        (∑ next ∈ Finset.univ.filter allowed, summand next) := by
      symm
      apply Finset.sum_subset (Finset.filter_subset _ _)
      intro next _huniv hnotmem
      have hforbidden : ¬allowed next := by simpa [allowed] using hnotmem
      simp [summand, rates,
        cyclicGridSparseKuramotoRate_eq_zero_of_forbidden mobility beta K hmobility hbeta
          hforbidden]
    _ = ∑ next : {next // allowed next}, summand next := by
      apply Finset.sum_subtype
      intro next
      simp [allowed]
    _ = ∑ index : Fin sites × Bool,
        summand ((cyclicNeighborEquiv hresolution configuration) index) := by
      exact (Equiv.sum_comp (cyclicNeighborEquiv hresolution configuration)
        (fun next => summand next)).symm
    _ = _ := by
      rfl

/-! ## Stored representatives identify the indexed sum with the multivariate grid generator -/

def storedForwardValue {sites resolution : ℕ} (hresolution : 0 < resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) : ℝ :=
  cyclicPhaseValue resolution (cyclicSucc hresolution (configuration site))

def storedBackwardValue {sites resolution : ℕ} (hresolution : 0 < resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) : ℝ :=
  cyclicPhaseValue resolution (cyclicPred hresolution (configuration site))

theorem embed_cyclicForwardConfiguration {sites resolution : ℕ}
    (hresolution : 0 < resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) :
    embedCyclicConfiguration (cyclicForwardConfiguration hresolution configuration site) =
      Function.update (embedCyclicConfiguration configuration) site
        (storedForwardValue hresolution configuration site) := by
  funext i
  by_cases hi : i = site
  · subst i
    simp [embedCyclicConfiguration, cyclicForwardConfiguration, storedForwardValue]
  · simp [embedCyclicConfiguration, cyclicForwardConfiguration, storedForwardValue,
      Function.update_of_ne hi]

theorem embed_cyclicBackwardConfiguration {sites resolution : ℕ}
    (hresolution : 0 < resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) :
    embedCyclicConfiguration (cyclicBackwardConfiguration hresolution configuration site) =
      Function.update (embedCyclicConfiguration configuration) site
        (storedBackwardValue hresolution configuration site) := by
  funext i
  by_cases hi : i = site
  · subst i
    simp [embedCyclicConfiguration, cyclicBackwardConfiguration, storedBackwardValue]
  · simp [embedCyclicConfiguration, cyclicBackwardConfiguration, storedBackwardValue,
      Function.update_of_ne hi]

theorem cyclicForwardConfiguration_allowed {sites resolution : ℕ}
    (hresolution : 2 ≤ resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) :
    CyclicNearestNeighborMove (by omega) configuration
      (cyclicForwardConfiguration (by omega) configuration site) := by
  simpa [indexedCyclicNeighbor] using
    indexedCyclicNeighbor_allowed hresolution configuration (site, true)

theorem cyclicBackwardConfiguration_allowed {sites resolution : ℕ}
    (hresolution : 2 ≤ resolution)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) :
    CyclicNearestNeighborMove (by omega) configuration
      (cyclicBackwardConfiguration (by omega) configuration site) := by
  simpa [indexedCyclicNeighbor] using
    indexedCyclicNeighbor_allowed hresolution configuration (site, false)

theorem sparseForwardRate_eq_storedThermalRate
    {sites resolution : ℕ} (hresolution : 2 ≤ resolution)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) :
    letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate configuration
        (cyclicForwardConfiguration (by omega) configuration site) =
      thermalEdgeRate mobility beta (cyclicPhaseMesh resolution) (periodicKuramotoEnergy K)
        (embedCyclicConfiguration configuration)
        (Function.update (embedCyclicConfiguration configuration) site
          (storedForwardValue (by omega) configuration site)) := by
  letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
  rw [cyclicGridSparseKuramotoRate_eq_thermalEdgeRate mobility beta K hmobility hbeta
    (cyclicForwardConfiguration_allowed hresolution configuration site)]
  unfold finiteGridKuramotoEdgeRate thermalEdgeRate
  rw [← embed_cyclicForwardConfiguration]
  rw [periodicKuramotoEnergy_embed_eq_finiteKuramotoEnergy,
    periodicKuramotoEnergy_embed_eq_finiteKuramotoEnergy]

theorem sparseBackwardRate_eq_storedThermalRate
    {sites resolution : ℕ} (hresolution : 2 ≤ resolution)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (configuration : CyclicPhaseConfiguration sites resolution) (site : Fin sites) :
    letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate configuration
        (cyclicBackwardConfiguration (by omega) configuration site) =
      thermalEdgeRate mobility beta (cyclicPhaseMesh resolution) (periodicKuramotoEnergy K)
        (embedCyclicConfiguration configuration)
        (Function.update (embedCyclicConfiguration configuration) site
          (storedBackwardValue (by omega) configuration site)) := by
  letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
  rw [cyclicGridSparseKuramotoRate_eq_thermalEdgeRate mobility beta K hmobility hbeta
    (cyclicBackwardConfiguration_allowed hresolution configuration site)]
  unfold finiteGridKuramotoEdgeRate thermalEdgeRate
  rw [← embed_cyclicBackwardConfiguration]
  rw [periodicKuramotoEnergy_embed_eq_finiteKuramotoEnergy,
    periodicKuramotoEnergy_embed_eq_finiteKuramotoEnergy]

/-- The actual sparse-chain rate generator, evaluated on a periodic observable restricted to the
stored grid, is exactly the seam-safe multivariate thermal grid generator. -/
theorem cyclicSparseRateGenerator_eq_multivariateThermalGridGenerator
    {sites resolution : ℕ} (hresolution : 3 ≤ resolution)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (observable : PeriodicCoordinateFunction (Coordinate := Fin sites) 4)
    (configuration : CyclicPhaseConfiguration sites resolution) :
    letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
    rateGenerator (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        (fun state => observable (embedCyclicConfiguration state)) configuration =
      multivariateThermalGridGenerator mobility beta (periodicKuramotoEnergy K) observable
        (embedCyclicConfiguration configuration) (cyclicPhaseMesh resolution) := by
  letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
  rw [cyclicSparseRateGenerator_eq_indexedNeighbors hresolution mobility beta K hmobility hbeta]
  rw [Fintype.sum_prod_type]
  simp_rw [Fintype.sum_bool]
  unfold multivariateThermalGridGenerator finiteGridJumpGenerator
  apply Finset.sum_congr rfl
  intro site _hsite
  have henergyForward :=
    (cyclicPeriodicStencil (show 2 ≤ resolution by omega)
      (coordinateSlice (periodicKuramotoEnergy K) (embedCyclicConfiguration configuration) site)
      (configuration site)).forward_value
  have henergyBackward :=
    (cyclicPeriodicStencil (show 2 ≤ resolution by omega)
      (coordinateSlice (periodicKuramotoEnergy K) (embedCyclicConfiguration configuration) site)
      (configuration site)).backward_value
  have hobservableForward :=
    (cyclicPeriodicStencil (show 2 ≤ resolution by omega)
      (coordinateSlice observable (embedCyclicConfiguration configuration) site)
      (configuration site)).forward_value
  have hobservableBackward :=
    (cyclicPeriodicStencil (show 2 ≤ resolution by omega)
      (coordinateSlice observable (embedCyclicConfiguration configuration) site)
      (configuration site)).backward_value
  have henergyForward' :
      periodicKuramotoEnergy K
          (Function.update (embedCyclicConfiguration configuration) site
            (storedForwardValue (by omega) configuration site)) =
        periodicKuramotoEnergy K
          (forwardConfiguration (embedCyclicConfiguration configuration)
            (cyclicPhaseMesh resolution) site) := by
    simpa [coordinateSlice, embedCyclicConfiguration, storedForwardValue,
      forwardConfiguration] using henergyForward
  have henergyBackward' :
      periodicKuramotoEnergy K
          (Function.update (embedCyclicConfiguration configuration) site
            (storedBackwardValue (by omega) configuration site)) =
        periodicKuramotoEnergy K
          (backwardConfiguration (embedCyclicConfiguration configuration)
            (cyclicPhaseMesh resolution) site) := by
    simpa [coordinateSlice, embedCyclicConfiguration, storedBackwardValue,
      backwardConfiguration] using henergyBackward
  have hobservableForward' :
      observable (Function.update (embedCyclicConfiguration configuration) site
          (storedForwardValue (by omega) configuration site)) =
        observable (forwardConfiguration (embedCyclicConfiguration configuration)
          (cyclicPhaseMesh resolution) site) := by
    simpa [coordinateSlice, embedCyclicConfiguration, storedForwardValue,
      forwardConfiguration] using hobservableForward
  have hobservableBackward' :
      observable (Function.update (embedCyclicConfiguration configuration) site
          (storedBackwardValue (by omega) configuration site)) =
        observable (backwardConfiguration (embedCyclicConfiguration configuration)
          (cyclicPhaseMesh resolution) site) := by
    simpa [coordinateSlice, embedCyclicConfiguration, storedBackwardValue,
      backwardConfiguration] using hobservableBackward
  simp only [indexedCyclicNeighbor]
  simp only [Bool.false_eq_true, if_false, if_true]
  rw [sparseForwardRate_eq_storedThermalRate (show 2 ≤ resolution by omega),
    sparseBackwardRate_eq_storedThermalRate (show 2 ≤ resolution by omega),
    embed_cyclicForwardConfiguration, embed_cyclicBackwardConfiguration]
  unfold multivariateForwardRate multivariateBackwardRate localJumpGenerator
  simpa [coordinateSlice, embedCyclicConfiguration, storedForwardValue, storedBackwardValue,
    forwardConfiguration, backwardConfiguration] using
      (show
        thermalEdgeRate mobility beta (cyclicPhaseMesh resolution) (periodicKuramotoEnergy K)
              (embedCyclicConfiguration configuration)
              (Function.update (embedCyclicConfiguration configuration) site
                (storedForwardValue (by omega) configuration site)) *
            (observable (Function.update (embedCyclicConfiguration configuration) site
                (storedForwardValue (by omega) configuration site)) -
              observable (embedCyclicConfiguration configuration)) +
          thermalEdgeRate mobility beta (cyclicPhaseMesh resolution) (periodicKuramotoEnergy K)
              (embedCyclicConfiguration configuration)
              (Function.update (embedCyclicConfiguration configuration) site
                (storedBackwardValue (by omega) configuration site)) *
            (observable (Function.update (embedCyclicConfiguration configuration) site
                (storedBackwardValue (by omega) configuration site)) -
              observable (embedCyclicConfiguration configuration)) =
        thermalEdgeRate mobility beta (cyclicPhaseMesh resolution) (periodicKuramotoEnergy K)
              (embedCyclicConfiguration configuration)
              (forwardConfiguration (embedCyclicConfiguration configuration)
                (cyclicPhaseMesh resolution) site) *
            (observable (forwardConfiguration (embedCyclicConfiguration configuration)
                (cyclicPhaseMesh resolution) site) -
              observable (embedCyclicConfiguration configuration)) +
          thermalEdgeRate mobility beta (cyclicPhaseMesh resolution) (periodicKuramotoEnergy K)
              (embedCyclicConfiguration configuration)
              (backwardConfiguration (embedCyclicConfiguration configuration)
                (cyclicPhaseMesh resolution) site) *
            (observable (backwardConfiguration (embedCyclicConfiguration configuration)
                (cyclicPhaseMesh resolution) site) -
              observable (embedCyclicConfiguration configuration)) by
          unfold thermalEdgeRate
          rw [henergyForward', henergyBackward', hobservableForward', hobservableBackward'])

/-! ## Dyadic uniform consistency for that same sparse-chain generator -/

theorem three_le_dyadicResolution (level : ℕ) : 3 ≤ dyadicResolution level := by
  unfold dyadicResolution
  have : 0 < 2 ^ level := pow_pos (by norm_num) level
  omega

/-- Restriction of a periodic real observable to the stored dyadic cyclic grid. -/
def restrictPeriodicObservable {sites resolution : ℕ}
    (observable : PeriodicCoordinateFunction (Coordinate := Fin sites) 4) :
    CyclicPhaseConfiguration sites resolution → ℝ :=
  fun configuration => observable (embedCyclicConfiguration configuration)

/-- The actual sparse-chain rate generator on level `level`, exposed as a scalar function of its
stored configuration and a real periodic test observable. -/
noncomputable def dyadicSparseRateGenerator
    (sites level : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (observable : PeriodicCoordinateFunction (Coordinate := Fin sites) 4)
    (configuration : CyclicPhaseConfiguration sites (dyadicResolution level)) : ℝ := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  exact rateGenerator (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
    (restrictPeriodicObservable observable) configuration

theorem dyadicSparseRateGenerator_eq_multivariateThermalGridGenerator
    (sites level : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (observable : PeriodicCoordinateFunction (Coordinate := Fin sites) 4)
    (configuration : CyclicPhaseConfiguration sites (dyadicResolution level)) :
    dyadicSparseRateGenerator sites level mobility beta K hmobility hbeta observable configuration =
      multivariateThermalGridGenerator mobility beta (periodicKuramotoEnergy K) observable
        (embedCyclicConfiguration configuration) (dyadicPhaseMesh level) := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  unfold dyadicSparseRateGenerator restrictPeriodicObservable dyadicPhaseMesh
  exact cyclicSparseRateGenerator_eq_multivariateThermalGridGenerator
    (three_le_dyadicResolution level) mobility beta K hmobility hbeta observable configuration

/-- Configuration-uniform convergence of the *actual sparse rate generator* to the finite torus
Langevin generator.  The quantifier order is load-bearing: one dyadic cutoff controls every stored
configuration. -/
theorem dyadicSparseRateGenerator_eventually_uniform_error_lt
    {sites : ℕ} (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (observable : PeriodicCoordinateFunction (Coordinate := Fin sites) 4)
    (envelope : UniformTaylorEnvelope (periodicKuramotoEnergy K) observable)
    {epsilon : ℝ} (hepsilon : 0 < epsilon) :
    ∀ᶠ level in atTop,
      ∀ configuration : CyclicPhaseConfiguration sites (dyadicResolution level),
        |dyadicSparseRateGenerator sites level mobility beta K hmobility hbeta observable
              configuration -
            multivariatePeriodicLangevinGenerator mobility beta (periodicKuramotoEnergy K)
              observable (embedCyclicConfiguration configuration)| < epsilon := by
  have huniform := dyadic_eventually_all_configurationGenerator_errors_lt envelope mobility beta
    (ne_of_gt hbeta) hepsilon
  filter_upwards [huniform] with level hlevel
  intro configuration
  rw [dyadicSparseRateGenerator_eq_multivariateThermalGridGenerator]
  exact hlevel (embedCyclicConfiguration configuration)

/-! ## The finite-prefix Dynkin identity written with the convergent grid generator -/

/-- The exact finite-path compensator whose summand is the multivariate thermal grid generator
identified above.  Division by the uniformization frequency is the proved rate/discrete-time
conversion, not an additional approximation. -/
noncomputable def dyadicPeriodicGridCompensated
    (sites level : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (clock : SparseUniformization.Clock
      (letI : NeZero (dyadicResolution level) :=
        ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
       cyclicGridSparseKuramotoRates (sites := sites) (resolution := dyadicResolution level)
         mobility beta K hmobility hbeta))
    (observable : PeriodicCoordinateFunction (Coordinate := Fin sites) 4)
    {steps : ℕ}
    (path : FinitePath (CyclicPhaseConfiguration sites (dyadicResolution level)) steps) : ℝ :=
  observable (embedCyclicConfiguration (terminalState path)) -
      observable (embedCyclicConfiguration (path 0)) -
    ∑ k : Fin steps,
      multivariateThermalGridGenerator mobility beta (periodicKuramotoEnergy K) observable
          (embedCyclicConfiguration (path k.castSucc)) (dyadicPhaseMesh level) /
        clock.frequency

theorem dyadicPeriodicGridCompensated_eq_uniformizedRateCompensated
    (sites level : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (clock : SparseUniformization.Clock
      (letI : NeZero (dyadicResolution level) :=
        ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
       cyclicGridSparseKuramotoRates (sites := sites) (resolution := dyadicResolution level)
         mobility beta K hmobility hbeta))
    (observable : PeriodicCoordinateFunction (Coordinate := Fin sites) 4)
    {steps : ℕ}
    (path : FinitePath (CyclicPhaseConfiguration sites (dyadicResolution level)) steps) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    dyadicPeriodicGridCompensated sites level mobility beta K hmobility hbeta clock observable path =
      uniformizedRateCompensated
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta) clock
        (restrictPeriodicObservable observable) path := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  unfold dyadicPeriodicGridCompensated uniformizedRateCompensated restrictPeriodicObservable
  congr 1
  apply Finset.sum_congr rfl
  intro k _hk
  rw [cyclicSparseRateGenerator_eq_multivariateThermalGridGenerator
    (three_le_dyadicResolution level)]
  rfl

/-- Exact prefix-conditional Dynkin identity for the same multivariate grid generator whose error
is configuration-uniformly vanishing in the preceding theorem. -/
theorem dyadicPeriodicGrid_prefixDynkin
    (sites level : ℕ) (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (clock : SparseUniformization.Clock
      (letI : NeZero (dyadicResolution level) :=
        ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
       cyclicGridSparseKuramotoRates (sites := sites) (resolution := dyadicResolution level)
         mobility beta K hmobility hbeta))
    (initial : StrictProbabilityDistribution
      (CyclicPhaseConfiguration sites (dyadicResolution level)))
    (observable : PeriodicCoordinateFunction (Coordinate := Fin sites) 4)
    {steps : ℕ}
    (path : FinitePath (CyclicPhaseConfiguration sites (dyadicResolution level)) steps) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    let rates := cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta
    (∑ next,
      SparseOscillatorFluctuationTheorem.pathProbability initial (clock.kernel rates)
          (snocPath path next) *
        dyadicPeriodicGridCompensated sites level mobility beta K hmobility hbeta clock observable
          (snocPath path next)) =
      SparseOscillatorFluctuationTheorem.pathProbability initial (clock.kernel rates) path *
        dyadicPeriodicGridCompensated sites level mobility beta K hmobility hbeta clock observable
          path := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  simp_rw [dyadicPeriodicGridCompensated_eq_uniformizedRateCompensated]
  exact dyadicSparseKuramoto_prefixDynkin sites level mobility beta K hmobility hbeta clock initial
    (restrictPeriodicObservable observable) path

/-! ## Registered proof node and boundary -/

def node_dyadicKuramotoGeneratorDynkinBinding : NodeMeta :=
  { decl := ``dyadicPeriodicGrid_prefixDynkin
    rung := 0
    kind := .proven
    root := .unrooted
    title := "DYADIC KURAMOTO GENERATOR/DYNKIN BINDING: the actual sparse cyclic rate generator is exactly the seam-safe multivariate thermal grid generator, its finite-prefix Dynkin identity is exact, and its configuration-uniform error vanishes under the explicit Taylor envelope"
    paper := "Exact support enumeration and integer-winding seam transport; no process convergence inferred" }

def dyadicKuramotoGeneratorDynkinBindingScope : String :=
  "actual sparse dyadic Kuramoto rateGenerator = multivariateThermalGridGenerator on periodic lifts; complete 2*sites neighbor enumeration; exact all-coordinate seam windings; finite-prefix Dynkin identity for that same generator; configuration-uniform dyadic generator consistency conditional on UniformTaylorEnvelope; no interpolation, tightness, martingale identification, SDE existence/uniqueness, weak convergence, or semigroup convergence"

end

end DyadicKuramotoGeneratorDynkinBinding

end Foundation.Rung0
