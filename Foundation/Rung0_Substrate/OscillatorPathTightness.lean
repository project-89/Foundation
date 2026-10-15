import Foundation.Rung0_Substrate.OscillatorProcessLimit
import Foundation.Rung0_Substrate.FiniteGridDynkinMartingale
import Mathlib.MeasureTheory.Measure.Prokhorov
import Mathlib.Analysis.Normed.Group.Uniform

/-!
# Polygonal oscillator paths and the tightness-to-convergence seam

The finite Dynkin theorem lives on finite words, while the weak-limit theorem lives on one common
topological path space.  This module supplies two pieces of that missing seam.

First, `polygonalInterpolation` embeds any finite vector-valued word in a continuous ambient path.
The construction is global (a finite sum of clipped ramps), agrees exactly with the first and last
samples, and has a deterministic modulus controlled by the word's total variation.  For cyclic
oscillators the intended vector carrier is the complex phasor embedding; chordal interpolation is
an ambient approximation and is not claimed to remain on the circle between sample times.

Second, `TightIdentifiedUniqueCertificate` replaces the compact-carrier premise of
`WeakProcessLimitCertificate` by genuine uniform tightness.  Prokhorov compactness then constructs
the carrier, so tightness plus cluster-law identification plus uniqueness implies convergence of
the complete law sequence.

This module does not prove that the oscillator path laws are tight.  In particular, the deterministic
total-variation estimate is far too coarse for a diffusive chain: the missing stochastic input is a
high-probability temporal-modulus estimate (or an equivalent Aldous/Kolmogorov criterion).  No
Poisson clock, cadlag interpolation, Brownian motion, SDE, or process convergence is inferred.
-/

namespace Foundation.Rung0

open Foundation.Meta
open Filter MeasureTheory Set
open scoped BigOperators Topology

namespace OscillatorPathTightness

noncomputable section

open FiniteOscillatorFluctuationTheorem

/-! ## A continuous finite-word interpolation -/

/-- The clipped unit ramp: zero before `0`, linear on `[0,1]`, and one after `1`. -/
def unitRamp (time : ℝ) : ℝ := max 0 (min 1 time)

@[simp]
theorem unitRamp_zero : unitRamp 0 = 0 := by simp [unitRamp]

@[simp]
theorem unitRamp_one : unitRamp 1 = 1 := by simp [unitRamp]

theorem unitRamp_of_nonpos {time : ℝ} (htime : time ≤ 0) : unitRamp time = 0 := by
  simp [unitRamp, htime, htime.trans zero_le_one]

theorem unitRamp_of_one_le {time : ℝ} (htime : 1 ≤ time) : unitRamp time = 1 := by
  simp [unitRamp, htime]

/-- Clipping to the unit interval is nonexpansive. -/
theorem unitRamp_lipschitz : LipschitzWith 1 unitRamp := by
  exact (LipschitzWith.id.const_min 1).const_max 0

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Total variation of the first `steps` edges of a total sample sequence. -/
def sampleTotalVariation (samples : ℕ → E) (steps : ℕ) : ℝ :=
  ∑ k ∈ Finset.range steps, ‖samples (k + 1) - samples k‖

/-- A global polygonal interpolation written as a finite sum of clipped ramps.  On the interval
`[0, steps]` this is the usual piecewise-linear interpolation; outside it is constant. -/
def polygonalValue (samples : ℕ → E) (steps : ℕ) (time : ℝ) : E :=
  samples 0 + ∑ k ∈ Finset.range steps,
    unitRamp (time - k) • (samples (k + 1) - samples k)

/-- The polygonal interpolation as a continuous map on the common real-time carrier. -/
def polygonalInterpolation (samples : ℕ → E) (steps : ℕ) : C(ℝ, E) where
  toFun := polygonalValue samples steps
  continuous_toFun := by
    apply Continuous.add continuous_const
    apply continuous_finsetSum
    intro k _hk
    exact ((unitRamp_lipschitz.continuous.comp
      (continuous_id.sub continuous_const)).smul continuous_const)

