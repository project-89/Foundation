import Foundation.Rung0_Substrate.DyadicClockedOscillatorBinding
import Foundation.Rung0_Substrate.FiniteFourierGeneratorAlgebra

/-!
# Uniform local characteristics of the actual dyadic Kuramoto chain

This module closes the diffusion-clock obligation left explicit by
`DyadicClockedOscillatorBinding`.  A global `L¹` bound on the finite Kuramoto
couplings controls every finite-grid energy, hence every supported thermal
edge.  Exact enumeration of the two cyclic neighbors per site then gives a
uniform outgoing-rate bound and a canonical strict uniformization clock whose
frequency times mesh squared is independent of the dyadic level.

The same estimate, combined with the seam-safe configuration-phasor jump
bound, controls the actual rate-weighted squared increment.  These are
statewise local characteristics only.  No clocked process, filtration,
predictability, stopping-time estimate, tightness, or process convergence is
asserted here.
-/

namespace Foundation.Rung0

open Foundation.Meta Filter
open scoped BigOperators NNReal

namespace DyadicKuramotoLocalCharacteristics

open FiniteMarkovThermodynamics
open FiniteNoisyOscillatorThermodynamics
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseUniformization
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open ClockedOscillatorIncrementBound
open DyadicClockedOscillatorBinding
open FiniteGridDynkinMartingale
open FiniteFourierTaylorEnvelope
open FiniteFourierGeneratorAlgebra

noncomputable section

/-! ## Global energy control -/

/-- The entrywise `L¹` size of the finite Kuramoto coupling matrix. -/
def kuramotoCouplingL1 {sites : ℕ} (K : Fin sites → Fin sites → ℝ) : ℝ :=
  ∑ i : Fin sites, ∑ j : Fin sites, |K i j|

theorem kuramotoCouplingL1_nonnegative {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) : 0 ≤ kuramotoCouplingL1 K := by
  exact Finset.sum_nonneg fun _ _ ↦ Finset.sum_nonneg fun _ _ ↦ abs_nonneg _

/-- Every real-phase Kuramoto energy is bounded by the entrywise coupling
`L¹` size.  No symmetry, zero diagonal, or graph regularity is required. -/
theorem abs_realKuramotoEnergy_le_couplingL1 {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) (phase : Fin sites → ℝ) :
    |realKuramotoEnergy K phase| ≤ kuramotoCouplingL1 K := by
  unfold realKuramotoEnergy kuramotoCouplingL1
  rw [abs_neg]
  calc
    |∑ i : Fin sites, ∑ j : Fin sites,
        K i j * Real.cos (phase i - phase j)| ≤
        ∑ i : Fin sites, |∑ j : Fin sites,
          K i j * Real.cos (phase i - phase j)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i : Fin sites, ∑ j : Fin sites,
        |K i j * Real.cos (phase i - phase j)| := by
      apply Finset.sum_le_sum
      intro i _hi
      exact Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i : Fin sites, ∑ j : Fin sites, |K i j| := by
      apply Finset.sum_le_sum
      intro i _hi
      apply Finset.sum_le_sum
      intro j _hj
      rw [abs_mul]
      simpa using mul_le_mul_of_nonneg_left
        (Real.abs_cos_le_one (phase i - phase j)) (abs_nonneg (K i j))

/-- The certified finite-grid Kuramoto energy inherits the same uniform bound. -/
theorem abs_finiteKuramotoEnergy_le_couplingL1
    {sites resolution : ℕ} (K : Fin sites → Fin sites → ℝ)
    (configuration : CyclicPhaseConfiguration sites resolution) :
    |finiteKuramotoEnergy K (cyclicPhaseValue resolution) configuration| ≤
      kuramotoCouplingL1 K := by
  rw [← periodicKuramotoEnergy_embed_eq_finiteKuramotoEnergy]
  exact abs_realKuramotoEnergy_le_couplingL1 K (embedCyclicConfiguration configuration)

/-! ## Supported-rate and outgoing-rate control -/

/-- The level-independent numerator in the supported thermal-rate bound. -/
def dyadicKuramotoRateScale {sites : ℕ} (mobility beta : ℝ)
    (K : Fin sites → Fin sites → ℝ) : ℝ :=
  mobility / beta * Real.exp (beta * kuramotoCouplingL1 K)

