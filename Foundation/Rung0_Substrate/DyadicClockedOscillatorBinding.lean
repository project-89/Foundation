/-
Rung 0 — actual dyadic Kuramoto binding for the Poisson-clocked increment estimate.

The generic clocked theorem is useful only after its abstract embedding and
supported-jump premise are tied to the chain that Foundation actually defines.
This file supplies that tie.  Configurations are embedded coordinatewise as
unit phasors, so the product norm is the maximum chord displacement.  Exact
support of `cyclicGridSparseKuramotoRates` then reduces every positive-rate
transition to one cyclic successor/predecessor at one coordinate, including
the stored `2π -> 0` seam.

The resulting theorem is an actual-chain quadratic jump-variation estimate.
It does not prove a uniform bound on `clock.frequency * mesh^2`, predictable
drift control, an Aldous stopping-time modulus, tightness, or process
convergence.
-/
import Foundation.Rung0_Substrate.ClockedOscillatorIncrementBound

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory
open scoped BigOperators NNReal

namespace DyadicClockedOscillatorBinding

open FiniteMarkovThermodynamics
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseUniformization
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open ClockedOscillatorIncrementBound

noncomputable section

/-- The actual configuration embedding used for path increments: one unit
phasor per oscillator site, with the product/sup norm. -/
def configurationPhasorEmbedding {sites resolution : ℕ}
    (configuration : CyclicPhaseConfiguration sites resolution) : Fin sites → ℂ :=
  fun site => phasePhasor (cyclicPhaseValue resolution (configuration site))

/-- Every certified cyclic nearest-neighbor move changes one phasor coordinate
by at most one angular mesh.  The reverse orientation is reduced to the same
successor theorem by chord symmetry. -/
theorem configurationPhasorEmbedding_move_le_mesh
    {sites resolution : ℕ} [Nonempty (Fin sites)] (hresolution : 0 < resolution)
    {configuration next : CyclicPhaseConfiguration sites resolution}
    (hmove : CyclicNearestNeighborMove hresolution configuration next) :
    ‖configurationPhasorEmbedding next - configurationPhasorEmbedding configuration‖ ≤
      cyclicPhaseMesh resolution := by
  rw [pi_norm_le_iff_of_nonneg (cyclicPhaseMesh_positive hresolution).le]
  rintro coordinate
  simp only [Pi.sub_apply, configurationPhasorEmbedding]
  rcases hmove with ⟨site, _hne, hneighbor, hother⟩
  by_cases hcoordinate : coordinate = site
  · subst coordinate
    rcases hneighbor with hforward | hbackward
    · rw [hforward]
      change phaseChord _ _ ≤ _
      rw [phaseChord_symm]
      exact cyclicSucc_phaseChord_le hresolution (configuration site)
    · rw [hbackward]
      change phaseChord _ _ ≤ _
      exact cyclicSucc_phaseChord_le hresolution (next site)
  · rw [← hother coordinate hcoordinate]
    simpa using (cyclicPhaseMesh_positive hresolution).le

