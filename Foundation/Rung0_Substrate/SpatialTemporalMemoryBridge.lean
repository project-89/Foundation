import Foundation.Rung0_Substrate.FiniteTorusPowerEnvelope
import Foundation.Meta
import Foundation.Rung0_Substrate.NestedDepth
import Foundation.Rung0_Substrate.PersistenceQualifiedRichness
import Foundation.Rung0_Substrate.PowerLawMemoryHorizon
import Foundation.Rung0_Substrate.VortexMarginality

/-!
# Typed spatial--temporal memory bridge

This module prevents a useful scaling story from becoming an illicit identification.

The spatial exponent `eta`, dynamic exponent `z`, temporal exponent `alpha`, finite persistence
horizon, connected task signal, structural NPD, effective rank, and protected semantic rank are
represented by different types.  Their bridges are explicit receipts:

* `SpatialDynamicTemporalLaw` records, rather than derives, the dynamic-scaling premise
  `alpha = eta / z`;
* `PowerLawTemporalReceipt` records a lower temporal carrier envelope;
* `TaskReadabilityBridge` records that a null-subtracted, nonnegative task signal can recover a
  fixed fraction of that carrier signal.

Conditional on all three, `joint_scaling_yields_unbounded_connectedTaskSignalHorizon` proves
divergence of an idealized family of finite connected-signal horizons when `eta <= z`.  It does
**not** prove finite device capacity, BKT dynamics, semantic memory, protected-rank growth, or that
NPD creates a readout.  The final non-injectivity theorem proves why the task bridge cannot be
omitted: identical carrier coordinates can carry different task signals.
-/

namespace Foundation.Rung0.SpatialTemporalMemoryBridge

open Filter
open Foundation.Rung0
open Foundation.Meta
open Foundation.Rung0.PowerLawMemoryHorizon
open Foundation.Rung0.PersistenceQualifiedRichness

noncomputable section

/-! ## Distinct physical and operational coordinates -/

/-- Equal-time spatial algebraic-decay exponent. -/
structure SpatialDecayExponent where
  value : ℝ
deriving DecidableEq

/-- Dynamic finite-size-scaling exponent in `tau(L) ~ L^z`. -/
structure DynamicExponent where
  value : ℝ
deriving DecidableEq

/-- Bare lattice control such as `beta = K/D`. -/
structure BareCoupling where
  value : ℝ
deriving DecidableEq

/-- Renormalized stiffness read by helicity response.  It is not the bare coupling. -/
structure RenormalizedStiffness where
  value : ℝ
deriving DecidableEq

/-- Temporal algebraic-decay exponent. -/
structure TemporalDecayExponent where
  value : ℝ
deriving DecidableEq

/-- A task-facing connected signal with its null baseline exposed.  Nonnegativity is a receipt about
the *null-subtracted* signal, not an assumption that raw accuracy/fidelity is additive memory. -/
structure ConnectedTaskSignal where
  observed : ℕ → ℝ
  nullBaseline : ℕ → ℝ
  connected_nonneg : ∀ k, 0 ≤ observed k - nullBaseline k

/-- The connected/null-subtracted task signal. -/
def connectedTaskSignalValue (task : ConnectedTaskSignal) (k : ℕ) : ℝ :=
  task.observed k - task.nullBaseline k

theorem connectedTaskSignalValue_nonneg (task : ConnectedTaskSignal) (k : ℕ) :
    0 ≤ connectedTaskSignalValue task k :=
  task.connected_nonneg k

/-- A nonnegative physical persistence carrier. -/
structure TemporalCarrier where
  kernel : ℕ → ℝ
  kernel_nonneg : ∀ k, 0 ≤ kernel k

/-- The dynamic-scaling relation is an explicit scientific premise, not a theorem of the Green
kernel or of BKT statics. -/
structure SpatialDynamicTemporalLaw where
  spatial : SpatialDecayExponent
  dynamic : DynamicExponent
  temporal : TemporalDecayExponent
  spatial_nonneg : 0 ≤ spatial.value
  dynamic_pos : 0 < dynamic.value
  temporal_nonneg : 0 ≤ temporal.value
  scaling : temporal.value = spatial.value / dynamic.value