theorem dyadicKuramotoRateScale_positive {sites : ℕ}
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    0 < dyadicKuramotoRateScale mobility beta K := by
  unfold dyadicKuramotoRateScale
  exact mul_pos (div_pos hmobility hbeta) (Real.exp_pos _)

/-- Every admitted edge of the actual sparse cyclic chain is bounded by the
level-independent rate scale divided by mesh squared. -/
theorem cyclicGridSparseKuramotoRate_le_rateScale_div_mesh_sq
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    {configuration next : CyclicPhaseConfiguration sites resolution}
    (hmove : CyclicNearestNeighborMove (NeZero.pos resolution) configuration next) :
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate
        configuration next ≤
      dyadicKuramotoRateScale mobility beta K / cyclicPhaseMesh resolution ^ 2 := by
  rw [cyclicGridSparseKuramotoRate_eq_thermalEdgeRate
    mobility beta K hmobility hbeta hmove]
  unfold finiteGridKuramotoEdgeRate thermalEdgeRate dyadicKuramotoRateScale
  let energy := finiteKuramotoEnergy K (cyclicPhaseValue resolution)
  let coupling := kuramotoCouplingL1 K
  have hconfiguration : |energy configuration| ≤ coupling :=
    abs_finiteKuramotoEnergy_le_couplingL1 K configuration
  have hnext : |energy next| ≤ coupling :=
    abs_finiteKuramotoEnergy_le_couplingL1 K next
  have hdiff : -(2 * coupling) ≤ energy next - energy configuration := by
    have hlower : -coupling ≤ energy next := (abs_le.mp hnext).1
    have hupper : energy configuration ≤ coupling := (abs_le.mp hconfiguration).2
    linarith
  have hcoefficient : -(beta / 2) ≤ 0 := by linarith
  have hexponent :
      -(beta / 2) * (energy next - energy configuration) ≤ beta * coupling := by
    have hmul := mul_le_mul_of_nonpos_left hdiff hcoefficient
    nlinarith
  have hexp :
      Real.exp (-(beta / 2) * (energy next - energy configuration)) ≤
        Real.exp (beta * coupling) := Real.exp_le_exp.mpr hexponent
  have hprefactor : 0 ≤ mobility / (beta * cyclicPhaseMesh resolution ^ 2) := by
    positivity
  calc
    mobility / (beta * cyclicPhaseMesh resolution ^ 2) *
        Real.exp (-(beta / 2) * (energy next - energy configuration)) ≤
      mobility / (beta * cyclicPhaseMesh resolution ^ 2) *
        Real.exp (beta * coupling) :=
      mul_le_mul_of_nonneg_left hexp hprefactor
    _ = (mobility / beta * Real.exp (beta * coupling)) /
        cyclicPhaseMesh resolution ^ 2 := by
      field_simp [ne_of_gt hbeta, ne_of_gt (cyclicPhaseMesh_positive (NeZero.pos resolution))]