@[simp]
theorem polygonalValue_zero (samples : ℕ → E) (steps : ℕ) :
    polygonalValue samples steps 0 = samples 0 := by
  unfold polygonalValue
  have hzero : (∑ k ∈ Finset.range steps,
      unitRamp ((0 : ℝ) - k) • (samples (k + 1) - samples k)) = 0 := by
    apply Finset.sum_eq_zero
    intro k hk
    rw [unitRamp_of_nonpos]
    · simp
    · norm_num
  rw [hzero, add_zero]

@[simp]
theorem polygonalValue_endpoint (samples : ℕ → E) (steps : ℕ) :
    polygonalValue samples steps steps = samples steps := by
  unfold polygonalValue
  have hramp : ∀ k ∈ Finset.range steps,
      unitRamp ((steps : ℝ) - k) = 1 := by
    intro k hk
    apply unitRamp_of_one_le
    have hk' : k + 1 ≤ steps := Nat.succ_le_iff.mp (Finset.mem_range.mp hk)
    have hkreal : (k : ℝ) + 1 ≤ (steps : ℝ) := by exact_mod_cast hk'
    linarith
  have hsum :
      (∑ k ∈ Finset.range steps,
        unitRamp ((steps : ℝ) - k) • (samples (k + 1) - samples k)) =
      ∑ k ∈ Finset.range steps, (samples (k + 1) - samples k) := by
    apply Finset.sum_congr rfl
    intro k hk
    rw [hramp k hk, one_smul]
  rw [hsum]
  rw [Finset.sum_range_sub]
  abel