/-- Positive rate in Foundation's actual sparse cyclic chain is load-bearing:
it implies the exact one-coordinate cyclic move relation. -/
theorem cyclicGridSparseKuramotoRate_positive_implies_move
    {sites resolution : ℕ} [NeZero resolution]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    {configuration next : CyclicPhaseConfiguration sites resolution}
    (hpositive : 0 <
      (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate
        configuration next) :
    CyclicNearestNeighborMove (NeZero.pos resolution) configuration next := by
  by_contra hforbidden
  rw [cyclicGridSparseKuramotoRate_eq_zero_of_forbidden
    mobility beta K hmobility hbeta hforbidden] at hpositive
  exact (lt_irrefl 0) hpositive

/-- Every positive-rate transition of the actual dyadic Kuramoto chain has
configuration-phasor jump norm at most the dyadic angular mesh. -/
theorem dyadicCyclicGridSparseKuramoto_positiveRate_jump_le
    {sites : ℕ} [Nonempty (Fin sites)] (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    {configuration next :
      CyclicPhaseConfiguration sites (dyadicResolution level)}
    (hpositive : 0 <
      (letI : NeZero (dyadicResolution level) :=
        ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
       cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta).rate
        configuration next) :
    ‖configurationPhasorEmbedding next - configurationPhasorEmbedding configuration‖ ≤
      dyadicPhaseMesh level := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  unfold dyadicPhaseMesh
  exact configurationPhasorEmbedding_move_le_mesh
    (dyadicResolution_positive level)
    (cyclicGridSparseKuramotoRate_positive_implies_move
      mobility beta K hmobility hbeta hpositive)

/-- The still-missing diffusion-scale clock obligation, stated on an actual
chosen dyadic clock rather than hidden inside an asymptotic slogan. -/
def IsDiffusionScaledDyadicClock
    {sites : ℕ} (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (clock : Clock
      (letI : NeZero (dyadicResolution level) :=
        ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
       cyclicGridSparseKuramotoRates (sites := sites)
         (resolution := dyadicResolution level) mobility beta K hmobility hbeta))
    (bound : ℝ) : Prop :=
  clock.frequency * dyadicPhaseMesh level ^ 2 ≤ bound

/-- Instantiate the generic Poisson-clock theorem for Foundation's actual
dyadic sparse Kuramoto rates and the seam-safe configuration phasor embedding. -/
theorem dyadicKuramoto_poissonClockedExpectedSquaredJumpVariation_le
    {sites : ℕ} [Nonempty (Fin sites)] (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (clock : Clock
      (letI : NeZero (dyadicResolution level) :=
        ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
       cyclicGridSparseKuramotoRates (sites := sites)
         (resolution := dyadicResolution level) mobility beta K hmobility hbeta))
    (duration : ℝ≥0)
    (initial : StrictProbabilityDistribution
      (CyclicPhaseConfiguration sites (dyadicResolution level))) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    poissonClockedExpectedSquaredJumpVariation
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        clock duration initial configurationPhasorEmbedding ≤
      clock.frequency * duration * dyadicPhaseMesh level ^ 2 := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  apply poissonClockedExpectedSquaredJumpVariation_le
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
    clock duration initial configurationPhasorEmbedding
    (dyadicPhaseMesh level) (dyadicPhaseMesh_positive level)
  intro configuration next hpositive
  exact dyadicCyclicGridSparseKuramoto_positiveRate_jump_le
    level mobility beta K hmobility hbeta hpositive

/-- Once an actual chosen clock carries the separately named diffusion-scale
bound, the chain's expected quadratic jump variation is uniformly controlled
at that level.  This theorem does not manufacture the clock bound. -/
theorem dyadicKuramoto_poissonClockedExpectedSquaredJumpVariation_le_of_clockScaling
    {sites : ℕ} [Nonempty (Fin sites)] (level : ℕ)
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (clock : Clock
      (letI : NeZero (dyadicResolution level) :=
        ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
       cyclicGridSparseKuramotoRates (sites := sites)
         (resolution := dyadicResolution level) mobility beta K hmobility hbeta))
    (duration : ℝ≥0)
    (initial : StrictProbabilityDistribution
      (CyclicPhaseConfiguration sites (dyadicResolution level)))
    (bound : ℝ)
    (hscaling : IsDiffusionScaledDyadicClock
      level mobility beta K hmobility hbeta clock bound) :
    letI : NeZero (dyadicResolution level) :=
      ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
    poissonClockedExpectedSquaredJumpVariation
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        clock duration initial configurationPhasorEmbedding ≤
      duration * bound := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  have hmain := dyadicKuramoto_poissonClockedExpectedSquaredJumpVariation_le
    level mobility beta K hmobility hbeta clock duration initial
  have hscaled : duration * (clock.frequency * dyadicPhaseMesh level ^ 2) ≤
      duration * bound :=
    mul_le_mul_of_nonneg_left hscaling duration.coe_nonneg
  calc
    poissonClockedExpectedSquaredJumpVariation
        (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
        clock duration initial configurationPhasorEmbedding ≤
      clock.frequency * duration * dyadicPhaseMesh level ^ 2 := hmain
    _ = duration * (clock.frequency * dyadicPhaseMesh level ^ 2) := by ring
    _ ≤ duration * bound := hscaled

def node_dyadicClockedOscillatorBinding : NodeMeta :=
  { decl := ``dyadicKuramoto_poissonClockedExpectedSquaredJumpVariation_le
    rung := 0
    kind := .proven
    root := .unrooted
    title := "DYADIC CLOCKED OSCILLATOR BINDING: actual positive-rate sparse Kuramoto moves have seam-safe phasor jump at most one dyadic mesh, hence their Poisson-clocked expected quadratic jump variation is at most frequency times duration times mesh squared"
    paper := "Exact sparse support and phasor chord geometry; no path tightness or process convergence inferred" }

def dyadicClockedOscillatorBindingScope : String :=
  "actual dyadic cyclicGridSparseKuramotoRates; coordinate phasor embedding Fin sites -> Complex; every positive-rate move changes one coordinate with seam-safe chord at most dyadicPhaseMesh; genuine Poisson-clock expected squared jump variation bounded by frequency*duration*mesh^2; uniform diffusion clock scaling, predictable drift, stopping-time modulus, tightness, and process convergence remain open"

end

end DyadicClockedOscillatorBinding

end Foundation.Rung0