/-- Exact reindexing of the outgoing rate by the complete two-neighbor support. -/
theorem cyclicSparseOutgoingRate_eq_indexedNeighbors
    {sites resolution : ℕ} (hresolution : 3 ≤ resolution)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (configuration : CyclicPhaseConfiguration sites resolution) :
    letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
    outgoingRate (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        configuration =
      ∑ index : Fin sites × Bool,
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate configuration
          (indexedCyclicNeighbor (by omega) configuration index) := by
  letI : NeZero resolution := ⟨Nat.ne_of_gt (by omega)⟩
  classical
  let rates : ReversibleSparseMarkovRates
      (CyclicPhaseConfiguration sites resolution) :=
    cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta
  let allowed : CyclicPhaseConfiguration sites resolution → Prop :=
    fun next => CyclicNearestNeighborMove (NeZero.pos resolution) configuration next
  change (∑ next, rates.rate configuration next) = _
  calc
    (∑ next, rates.rate configuration next) =
        ∑ next ∈ Finset.univ.filter allowed, rates.rate configuration next := by
      symm
      apply Finset.sum_subset (Finset.filter_subset _ _)
      intro next _huniv hnotmem
      have hforbidden : ¬allowed next := by simpa [allowed] using hnotmem
      simp [rates,
        cyclicGridSparseKuramotoRate_eq_zero_of_forbidden
          mobility beta K hmobility hbeta hforbidden]
    _ = ∑ next : {next // allowed next}, rates.rate configuration next := by
      apply Finset.sum_subtype
      intro next
      simp [allowed]
    _ = ∑ index : Fin sites × Bool,
        rates.rate configuration
          ((cyclicNeighborEquiv hresolution configuration) index) := by
      exact (Equiv.sum_comp (cyclicNeighborEquiv hresolution configuration)
        (fun next => rates.rate configuration next)).symm
    _ = _ := by rfl

/-- The actual dyadic chain has at most two supported outgoing edges per site,
each carrying the preceding thermal-rate bound. -/
theorem dyadicKuramotoOutgoingRate_le
    {sites : ℕ} (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (configuration : CyclicPhaseConfiguration sites (dyadicResolution level)) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    outgoingRate (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        configuration ≤
      (2 * (sites : ℝ) * dyadicKuramotoRateScale mobility beta K) /
        dyadicPhaseMesh level ^ 2 := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  have hresolution : 3 ≤ dyadicResolution level := by
    have hpow : 0 < 2 ^ level := pow_pos (by omega) level
    unfold dyadicResolution
    omega
  rw [cyclicSparseOutgoingRate_eq_indexedNeighbors
    hresolution mobility beta K hmobility hbeta configuration]
  calc
    (∑ index : Fin sites × Bool,
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate configuration
          (indexedCyclicNeighbor (dyadicResolution_positive level) configuration index)) ≤
      ∑ _index : Fin sites × Bool,
        dyadicKuramotoRateScale mobility beta K / dyadicPhaseMesh level ^ 2 := by
      apply Finset.sum_le_sum
      intro index _hindex
      exact cyclicGridSparseKuramotoRate_le_rateScale_div_mesh_sq
        mobility beta K hmobility hbeta
        (indexedCyclicNeighbor_allowed (by omega)
          configuration index)
    _ = (2 * (sites : ℝ) * dyadicKuramotoRateScale mobility beta K) /
        dyadicPhaseMesh level ^ 2 := by
      simp [dyadicPhaseMesh]
      ring

/-! ## Canonical strict clock -/

/-- A canonical strict uniformization clock for the actual dyadic chain.  The
extra one in `2 * sites + 1` makes domination strict, including at zero sites. -/
noncomputable def canonicalDyadicKuramotoClock
    {sites : ℕ} (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    Clock (cyclicGridSparseKuramotoRates
      (sites := sites) (resolution := dyadicResolution level)
      mobility beta K hmobility hbeta) := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  refine
    { frequency :=
        ((2 * (sites : ℝ) + 1) * dyadicKuramotoRateScale mobility beta K) /
          dyadicPhaseMesh level ^ 2
      dominates := ?_ }
  intro configuration
  have hout := dyadicKuramotoOutgoingRate_le
    level mobility beta K hmobility hbeta configuration
  have hscale := dyadicKuramotoRateScale_positive mobility beta K hmobility hbeta
  have hmesh := dyadicPhaseMesh_positive level
  calc
    outgoingRate (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        configuration ≤
      (2 * (sites : ℝ) * dyadicKuramotoRateScale mobility beta K) /
        dyadicPhaseMesh level ^ 2 := hout
    _ < ((2 * (sites : ℝ) + 1) * dyadicKuramotoRateScale mobility beta K) /
        dyadicPhaseMesh level ^ 2 := by
      apply div_lt_div_of_pos_right _ (sq_pos_of_pos hmesh)
      nlinarith

/-- The canonical clock has exact diffusion scaling: frequency times mesh
squared is independent of the dyadic level. -/
theorem canonicalDyadicKuramotoClock_frequency_mul_mesh_sq
    {sites : ℕ} (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    (canonicalDyadicKuramotoClock level mobility beta K hmobility hbeta).frequency *
        dyadicPhaseMesh level ^ 2 =
      (2 * (sites : ℝ) + 1) * dyadicKuramotoRateScale mobility beta K := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  unfold canonicalDyadicKuramotoClock
  field_simp [ne_of_gt (dyadicPhaseMesh_positive level)]

/-! ## Actual phasor bracket density -/

/-- The actual dyadic phasor embedding has uniformly bounded rate-weighted
squared increment.  This is a statewise bracket-density receipt, not yet a
predictable quadratic-variation process. -/
theorem dyadicPhasorRateSquaredIncrement_le_of_nonempty
    {sites : ℕ} [Nonempty (Fin sites)] (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (configuration : CyclicPhaseConfiguration sites (dyadicResolution level)) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    rateSquaredIncrement
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        configurationPhasorEmbedding configuration ≤
      2 * (sites : ℝ) * dyadicKuramotoRateScale mobility beta K := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  have hlocal := rateSquaredIncrement_le_outgoingRate_mul_sq
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
    configurationPhasorEmbedding (dyadicPhaseMesh level)
    (dyadicPhaseMesh_positive level).le
    (fun _ _ hpositive =>
      dyadicCyclicGridSparseKuramoto_positiveRate_jump_le
        level mobility beta K hmobility hbeta hpositive)
    configuration
  have hout := dyadicKuramotoOutgoingRate_le
    level mobility beta K hmobility hbeta configuration
  have hmesh_sq : 0 ≤ dyadicPhaseMesh level ^ 2 := sq_nonneg _
  calc
    rateSquaredIncrement
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        configurationPhasorEmbedding configuration ≤
      outgoingRate
          (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
          configuration * dyadicPhaseMesh level ^ 2 := hlocal
    _ ≤ ((2 * (sites : ℝ) * dyadicKuramotoRateScale mobility beta K) /
        dyadicPhaseMesh level ^ 2) * dyadicPhaseMesh level ^ 2 :=
      mul_le_mul_of_nonneg_right hout hmesh_sq
    _ = 2 * (sites : ℝ) * dyadicKuramotoRateScale mobility beta K := by
      field_simp [ne_of_gt (dyadicPhaseMesh_positive level)]

/-- Zero-site configurations contribute no jump, while every nonempty site
family inherits the preceding seam-safe bracket bound. -/
theorem dyadicPhasorRateSquaredIncrement_le
    {sites : ℕ} (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (configuration : CyclicPhaseConfiguration sites (dyadicResolution level)) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    rateSquaredIncrement
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        configurationPhasorEmbedding configuration ≤
      2 * (sites : ℝ) * dyadicKuramotoRateScale mobility beta K := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  by_cases hsites : sites = 0
  · subst sites
    simp only [Nat.cast_zero, mul_zero, zero_mul]
    unfold rateSquaredIncrement
    apply Finset.sum_nonpos
    intro next _hnext
    have hnext : next = configuration := Subsingleton.elim _ _
    subst next
    rw [(cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).diagonal_zero]
    simp
  · letI : Nonempty (Fin sites) := Fin.pos_iff_nonempty.mp (Nat.pos_of_ne_zero hsites)
    exact dyadicPhasorRateSquaredIncrement_le_of_nonempty
      level mobility beta K hmobility hbeta configuration

/-! ## Statewise drift control through the actual Fourier generator images -/

/-- Rate-weighted state displacement.  It is a deterministic local
characteristic.  Calling its future time integral predictable requires a
separately constructed adapted process and filtration. -/
def rateDrift {State E : Type*} [Fintype State]
    [NormedAddCommGroup E] [NormedSpace ℝ E]
    (rates : ReversibleSparseMarkovRates State) (embed : State → E) (x : State) : E :=
  ∑ y, rates.rate x y • (embed y - embed x)

/-- Coefficient `L¹` size of a finite real Fourier presentation. -/
def finiteFourierCoefficientL1
    {Coordinate Mode : Type*} [Fintype Mode]
    (polynomial : FiniteFourierPolynomial Coordinate Mode) : ℝ :=
  ∑ mode : Mode, |polynomial.coefficient mode|

theorem finiteFourierCoefficientL1_nonnegative
    {Coordinate Mode : Type*} [Fintype Mode]
    (polynomial : FiniteFourierPolynomial Coordinate Mode) :
    0 ≤ finiteFourierCoefficientL1 polynomial := by
  exact Finset.sum_nonneg fun _ _ ↦ abs_nonneg _

/-- Coefficient `L¹` controls every evaluation of a finite real Fourier
presentation. -/
theorem abs_finiteFourier_eval_le_coefficientL1
    {Coordinate Mode : Type*} [Fintype Coordinate] [Fintype Mode]
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (configuration : Coordinate → ℝ) :
    |polynomial configuration| ≤ finiteFourierCoefficientL1 polynomial := by
  unfold FiniteFourierPolynomial.eval finiteFourierCoefficientL1
  calc
    |∑ mode : Mode,
        polynomial.coefficient mode * Real.cos (polynomial.modePhase mode configuration)| ≤
      ∑ mode : Mode,
        |polynomial.coefficient mode * Real.cos (polynomial.modePhase mode configuration)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ mode : Mode, |polynomial.coefficient mode| := by
      apply Finset.sum_le_sum
      intro mode _hmode
      rw [abs_mul]
      simpa using mul_le_mul_of_nonneg_left
        (Real.abs_cos_le_one (polynomial.modePhase mode configuration))
        (abs_nonneg (polynomial.coefficient mode))

/-- Explicit bound assembled from the cosine and sine finite-Fourier images
of every phasor coordinate. -/
def dyadicPhasorDriftLimitBound {sites : ℕ}
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ) : ℝ :=
  2 + ∑ site : Fin sites,
    (finiteFourierCoefficientL1
        (finiteFourierTotalizedOperatorPolynomial mobility beta
          (kuramotoEnergyPolynomial K) (coordinateCosineAtom site)) +
      finiteFourierCoefficientL1
        (finiteFourierTotalizedOperatorPolynomial mobility beta
          (kuramotoEnergyPolynomial K) (coordinateSineAtom site)))

theorem dyadicPhasorDriftLimitBound_nonnegative {sites : ℕ}
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ) :
    0 ≤ dyadicPhasorDriftLimitBound mobility beta K := by
  unfold dyadicPhasorDriftLimitBound
  have hsum : 0 ≤ ∑ site : Fin sites,
      (finiteFourierCoefficientL1
          (finiteFourierTotalizedOperatorPolynomial mobility beta
            (kuramotoEnergyPolynomial K) (coordinateCosineAtom site)) +
        finiteFourierCoefficientL1
          (finiteFourierTotalizedOperatorPolynomial mobility beta
            (kuramotoEnergyPolynomial K) (coordinateSineAtom site))) := by
    exact Finset.sum_nonneg fun site _ ↦ add_nonneg
      (finiteFourierCoefficientL1_nonnegative _)
      (finiteFourierCoefficientL1_nonnegative _)
  linarith

private theorem phasePhasor_re (theta : ℝ) :
    (phasePhasor theta).re = Real.cos theta := by
  unfold phasePhasor
  rw [show Complex.I * (theta : ℂ) = (theta : ℂ) * Complex.I by ring,
    Complex.exp_ofReal_mul_I_re]

private theorem phasePhasor_im (theta : ℝ) :
    (phasePhasor theta).im = Real.sin theta := by
  unfold phasePhasor
  rw [show Complex.I * (theta : ℂ) = (theta : ℂ) * Complex.I by ring,
    Complex.exp_ofReal_mul_I_im]

/-- The real part of the actual phasor rate drift is exactly the actual sparse
rate generator applied to the matching cosine Fourier atom. -/
theorem dyadicPhasorRateDrift_apply_re
    {sites : ℕ} (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (configuration : CyclicPhaseConfiguration sites (dyadicResolution level))
    (site : Fin sites) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    (rateDrift
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        configurationPhasorEmbedding configuration site).re =
      dyadicSparseRateGenerator sites level mobility beta K hmobility hbeta
        ((coordinateCosineAtom site).toPeriodicCoordinateFunction 4) configuration := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  unfold rateDrift dyadicSparseRateGenerator rateGenerator restrictPeriodicObservable
  rw [show
      ((∑ y,
          (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate
              configuration y •
            (configurationPhasorEmbedding y -
              configurationPhasorEmbedding configuration)) site).re =
        ∑ y,
          ((cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate
              configuration y •
            (configurationPhasorEmbedding y -
              configurationPhasorEmbedding configuration) site).re by
      simp]
  apply Finset.sum_congr rfl
  intro next _hnext
  simp only [Pi.sub_apply, Complex.smul_re, smul_eq_mul, Complex.sub_re,
    configurationPhasorEmbedding, phasePhasor_re,
    FiniteFourierPolynomial.toPeriodicCoordinateFunction,
    coordinateCosineAtom_eval, embedCyclicConfiguration]

/-- The imaginary part of the actual phasor rate drift is exactly the actual
sparse rate generator applied to the matching sine Fourier atom. -/
theorem dyadicPhasorRateDrift_apply_im
    {sites : ℕ} (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (configuration : CyclicPhaseConfiguration sites (dyadicResolution level))
    (site : Fin sites) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    (rateDrift
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        configurationPhasorEmbedding configuration site).im =
      dyadicSparseRateGenerator sites level mobility beta K hmobility hbeta
        ((coordinateSineAtom site).toPeriodicCoordinateFunction 4) configuration := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  unfold rateDrift dyadicSparseRateGenerator rateGenerator restrictPeriodicObservable
  rw [show
      ((∑ y,
          (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate
              configuration y •
            (configurationPhasorEmbedding y -
              configurationPhasorEmbedding configuration)) site).im =
        ∑ y,
          ((cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate
              configuration y •
            (configurationPhasorEmbedding y -
              configurationPhasorEmbedding configuration) site).im by
      simp]
  apply Finset.sum_congr rfl
  intro next _hnext
  simp only [Pi.sub_apply, Complex.smul_im, smul_eq_mul, Complex.sub_im,
    configurationPhasorEmbedding, phasePhasor_im,
    FiniteFourierPolynomial.toPeriodicCoordinateFunction,
    coordinateSineAtom_eval, embedCyclicConfiguration]

/-- At all sufficiently fine dyadic levels, the actual statewise phasor drift
is bounded by its explicit finite-Fourier image receipt. -/
theorem eventually_dyadicPhasorRateDrift_le
    {sites : ℕ} (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    ∀ᶠ level in atTop,
      ∀ configuration : CyclicPhaseConfiguration sites (dyadicResolution level),
        letI : NeZero (dyadicResolution level) :=
          ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
        ‖rateDrift
            (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
            configurationPhasorEmbedding configuration‖ ≤
          dyadicPhasorDriftLimitBound mobility beta K := by
  have hcos : ∀ᶠ level in atTop, ∀ site : Fin sites,
      ∀ configuration : CyclicPhaseConfiguration sites (dyadicResolution level),
        |dyadicSparseRateGenerator sites level mobility beta K hmobility hbeta
              ((coordinateCosineAtom site).toPeriodicCoordinateFunction 4) configuration -
            finiteFourierTotalizedOperatorPolynomial mobility beta
              (kuramotoEnergyPolynomial K) (coordinateCosineAtom site)
              (embedCyclicConfiguration configuration)| < 1 :=
    Filter.eventually_all.mpr fun site ↦
      actualDyadicSparseKuramotoGenerator_converges_to_finiteFourierImage
        mobility beta K hmobility hbeta (coordinateCosineAtom site) (by norm_num)
  have hsin : ∀ᶠ level in atTop, ∀ site : Fin sites,
      ∀ configuration : CyclicPhaseConfiguration sites (dyadicResolution level),
        |dyadicSparseRateGenerator sites level mobility beta K hmobility hbeta
              ((coordinateSineAtom site).toPeriodicCoordinateFunction 4) configuration -
            finiteFourierTotalizedOperatorPolynomial mobility beta
              (kuramotoEnergyPolynomial K) (coordinateSineAtom site)
              (embedCyclicConfiguration configuration)| < 1 :=
    Filter.eventually_all.mpr fun site ↦
      actualDyadicSparseKuramotoGenerator_converges_to_finiteFourierImage
        mobility beta K hmobility hbeta (coordinateSineAtom site) (by norm_num)
  filter_upwards [hcos, hsin] with level hcosLevel hsinLevel
  intro configuration
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  rw [pi_norm_le_iff_of_nonneg
    (dyadicPhasorDriftLimitBound_nonnegative mobility beta K)]
  intro site
  let cosineImage := finiteFourierTotalizedOperatorPolynomial mobility beta
    (kuramotoEnergyPolynomial K) (coordinateCosineAtom site)
  let sineImage := finiteFourierTotalizedOperatorPolynomial mobility beta
    (kuramotoEnergyPolynomial K) (coordinateSineAtom site)
  let cosineGenerator := dyadicSparseRateGenerator sites level mobility beta K
    hmobility hbeta ((coordinateCosineAtom site).toPeriodicCoordinateFunction 4) configuration
  let sineGenerator := dyadicSparseRateGenerator sites level mobility beta K
    hmobility hbeta ((coordinateSineAtom site).toPeriodicCoordinateFunction 4) configuration
  have hcosineImage :
      |cosineImage (embedCyclicConfiguration configuration)| ≤
        finiteFourierCoefficientL1 cosineImage :=
    abs_finiteFourier_eval_le_coefficientL1 _ _
  have hsineImage :
      |sineImage (embedCyclicConfiguration configuration)| ≤
        finiteFourierCoefficientL1 sineImage :=
    abs_finiteFourier_eval_le_coefficientL1 _ _
  have hcosineGenerator :
      |cosineGenerator| ≤ finiteFourierCoefficientL1 cosineImage + 1 := by
    have htriangle : |cosineGenerator| ≤
        |cosineGenerator - cosineImage (embedCyclicConfiguration configuration)| +
          |cosineImage (embedCyclicConfiguration configuration)| := by
      calc
        |cosineGenerator| =
            |(cosineGenerator - cosineImage (embedCyclicConfiguration configuration)) +
              cosineImage (embedCyclicConfiguration configuration)| := by ring_nf
        _ ≤ |cosineGenerator - cosineImage (embedCyclicConfiguration configuration)| +
            |cosineImage (embedCyclicConfiguration configuration)| :=
          abs_add_le _ _
    have herror := hcosLevel site configuration
    dsimp only [cosineGenerator, cosineImage] at herror ⊢
    linarith
  have hsineGenerator :
      |sineGenerator| ≤ finiteFourierCoefficientL1 sineImage + 1 := by
    have htriangle : |sineGenerator| ≤
        |sineGenerator - sineImage (embedCyclicConfiguration configuration)| +
          |sineImage (embedCyclicConfiguration configuration)| := by
      calc
        |sineGenerator| =
            |(sineGenerator - sineImage (embedCyclicConfiguration configuration)) +
              sineImage (embedCyclicConfiguration configuration)| := by ring_nf
        _ ≤ |sineGenerator - sineImage (embedCyclicConfiguration configuration)| +
            |sineImage (embedCyclicConfiguration configuration)| :=
          abs_add_le _ _
    have herror := hsinLevel site configuration
    dsimp only [sineGenerator, sineImage] at herror ⊢
    linarith
  have hsiteTerm :
      finiteFourierCoefficientL1 cosineImage + finiteFourierCoefficientL1 sineImage ≤
        ∑ other : Fin sites,
          (finiteFourierCoefficientL1
              (finiteFourierTotalizedOperatorPolynomial mobility beta
                (kuramotoEnergyPolynomial K) (coordinateCosineAtom other)) +
            finiteFourierCoefficientL1
              (finiteFourierTotalizedOperatorPolynomial mobility beta
                (kuramotoEnergyPolynomial K) (coordinateSineAtom other))) := by
    have hsingle := Finset.single_le_sum
      (s := Finset.univ)
      (f := fun other : Fin sites ↦
        finiteFourierCoefficientL1
            (finiteFourierTotalizedOperatorPolynomial mobility beta
              (kuramotoEnergyPolynomial K) (coordinateCosineAtom other)) +
          finiteFourierCoefficientL1
            (finiteFourierTotalizedOperatorPolynomial mobility beta
              (kuramotoEnergyPolynomial K) (coordinateSineAtom other)))
      (fun other _hother ↦
        add_nonneg (finiteFourierCoefficientL1_nonnegative _)
          (finiteFourierCoefficientL1_nonnegative _))
      (Finset.mem_univ site)
    simpa [cosineImage, sineImage] using hsingle
  calc
    ‖rateDrift
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        configurationPhasorEmbedding configuration site‖ ≤
      |(rateDrift
          (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
          configurationPhasorEmbedding configuration site).re| +
        |(rateDrift
          (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
          configurationPhasorEmbedding configuration site).im| :=
      Complex.norm_le_abs_re_add_abs_im _
    _ = |cosineGenerator| + |sineGenerator| := by
      rw [dyadicPhasorRateDrift_apply_re, dyadicPhasorRateDrift_apply_im]
    _ ≤ (finiteFourierCoefficientL1 cosineImage + 1) +
        (finiteFourierCoefficientL1 sineImage + 1) :=
      add_le_add hcosineGenerator hsineGenerator
    _ ≤ dyadicPhasorDriftLimitBound mobility beta K := by
      unfold dyadicPhasorDriftLimitBound
      dsimp only [cosineImage, sineImage] at hsiteTerm ⊢
      linarith

/-- Norm of the actual statewise dyadic phasor rate drift, packaged for a
finite-prefix bound. -/
def dyadicPhasorRateDriftNorm {sites : ℕ} (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (configuration : CyclicPhaseConfiguration sites (dyadicResolution level)) : ℝ := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  exact ‖rateDrift
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
    configurationPhasorEmbedding configuration‖

/-- The actual phasor rate drift is uniformly bounded over every dyadic level
and stored configuration.  This is proved from the actual scalar rate
generators and their cosine/sine Fourier images, with the finite coarse prefix
bounded by an explicit finite sum. -/
theorem exists_uniform_dyadicPhasorRateDrift_bound
    {sites : ℕ} (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta) :
    ∃ bound : ℝ, 0 ≤ bound ∧
      ∀ level (configuration :
          CyclicPhaseConfiguration sites (dyadicResolution level)),
        letI : NeZero (dyadicResolution level) :=
          ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
        ‖rateDrift
            (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
            configurationPhasorEmbedding configuration‖ ≤ bound := by
  have htail := eventually_dyadicPhasorRateDrift_le
    mobility beta K hmobility hbeta
  rw [eventually_atTop] at htail
  obtain ⟨cutoff, htail⟩ := htail
  let PrefixState := Σ index : Fin cutoff,
    CyclicPhaseConfiguration sites (dyadicResolution index.1)
  let prefixBound : ℝ := ∑ state : PrefixState,
    dyadicPhasorRateDriftNorm state.1.1 mobility beta K hmobility hbeta state.2
  let bound := max (dyadicPhasorDriftLimitBound mobility beta K) prefixBound
  have hprefixNonnegative : 0 ≤ prefixBound := by
    unfold prefixBound
    exact Finset.sum_nonneg fun _ _ ↦ norm_nonneg _
  refine ⟨bound, le_trans hprefixNonnegative (le_max_right _ _), ?_⟩
  intro level configuration
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  by_cases hlevel : cutoff ≤ level
  · exact (htail level hlevel configuration).trans (le_max_left _ _)
  · have hlevelLt : level < cutoff := Nat.lt_of_not_ge hlevel
    let index : Fin cutoff := ⟨level, hlevelLt⟩
    let state : PrefixState := ⟨index, configuration⟩
    have hstate : state ∈ (Finset.univ : Finset PrefixState) := Finset.mem_univ state
    have hterm :
        dyadicPhasorRateDriftNorm state.1.1 mobility beta K hmobility hbeta state.2 ≤
          prefixBound := by
      unfold prefixBound
      have hsingle := Finset.single_le_sum
        (s := Finset.univ)
        (f := fun other : PrefixState ↦
          dyadicPhasorRateDriftNorm other.1.1 mobility beta K hmobility hbeta other.2)
        (fun other _hother ↦ by
          unfold dyadicPhasorRateDriftNorm
          exact norm_nonneg _)
        hstate
      simpa using hsingle
    have hcurrent :
        ‖rateDrift
            (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
            configurationPhasorEmbedding configuration‖ ≤ prefixBound := by
      simpa [dyadicPhasorRateDriftNorm, state, index] using hterm
    exact hcurrent.trans (le_max_right _ _)

def node_dyadicKuramotoLocalCharacteristics : NodeMeta :=
  { decl := ``exists_uniform_dyadicPhasorRateDrift_bound
    rung := 0
    kind := .proven
    root := .unrooted
    title := "DYADIC KURAMOTO LOCAL CHARACTERISTICS: coupling L1 controls energy and supported rates; exact two-neighbor enumeration yields a canonical diffusion-scaled clock, a uniform actual-chain phasor bracket density, and a uniform statewise phasor drift bound derived through actual cosine/sine Fourier generator images"
    paper := "Finite Kuramoto energy, exact cyclic support, thermal edge rates, seam-safe phasor geometry, and finite-Fourier generator convergence; no process, predictability, tightness, or convergence inferred" }

def dyadicKuramotoLocalCharacteristicsScope : String :=
  "actual positive-temperature dyadic cyclicGridSparseKuramotoRates; global coupling-L1 energy bound; supported thermal rate <= rateScale/mesh^2; outgoing rate <= 2*sites*rateScale/mesh^2 by exact neighbor enumeration; canonical strict clock frequency=((2*sites+1)*rateScale)/mesh^2; exact level-independent frequency*mesh^2; actual statewise phasor rate-squared-increment <= 2*sites*rateScale including zero sites; exact cosine/sine generator coordinate identities and a uniform all-level statewise phasor rate-drift bound derived from finite-Fourier images plus a finite coarse prefix; no clocked process, filtration, predictable drift, stopping-time estimate, tightness, or process convergence"

end

end DyadicKuramotoLocalCharacteristics

end Foundation.Rung0