/-- A measured/assumed temporal carrier lower envelope. -/
structure PowerLawTemporalReceipt
    (carrier : TemporalCarrier) (temporal : TemporalDecayExponent) where
  amplitude : ℝ
  amplitude_nonneg : 0 ≤ amplitude
  exponent_nonneg : 0 ≤ temporal.value
  lower : ∀ k,
    powerLawKernel amplitude temporal.value k ≤ carrier.kernel k

/-- A readout bridge says how much of the carrier is operationally readable by a task.  This is
the premise that carrier autocorrelation alone cannot supply. -/
structure TaskReadabilityBridge (carrier : TemporalCarrier) (task : ConnectedTaskSignal) where
  gain : ℝ
  gain_nonneg : 0 ≤ gain
  readable : ∀ k, gain * carrier.kernel k ≤ connectedTaskSignalValue task k

def carrierHorizon (carrier : TemporalCarrier) (N : ℕ) : TemporalHorizon :=
  ⟨memoryHorizon carrier.kernel N⟩

def connectedTaskSignalHorizon (task : ConnectedTaskSignal) (N : ℕ) : TemporalHorizon :=
  ⟨memoryHorizon (connectedTaskSignalValue task) N⟩

theorem temporal_exponent_le_one
    (law : SpatialDynamicTemporalLaw)
    (hspatial_dynamic : law.spatial.value ≤ law.dynamic.value) :
    law.temporal.value ≤ 1 := by
  rw [law.scaling]
  exact (div_le_one law.dynamic_pos).2 hspatial_dynamic

/-! ## The vortex marginality value has a typed, non-bare role -/

/-- A receipt that the *renormalized stiffness coordinate* makes the canonical vortex free energy
marginal at one nontrivial separation.  Nothing here identifies it with `BareCoupling`. -/
structure VortexMarginalityReceipt where
  coreRadius : ℝ
  separation : ℝ
  stiffness : RenormalizedStiffness
  coreRadius_pos : 0 < coreRadius
  coreRadius_lt_separation : coreRadius < separation
  freeEnergy_zero :
    vortexFreeEnergy stiffness.value separation coreRadius = 0

/-- Reuse the canonical vortex-marginality uniqueness theorem in its correct role: a supplied
marginal *renormalized stiffness* is `2/pi`.  The absent bare-to-renormalized bridge is deliberate. -/
theorem marginalStiffness_eq_two_over_pi (receipt : VortexMarginalityReceipt) :
    receipt.stiffness.value = 2 / Real.pi := by
  exact ((vortex_marginality receipt.coreRadius_pos
    receipt.coreRadius_lt_separation).2.2.2).mp receipt.freeEnergy_zero

/-- A carrier power envelope yields an exact finite-cutoff lower bound on carrier persistence. -/
theorem carrierHorizon_power_lower
    {carrier : TemporalCarrier} {temporal : TemporalDecayExponent}
    (receipt : PowerLawTemporalReceipt carrier temporal) (N : ℕ) :
    receipt.amplitude * (N : ℝ) / (N : ℝ) ^ temporal.value ≤
      (carrierHorizon carrier N).value := by
  exact (powerLaw_memoryHorizon_lower receipt.amplitude_nonneg
    receipt.exponent_nonneg N).trans
      (memoryHorizon_le_of_pointwise receipt.lower N)

/-- The readout receipt transports a physical power envelope to a null-subtracted task-signal
finite horizon. -/
theorem connectedTaskSignalHorizon_power_lower
    {carrier : TemporalCarrier} {task : ConnectedTaskSignal}
    {temporal : TemporalDecayExponent}
    (receipt : PowerLawTemporalReceipt carrier temporal)
    (bridge : TaskReadabilityBridge carrier task) (N : ℕ) :
    (bridge.gain * receipt.amplitude) * (N : ℝ) /
        (N : ℝ) ^ temporal.value ≤ (connectedTaskSignalHorizon task N).value := by
  have hpointwise : ∀ k,
      powerLawKernel (bridge.gain * receipt.amplitude) temporal.value k ≤
        connectedTaskSignalValue task k := by
    intro k
    calc
      powerLawKernel (bridge.gain * receipt.amplitude) temporal.value k =
          bridge.gain * powerLawKernel receipt.amplitude temporal.value k := by
        simp only [powerLawKernel]
        ring
      _ ≤ bridge.gain * carrier.kernel k :=
        mul_le_mul_of_nonneg_left (receipt.lower k) bridge.gain_nonneg
      _ ≤ connectedTaskSignalValue task k := bridge.readable k
  exact (powerLaw_memoryHorizon_lower
    (mul_nonneg bridge.gain_nonneg receipt.amplitude_nonneg)
    receipt.exponent_nonneg N).trans
      (memoryHorizon_le_of_pointwise hpointwise N)

