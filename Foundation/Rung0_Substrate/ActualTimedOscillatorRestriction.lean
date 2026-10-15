/-
Rung 0 — actual-system specialization of finite-horizon timed-word restriction.

This file instantiates the raw restriction theorem on the exact state carrier
chosen by `OscillatorContinuumRestingPoint.Parameters`.  It does not claim
that the separately constructed actual measures at two horizons form a
projective family; proving that still requires marked-Poisson thinning and
Markov-prefix marginalization.
-/
import Foundation.Rung0_Substrate.ActualTimedOscillatorBinding
import Foundation.Rung0_Substrate.TimedFiniteWordRestriction

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory

namespace ActualTimedOscillatorRestriction

open ActualTimedOscillatorBinding
open OscillatorContinuumRestingPoint
open TimedFiniteWordLaw
open TimedFiniteWordRestriction

noncomputable section

variable {ObservableMode : Type*} [Fintype ObservableMode]

/-- Restriction is exactly projective on timed words over the actual dyadic
oscillator state selected by one resting-point system. -/
theorem actualTimed_restrictHorizon_restrictHorizon
    (system : Parameters ObservableMode) (level : ℕ)
    (larger smaller : ℝ) (timed : ActualTimedWord system level)
    (hsmall : smaller ≤ larger) :
    restrictHorizon smaller (restrictHorizon larger timed) =
      restrictHorizon smaller timed :=
  restrictHorizon_restrictHorizon larger smaller timed hsmall

/-- Below the retained horizon, restricting an actual timed word leaves its
evaluated oscillator state exactly unchanged. -/
theorem actualTimed_stateAt_restrictHorizon
    (system : Parameters ObservableMode) (level : ℕ)
    (horizon time : ℝ) (timed : ActualTimedWord system level)
    (htime : time ≤ horizon) :
    stateAt (restrictHorizon horizon timed) time = stateAt timed time :=
  stateAt_restrictHorizon horizon time timed htime

/-- Any measure on the actual timed-word carrier inherits the functorial
restrict-twice/restrict-once pushforward identity.  This deliberately does not
identify that arbitrary input measure with `actualTimedMeasure` at another
horizon. -/
theorem actualTimed_map_restrictHorizon_restrictHorizon
    (system : Parameters ObservableMode) (level : ℕ)
    (larger smaller : ℝ) (μ : Measure (ActualTimedWord system level))
    (hsmall : smaller ≤ larger) :
    Measure.map (restrictHorizon smaller)
        (Measure.map (restrictHorizon larger) μ) =
      Measure.map (restrictHorizon smaller) μ :=
  map_restrictHorizon_restrictHorizon larger smaller μ hsmall

def node_actualTimed_exactRestrictionProjectivity : NodeMeta :=
  { decl := ``actualTimed_restrictHorizon_restrictHorizon
    rung := 0
    kind := .proven
    root := .unrooted
    title := "ACTUAL TIMED OSCILLATOR RESTRICTION: the shared dyadic oscillator carrier inherits exact pathwise finite-horizon restriction projectivity"
    paper := "Carrier specialization only; no cross-horizon equality of actualTimedMeasure, independent increments, restart, or process-law claim" }

def actualTimedOscillatorRestrictionScope : String :=
  "exact pathwise restriction and below-horizon state preservation on the shared OscillatorContinuumRestingPoint state carrier; functorial pushforward identity for an arbitrary input measure; no proof that separately constructed actual timed laws are projectively consistent, no oscillator-state independent increments, no restart, cadlag process, tightness, or process convergence"

end

end ActualTimedOscillatorRestriction

end Foundation.Rung0