/-- Exact deterministic modulus bound for the interpolation.  It is intentionally expressed in
terms of total variation; stochastic tightness needs a sharper high-probability estimate. -/
theorem dist_polygonalValue_le_totalVariation_mul
    (samples : ℕ → E) (steps : ℕ) (s t : ℝ) :
    dist (polygonalValue samples steps s) (polygonalValue samples steps t) ≤
      sampleTotalVariation samples steps * dist s t := by
  have hramp (k : ℕ) :
      |unitRamp (s - k) - unitRamp (t - k)| ≤ dist s t := by
    have h := unitRamp_lipschitz.dist_le_mul (s - k) (t - k)
    simpa [Real.dist_eq, abs_sub_comm] using h
  rw [dist_eq_norm]
  simp only [polygonalValue, add_sub_add_left_eq_sub, ← Finset.sum_sub_distrib]
  calc
    ‖∑ k ∈ Finset.range steps,
        (unitRamp (s - k) • (samples (k + 1) - samples k) -
          unitRamp (t - k) • (samples (k + 1) - samples k))‖ ≤
        ∑ k ∈ Finset.range steps,
          ‖unitRamp (s - k) • (samples (k + 1) - samples k) -
            unitRamp (t - k) • (samples (k + 1) - samples k)‖ :=
      norm_sum_le _ _
    _ = ∑ k ∈ Finset.range steps,
          |unitRamp (s - k) - unitRamp (t - k)| *
            ‖samples (k + 1) - samples k‖ := by
      apply Finset.sum_congr rfl
      intro k _hk
      rw [← sub_smul, norm_smul, Real.norm_eq_abs]
    _ ≤ ∑ k ∈ Finset.range steps,
          dist s t * ‖samples (k + 1) - samples k‖ := by
      apply Finset.sum_le_sum
      intro k hk
      exact mul_le_mul_of_nonneg_right (hramp k) (norm_nonneg _)
    _ = sampleTotalVariation samples steps * dist s t := by
      unfold sampleTotalVariation
      rw [Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro k _hk
      ring

/-- The interpolation is globally Lipschitz with its finite-word total variation. -/
theorem polygonalInterpolation_lipschitz
    (samples : ℕ → E) (steps : ℕ) :
    LipschitzWith ⟨sampleTotalVariation samples steps,
      Finset.sum_nonneg fun _ _ ↦ norm_nonneg _⟩
      (polygonalInterpolation samples steps) := by
  apply LipschitzWith.of_dist_le_mul
  intro s t
  change dist (polygonalValue samples steps s) (polygonalValue samples steps t) ≤
    sampleTotalVariation samples steps * dist s t
  exact dist_polygonalValue_le_totalVariation_mul samples steps s t

/-! ## Existing finite paths and cyclic phasor paths -/

/-- Extend an existing finite word constantly after its terminal sample. -/
def finitePathSamples {steps : ℕ} (path : FinitePath E steps) (k : ℕ) : E :=
  path ⟨min k steps, Nat.lt_succ_of_le (Nat.min_le_right k steps)⟩

omit [NormedAddCommGroup E] [NormedSpace ℝ E] in
@[simp]
theorem finitePathSamples_of_le {steps : ℕ} (path : FinitePath E steps)
    (k : ℕ) (hk : k ≤ steps) :
    finitePathSamples path k = path ⟨k, Nat.lt_succ_of_le hk⟩ := by
  apply congrArg path
  apply Fin.ext
  simp [Nat.min_eq_left hk]

/-- The common continuous interpolation of a Foundation finite path. -/
def finitePathPolygonalInterpolation {steps : ℕ} (path : FinitePath E steps) : C(ℝ, E) :=
  polygonalInterpolation (finitePathSamples path) steps

@[simp]
theorem finitePathPolygonalInterpolation_zero {steps : ℕ} (path : FinitePath E steps) :
    finitePathPolygonalInterpolation path 0 = path 0 := by
  change polygonalValue (finitePathSamples path) steps 0 = path 0
  rw [polygonalValue_zero]
  rfl

@[simp]
theorem finitePathPolygonalInterpolation_endpoint {steps : ℕ} (path : FinitePath E steps) :
    finitePathPolygonalInterpolation path steps = path (Fin.last steps) := by
  change polygonalValue (finitePathSamples path) steps steps = path (Fin.last steps)
  rw [polygonalValue_endpoint]
  apply congrArg path
  apply Fin.ext
  simp

open FinitePhaseGridGeneratorConsistency

/-- Embed one cyclic phase configuration as its unit complex phasors.  Chordal interpolation in
this ambient vector space is continuous across the `0 = 2*pi` seam. -/
def cyclicPhasorConfiguration {sites resolution : ℕ}
    (configuration : CyclicPhaseConfiguration sites resolution) : Fin sites → ℂ :=
  fun i ↦ Complex.exp (Complex.I * cyclicPhaseValue resolution (configuration i))

/-- Continuous ambient phasor interpolation of an existing finite cyclic-oscillator word. -/
def cyclicFinitePathInterpolation {sites resolution steps : ℕ}
    (path : FinitePath (CyclicPhaseConfiguration sites resolution) steps) :
    C(ℝ, Fin sites → ℂ) :=
  finitePathPolygonalInterpolation
    (fun k ↦ cyclicPhasorConfiguration (path k))

@[simp]
theorem cyclicFinitePathInterpolation_zero {sites resolution steps : ℕ}
    (path : FinitePath (CyclicPhaseConfiguration sites resolution) steps) :
    cyclicFinitePathInterpolation path 0 = cyclicPhasorConfiguration (path 0) := by
  simp [cyclicFinitePathInterpolation]

@[simp]
theorem cyclicFinitePathInterpolation_endpoint {sites resolution steps : ℕ}
    (path : FinitePath (CyclicPhaseConfiguration sites resolution) steps) :
    cyclicFinitePathInterpolation path steps =
      cyclicPhasorConfiguration (path (Fin.last steps)) := by
  simp [cyclicFinitePathInterpolation]

/-! ## Tightness constructs the compact law carrier -/

/-- The honest probabilistic input after a common interpolation has been built.  Unlike
`WeakProcessLimitCertificate`, this record asks for tightness of the actual law family and lets
Prokhorov's theorem construct the compact carrier. -/
structure TightIdentifiedUniqueCertificate
    (Path : Type*) [TopologicalSpace Path] [MeasurableSpace Path] [T2Space Path]
    [BorelSpace Path]
    (laws : ℕ → ProbabilityMeasure Path) (limit : ProbabilityMeasure Path) where
  laws_tight : IsTightMeasureSet
    {((μ : ProbabilityMeasure Path) : Measure Path) | μ ∈ Set.range laws}
  solvesLimitProblem : ProbabilityMeasure Path → Prop
  cluster_solvesLimitProblem :
    ∀ μ, MapClusterPt μ atTop laws → solvesLimitProblem μ
  unique_limitProblem_solution :
    ∀ μ, solvesLimitProblem μ → μ = limit

/-- Tightness, cluster-law identification, and uniqueness construct the compact certificate used
by the existing full-sequence weak-limit theorem. -/
def TightIdentifiedUniqueCertificate.toWeakProcessLimitCertificate
    {Path : Type*} [TopologicalSpace Path] [MeasurableSpace Path] [T2Space Path]
    [BorelSpace Path]
    {laws : ℕ → ProbabilityMeasure Path} {limit : ProbabilityMeasure Path}
    (certificate : TightIdentifiedUniqueCertificate Path laws limit) :
    OscillatorProcessLimit.WeakProcessLimitCertificate Path laws limit where
  compactCarrier := closure (Set.range laws)
  compactCarrier_isCompact :=
    isCompact_closure_of_isTightMeasureSet certificate.laws_tight
  eventually_mem_compactCarrier :=
    Filter.Eventually.of_forall fun level ↦ subset_closure (Set.mem_range_self level)
  solvesLimitProblem := certificate.solvesLimitProblem
  cluster_solvesLimitProblem := by
    intro μ _hμ hcluster
    exact certificate.cluster_solvesLimitProblem μ hcluster
  unique_limitProblem_solution := by
    intro μ _hμ hsolves
    exact certificate.unique_limitProblem_solution μ hsolves

/-- The full path-law sequence converges once the three genuinely probabilistic obligations are
provided: tightness, identification of every cluster law, and uniqueness. -/
theorem TightIdentifiedUniqueCertificate.tendsto
    {Path : Type*} [TopologicalSpace Path] [MeasurableSpace Path] [T2Space Path]
    [BorelSpace Path]
    {laws : ℕ → ProbabilityMeasure Path} {limit : ProbabilityMeasure Path}
    (certificate : TightIdentifiedUniqueCertificate Path laws limit) :
    Tendsto laws atTop (𝓝 limit) :=
  certificate.toWeakProcessLimitCertificate.tendsto

def node_oscillatorPathTightnessSeam : NodeMeta :=
  { decl := ``TightIdentifiedUniqueCertificate.tendsto
    rung := 0
    kind := .proven
    root := .mathematics
    imports := ["receipt: OscillatorPathTightness.TightIdentifiedUniqueCertificate"]
    title := "OSCILLATOR PATH-LAW SEAM: polygonal finite-word interpolation is continuous with an exact variation modulus, and tightness plus cluster identification plus uniqueness forces weak convergence"
    paper := "Prokhorov compact-carrier construction; actual stochastic tightness remains an explicit obligation" }

def oscillatorPathTightnessScope : String :=
  "continuous ambient polygonal interpolation with exact endpoints and total-variation modulus; Prokhorov conversion from actual uniform tightness to compact law carrier; no proof that dyadic oscillator laws are tight, no Poisson clock, no cadlag law, no Brownian/SDE construction, and no process convergence without explicit tightness/identification/uniqueness receipts"

end

end OscillatorPathTightness

end Foundation.Rung0
