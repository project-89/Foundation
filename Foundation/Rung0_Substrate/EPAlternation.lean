/-
Rung 0 (substrate) — source-level equilibrium-propagation alternation contract.

Directed gain may be active during an actuation slot, but every EP measurement slot
sets that gain to zero and uses the already-certified frozen measurement scheduler.
At zero gain the directed residual disappears exactly: the remaining vector field is
the direct flow of the symmetric coupling, hence minus one half of the Kuramoto energy
gradient.  Consequently, on every nominated measurement interval, the scheduled field
is pointwise identical to the never-actuated reciprocal field evaluated at the same
phase state.

The finite-temperature EP identity is carried only under its explicit differentiability
premise.  Reciprocity of a decoded mathematical snapshot is likewise an explicit
premise; no runtime adapter or buffer is certified here.

SCOPE.  These are legality and vector-field equalities only.  They prove no runtime
conformance, trajectory existence or uniqueness, convergence, settling accuracy,
learning performance, scientific result, or Living-Mind capability.
-/
import Foundation.Rung0_Substrate.FiniteTempEP
import Foundation.Rung0_Substrate.Cancellation
import Foundation.Rung0_Substrate.NonreciprocalFlow
import Foundation.Rung0_Substrate.EngineRuntimeBridge

namespace Foundation.Rung0

variable {n : ℕ}

/-- One source-level slot in an actuation/measurement schedule.  An actuation slot
carries an arbitrary directed gain and has EP off.  A measurement slot names the EP
measurement phase; its effective directed gain is fixed to zero below. -/
inductive EPAlternationSlot where
  | actuation (gain : ℝ)
  | measurement (phase : EPMeasurementPhase)

namespace EPAlternationSlot

/-- The gain seen by the source-level phase vector field in this slot. -/
def effectiveGain : EPAlternationSlot → ℝ
  | .actuation gain => gain
  | .measurement _ => 0

/-- The scheduler state present in a slot.  `none` records that EP is off during
actuation; measurement slots use the canonical frozen EP measurement state. -/
def measurementState : EPAlternationSlot → Option EPSchedulerState
  | .actuation _ => none
  | .measurement phase => some (epMeasurementState phase)

end EPAlternationSlot