/-- Conditional composition of spatial scaling, dynamic scaling, carrier persistence, and task
readability.  The conclusion concerns an unbounded *family of cutoffs*; it is not a claim of
unbounded capacity in a fixed finite substrate. -/
theorem joint_scaling_yields_unbounded_connectedTaskSignalHorizon
    {carrier : TemporalCarrier} {task : ConnectedTaskSignal}
    (law : SpatialDynamicTemporalLaw)
    (receipt : PowerLawTemporalReceipt carrier law.temporal)
    (bridge : TaskReadabilityBridge carrier task)
    (hspatial_dynamic : law.spatial.value ≤ law.dynamic.value)
    (hamplitude : 0 < receipt.amplitude) (hgain : 0 < bridge.gain) :
    Tendsto (fun N => (connectedTaskSignalHorizon task N).value) atTop atTop := by
  have hpower : Tendsto
      (memoryHorizon
        (powerLawKernel (bridge.gain * receipt.amplitude) law.temporal.value))
      atTop atTop :=
    powerLaw_memoryHorizon_tendsto_atTop (mul_pos hgain hamplitude)
      (temporal_exponent_le_one law hspatial_dynamic)
  apply tendsto_atTop_mono (fun N => ?_) hpower
  have hpointwise : ∀ k,
      powerLawKernel (bridge.gain * receipt.amplitude) law.temporal.value k ≤
        connectedTaskSignalValue task k := by
    intro k
    calc
      powerLawKernel (bridge.gain * receipt.amplitude) law.temporal.value k =
          bridge.gain * powerLawKernel receipt.amplitude law.temporal.value k := by
        simp only [powerLawKernel]
        ring
      _ ≤ bridge.gain * carrier.kernel k :=
        mul_le_mul_of_nonneg_left (receipt.lower k) bridge.gain_nonneg
      _ ≤ connectedTaskSignalValue task k := bridge.readable k
  exact memoryHorizon_le_of_pointwise hpointwise N

/-! ## NPD and rank stay orthogonal to the scaling bridge -/

/-- Embed the canonical structural NPD recursion into its typed coordinate. -/
def recursivePhaseDepthOfNPD (components : ℕ → ℕ) (nodes : ℕ) : RecursivePhaseDepth :=
  ⟨npd components nodes⟩

theorem recursivePhaseDepthOfNPD_le
    (components : ℕ → ℕ) (hcomponents : ∀ n, components n ≤ n) (nodes : ℕ) :
    (recursivePhaseDepthOfNPD components nodes).value ≤ nodes :=
  npd_le components hcomponents nodes

/-- Full observation record with every disputed coordinate kept in its own type. -/
structure CriticalMemoryCoordinates where
  bareCoupling : BareCoupling
  renormalizedStiffness : RenormalizedStiffness
  spatialDecay : SpatialDecayExponent
  dynamicExponent : DynamicExponent
  temporalDecay : TemporalDecayExponent
  temporalHorizon : TemporalHorizon
  recursivePhaseDepth : RecursivePhaseDepth
  effectiveRank : EffectiveRank
  protectedRank : ProtectedRank
  connectedTaskSignal : ConnectedTaskSignal

/-- Everything observable about the carrier in this interface, excluding task readability. -/
structure CarrierCoordinates where
  bareCoupling : BareCoupling
  renormalizedStiffness : RenormalizedStiffness
  spatialDecay : SpatialDecayExponent
  dynamicExponent : DynamicExponent
  temporalDecay : TemporalDecayExponent
  temporalHorizon : TemporalHorizon
  recursivePhaseDepth : RecursivePhaseDepth
  effectiveRank : EffectiveRank
  protectedRank : ProtectedRank

