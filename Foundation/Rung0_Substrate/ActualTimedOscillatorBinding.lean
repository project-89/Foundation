/-
Rung 0 — actual-system binding for the finite-horizon timed-word law.

`OscillatorContinuumRestingPoint.Parameters` already definitionally fixes one
dyadic state space, the actual cyclic sparse Kuramoto rates, their canonical
clock and uniformized kernel, the finite Gibbs initial distribution, and the
configuration-phasor embedding.  This module feeds exactly those definitions
into `TimedFiniteWordLaw`.

The result is still one finite-horizon timed-word law.  The imported endpoint
lemmas are deterministic statements under explicit support hypotheses; the
current API does not yet transport those hypotheses through the dependent
attachment mixture or expose fixed-step initial/terminal evaluation marginals.
Accordingly, no endpoint *law* is asserted here.  Nor is there a projective
family, independent-increment or restart theorem, cadlag carrier, predictable
quadratic variation, stopping-time bound, tightness, or process convergence.
-/
import Foundation.Rung0_Substrate.OscillatorContinuumRestingPoint
import Foundation.Rung0_Substrate.TimedFiniteWordLaw

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory ProbabilityTheory
open scoped NNReal

namespace ActualTimedOscillatorBinding

open ClockedFiniteWordLaw
open ClockedOscillatorIncrementBound
open OscillatorContinuumRestingPoint
open TimedFiniteWordLaw

noncomputable section

variable {ObservableMode : Type*} [Fintype ObservableMode]

/-- Timed words over the exact dyadic state space selected by `system`. -/
abbrev ActualTimedWord (system : Parameters ObservableMode) (level : ℕ) :=
  TimedFiniteWord (system.State level)

/-- The generic timed-word construction instantiated definitionally with the
same canonical clock frequency, finite Gibbs initial law, and actual
uniformized kernel already carried by the resting-point system. -/
noncomputable def actualTimedMeasure
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure (ActualTimedWord system level) :=
  timedFiniteWordMeasure (system.clockFrequencyNN level) duration
    (system.initial level) (system.kernel level)

instance actualTimedMeasure_isProbabilityMeasure
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    IsProbabilityMeasure (actualTimedMeasure system level duration) := by
  unfold actualTimedMeasure
  infer_instance

/-- Probability-measure packaging of the same actual finite-horizon law. -/
noncomputable def actualTimedProbabilityMeasure
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    ProbabilityMeasure (ActualTimedWord system level) :=
  ⟨actualTimedMeasure system level duration, inferInstance⟩

/-- Forgetting the auxiliary time points returns exactly the resting-point
system's joint Poisson-count / Gibbs-Markov word law. -/
theorem actualTimedMeasure_map_forgetTimes
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map TimedFiniteWordLaw.forgetTimes
        (actualTimedMeasure system level duration) =
      (system.wordPMF level duration).toMeasure := by
  simpa [actualTimedMeasure, OscillatorContinuumRestingPoint.Parameters.wordPMF] using
    (TimedFiniteWordLaw.timedFiniteWordMeasure_map_forgetTimes
      (system.clockFrequencyNN level) duration
      (system.initial level) (system.kernel level))

/-- The actual timed law's count marginal is the genuine Poisson law at the
same canonical clock frequency and horizon. -/
theorem actualTimedMeasure_map_count
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map TimedFiniteWordLaw.count
        (actualTimedMeasure system level duration) =
      poissonClockCountLaw (system.clockFrequencyNN level) duration := by
  simpa [actualTimedMeasure] using
    (TimedFiniteWordLaw.timedFiniteWordMeasure_map_count
      (system.clockFrequencyNN level) duration
      (system.initial level) (system.kernel level))

/-- Attaching auxiliary time points leaves the complete distribution of the
actual configuration-phasor skeleton's squared jump variation unchanged. -/
theorem actualTimedMeasure_map_phasorSquaredJumpVariation
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map (timedSquaredJumpVariation (system.phasor level))
        (actualTimedMeasure system level duration) =
      Measure.map
        (fun word : ClockedFiniteWord (system.State level) ↦
          pathSquaredJumpVariation (system.phasor level) word.2)
        (system.wordPMF level duration).toMeasure := by
  simpa [actualTimedMeasure, OscillatorContinuumRestingPoint.Parameters.wordPMF] using
    (TimedFiniteWordLaw.timedSquaredJumpVariation_map
      (system.clockFrequencyNN level) duration
      (system.initial level) (system.kernel level) (system.phasor level))

/-- Exact distribution transport under the actual timed law, together with
the already-derived level-independent canonical-clock bound on the skeleton
expectation.  No new timed integral identity or predictable quadratic
variation of a path process is asserted. -/
theorem actualTimed_phasorSquaredJumpVariation_transport_and_bound
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    (Measure.map (timedSquaredJumpVariation (system.phasor level))
          (actualTimedMeasure system level duration) =
        Measure.map
          (fun word : ClockedFiniteWord (system.State level) ↦
            pathSquaredJumpVariation (system.phasor level) word.2)
          (system.wordPMF level duration).toMeasure) ∧
      system.wordExpectedSquaredJumpVariation level duration ≤
        duration * system.clockConstant :=
  ⟨actualTimedMeasure_map_phasorSquaredJumpVariation system level duration,
    system.wordExpectedSquaredJumpVariation_le_clockConstant level duration⟩

def node_actualTimedOscillatorBinding : NodeMeta :=
  { decl := ``actualTimed_phasorSquaredJumpVariation_transport_and_bound
    rung := 0
    kind := .proven
    root := .unrooted
    title := "ACTUAL TIMED OSCILLATOR BINDING: the shared dyadic Kuramoto system's canonical clock, Gibbs initial law, actual kernel, and phasor embedding instantiate one finite-horizon timed-word probability law with exact forget/count marginals and transported skeleton squared-jump control"
    paper := "Finite-horizon timed-word binding only; no endpoint law or stochastic-process convergence claim" }

def actualTimedOscillatorBindingScope : String :=
  "same OscillatorContinuumRestingPoint.Parameters system; actual cyclic sparse Kuramoto rates through its canonical clock and kernel; same finite Gibbs initial law; finite-horizon auxiliary-labeled iid time points; exact forget-to-word and Poisson count marginals; exact configuration-phasor skeleton squared-jump distribution transport and duration*clockConstant bound; endpoint laws omitted because law-level support transport and fixed-step evaluation marginals are not yet exposed; no projective consistency, independent increments, Markov restart, cadlag carrier, predictable quadratic variation, stopping-time theorem, tightness, or process convergence"

end

end ActualTimedOscillatorBinding

end Foundation.Rung0