/-- **INERT DIRECTED GAIN.**  At gain zero, the gain-controlled field is exactly
the direct flow of the symmetric coupling, which is exactly minus one half of the
Kuramoto energy gradient.  No reciprocity premise is needed: `symPart K` supplies
the never-actuated reciprocal comparison field. -/
theorem inert_gain_flow_eq_symmetric
    (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    gainControlledNonreciprocalFlow 0 K φ =
        directNonreciprocalFlow (symPart K) φ ∧
      directNonreciprocalFlow (symPart K) φ =
        (-1 / 2 : ℝ) • kuramotoGrad K φ := by
  constructor
  · rw [gainControlledNonreciprocalFlow, zero_smul, add_zero]
    exact (directNonreciprocalFlow_symPart_eq_neg_half_kuramotoGrad K φ).symm
  · exact directNonreciprocalFlow_symPart_eq_neg_half_kuramotoGrad K φ

/-- **EP MEASUREMENT LEGALITY UNDER AN INERT DIRECTED CHANNEL.**  For an explicitly
reciprocal decoded mathematical snapshot, a measurement slot has zero directed gain,
the canonical frozen scheduler invariant, the same field as the reciprocal system,
and the finite-temperature EP identity whenever its differentiability premise is
supplied.  The snapshot premise is mathematical data, not evidence about Rust bytes. -/
theorem ep_premises_of_inert
    {ι : Type*} [Fintype ι] [Nonempty ι]
    (snapshot : EngineEnergySnapshot (Fin n))
    (hreciprocal : snapshot.Reciprocal)
    (phase : EPMeasurementPhase) (φ : EuclideanSpace ℝ (Fin n))
    (β : ℝ) (u : ℝ → ι → ℝ) (u' L : ι → ℝ) (K₀ : ℝ)
    (hu : ∀ i, HasDerivAt (fun K => u K i) (u' i) K₀) :
    let slot := EPAlternationSlot.measurement phase
    slot.effectiveGain = 0 ∧
      slot.measurementState = some (epMeasurementState phase) ∧
      ((epMeasurementState phase).directedOverlayActive = false ∧
        (epMeasurementState phase).kSuccActive = false ∧
        ∀ block, (epMeasurementState phase).parameterAccess block = .frozen) ∧
      gainControlledNonreciprocalFlow slot.effectiveGain
          snapshot.toKuramotoMatrix φ =
        directNonreciprocalFlow snapshot.toKuramotoMatrix φ ∧
      gainControlledNonreciprocalFlow slot.effectiveGain
          snapshot.toKuramotoMatrix φ =
        (-1 / 2 : ℝ) • kuramotoGrad snapshot.toKuramotoMatrix φ ∧
      HasDerivAt (fun K => gibbsMeanOf β (u K) L)
        (-(deriv
          (fun lam => gibbsMeanOf β (fun i => u K₀ i - lam * L i) u') 0)) K₀ := by
  dsimp only [EPAlternationSlot.effectiveGain, EPAlternationSlot.measurementState]
  have hsym : symPart snapshot.toKuramotoMatrix = snapshot.toKuramotoMatrix := by
    funext i j
    simp only [symPart, EngineEnergySnapshot.toKuramotoMatrix]
    rw [hreciprocal j i]
    ring
  have hinert := inert_gain_flow_eq_symmetric snapshot.toKuramotoMatrix φ
  exact ⟨rfl, rfl, epMeasurementState_safe phase,
    hinert.1.trans (congrFun (congrArg directNonreciprocalFlow hsym) φ),
    hinert.1.trans hinert.2,
    finiteTempEP β u u' L K₀ hu⟩

/-- **INTERVAL-WISE NO-LEAK THEOREM.**  If every time in a nominated interval is
a measurement slot, then at every such time the scheduler is the canonical frozen
measurement state, directed gain is zero, and the scheduled field at the supplied
phase state equals the never-actuated reciprocal field.

Actuation slots outside the interval may carry arbitrary gains.  The conclusion is
pointwise vector-field equality, including at any phase-entry state supplied by
`phaseState`; it deliberately does not infer trajectory equality without separate
existence/uniqueness hypotheses. -/
theorem alternation_no_leak
    {τ : Type*} (schedule : τ → EPAlternationSlot) (interval : Set τ)
    (K : Fin n → Fin n → ℝ)
    (phaseState : τ → EuclideanSpace ℝ (Fin n))
    (hmeasurement : ∀ t ∈ interval, ∃ phase, schedule t = .measurement phase) :
    ∀ t ∈ interval, ∃ phase,
      schedule t = .measurement phase ∧
      (schedule t).effectiveGain = 0 ∧
      (schedule t).measurementState = some (epMeasurementState phase) ∧
      ((epMeasurementState phase).directedOverlayActive = false ∧
        (epMeasurementState phase).kSuccActive = false ∧
        ∀ block, (epMeasurementState phase).parameterAccess block = .frozen) ∧
      gainControlledNonreciprocalFlow (schedule t).effectiveGain K (phaseState t) =
        directNonreciprocalFlow (symPart K) (phaseState t) := by
  intro t ht
  obtain ⟨phase, hslot⟩ := hmeasurement t ht
  refine ⟨phase, hslot, ?_⟩
  rw [hslot]
  dsimp only [EPAlternationSlot.effectiveGain, EPAlternationSlot.measurementState]
  exact ⟨rfl, rfl, epMeasurementState_safe phase,
    (inert_gain_flow_eq_symmetric K (phaseState t)).1⟩

end Foundation.Rung0