def forgetConnectedTaskSignal (observation : CriticalMemoryCoordinates) : CarrierCoordinates where
  bareCoupling := observation.bareCoupling
  renormalizedStiffness := observation.renormalizedStiffness
  spatialDecay := observation.spatialDecay
  dynamicExponent := observation.dynamicExponent
  temporalDecay := observation.temporalDecay
  temporalHorizon := observation.temporalHorizon
  recursivePhaseDepth := observation.recursivePhaseDepth
  effectiveRank := observation.effectiveRank
  protectedRank := observation.protectedRank

/-- **Task-readability obstruction.** Carrier coordinates do not determine a connected task signal. Two
records can agree on `eta`, `z`, `alpha`, temporal horizon, NPD, effective rank, and protected rank,
yet differ maximally at the first connected-signal sample.  Any theorem transporting critical carrier
persistence to an operational task signal therefore needs a readout premise such as
`TaskReadabilityBridge`. -/
theorem forgetConnectedTaskSignal_not_injective :
    ¬ Function.Injective forgetConnectedTaskSignal := by
  let carrier : CarrierCoordinates :=
    { bareCoupling := ⟨0⟩
      renormalizedStiffness := ⟨0⟩
      spatialDecay := ⟨0⟩
      dynamicExponent := ⟨1⟩
      temporalDecay := ⟨0⟩
      temporalHorizon := ⟨0⟩
      recursivePhaseDepth := ⟨0⟩
      effectiveRank := ⟨0⟩
      protectedRank := ⟨0⟩ }
  let zeroObservation : CriticalMemoryCoordinates :=
    { bareCoupling := carrier.bareCoupling
      renormalizedStiffness := carrier.renormalizedStiffness
      spatialDecay := carrier.spatialDecay
      dynamicExponent := carrier.dynamicExponent
      temporalDecay := carrier.temporalDecay
      temporalHorizon := carrier.temporalHorizon
      recursivePhaseDepth := carrier.recursivePhaseDepth
      effectiveRank := carrier.effectiveRank
      protectedRank := carrier.protectedRank
      connectedTaskSignal :=
        { observed := fun _ => 0
          nullBaseline := fun _ => 0
          connected_nonneg := fun _ => by norm_num } }
  let oneObservation : CriticalMemoryCoordinates :=
    { bareCoupling := carrier.bareCoupling
      renormalizedStiffness := carrier.renormalizedStiffness
      spatialDecay := carrier.spatialDecay
      dynamicExponent := carrier.dynamicExponent
      temporalDecay := carrier.temporalDecay
      temporalHorizon := carrier.temporalHorizon
      recursivePhaseDepth := carrier.recursivePhaseDepth
      effectiveRank := carrier.effectiveRank
      protectedRank := carrier.protectedRank
      connectedTaskSignal :=
        { observed := fun _ => 1
          nullBaseline := fun _ => 0
          connected_nonneg := fun _ => by norm_num } }
  intro hinjective
  have heq : zeroObservation = oneObservation := by
    apply hinjective
    rfl
  have hsample := congrArg
    (fun observation => connectedTaskSignalValue observation.connectedTaskSignal 0) heq
  norm_num [connectedTaskSignalValue, zeroObservation, oneObservation] at hsample

/-! ## Theorem-graph registration -/

def node_joint_scaling_yields_unbounded_connectedTaskSignalHorizon : NodeMeta :=
  { decl := ``joint_scaling_yields_unbounded_connectedTaskSignalHorizon
    rung := 0
    kind := .proven
    root := .unrooted
    imports := ["receipt: SpatialTemporalMemoryBridge.PowerLawTemporalReceipt"]
    title := "CONDITIONAL SPATIAL-TO-TASK HORIZON: supplied dynamic scaling, carrier lower envelope, and task-readability bridge yield unbounded cutoff horizons; not fixed-capacity or NPD-caused memory"
    paper := "SpatialTemporalMemoryBridge.lean; PowerLawMemoryHorizon.lean" }

end
end Foundation.Rung0.SpatialTemporalMemoryBridge
