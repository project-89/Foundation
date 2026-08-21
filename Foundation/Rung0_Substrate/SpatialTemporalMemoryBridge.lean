import Foundation.Rung0_Substrate.FiniteTorusPowerEnvelope
import Foundation.Rung0_Substrate.NestedDepth
import Foundation.Rung0_Substrate.PersistenceQualifiedRichness
import Foundation.Rung0_Substrate.PowerLawMemoryHorizon
import Foundation.Rung0_Substrate.VortexMarginality

/-!
# Typed spatial--temporal memory bridge

This module prevents a useful scaling story from becoming an illicit identification.

The spatial exponent `eta`, dynamic exponent `z`, temporal exponent `alpha`, finite persistence
horizon, task readout, structural NPD, effective rank, and protected semantic rank are represented
by different types.  Their bridges are explicit receipts:

* `SpatialDynamicTemporalLaw` records, rather than derives, the dynamic-scaling premise
  `alpha = eta / z`;
* `PowerLawTemporalReceipt` records a lower temporal carrier envelope;
* `TaskReadabilityBridge` records that a task-facing readout can recover a fixed fraction of that
  carrier signal.

Conditional on all three, `joint_scaling_yields_unbounded_task_horizon` proves divergence of an
idealized family of finite task-readout horizons when `eta <= z`.  It does **not** prove finite
device capacity, BKT dynamics, semantic memory, protected-rank growth, or that NPD creates a
readout.  The final non-injectivity theorem proves why the task bridge cannot be omitted: identical
carrier coordinates can carry different task readouts.
-/

namespace Foundation.Rung0.SpatialTemporalMemoryBridge

open Filter
open Foundation.Rung0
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

/-- A task-facing fidelity curve.  It is deliberately not definitionally a physical
autocorrelation curve. -/
structure TaskReadout where
  fidelity : ℕ → ℝ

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
structure TaskReadabilityBridge (carrier : TemporalCarrier) (task : TaskReadout) where
  gain : ℝ
  gain_nonneg : 0 ≤ gain
  task_nonneg : ∀ k, 0 ≤ task.fidelity k
  readable : ∀ k, gain * carrier.kernel k ≤ task.fidelity k

def carrierHorizon (carrier : TemporalCarrier) (N : ℕ) : TemporalHorizon :=
  ⟨memoryHorizon carrier.kernel N⟩

def taskHorizon (task : TaskReadout) (N : ℕ) : TemporalHorizon :=
  ⟨memoryHorizon task.fidelity N⟩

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

/-- The readout receipt transports a physical power envelope to a task-facing finite horizon. -/
theorem taskHorizon_power_lower
    {carrier : TemporalCarrier} {task : TaskReadout}
    {temporal : TemporalDecayExponent}
    (receipt : PowerLawTemporalReceipt carrier temporal)
    (bridge : TaskReadabilityBridge carrier task) (N : ℕ) :
    (bridge.gain * receipt.amplitude) * (N : ℝ) /
        (N : ℝ) ^ temporal.value ≤ (taskHorizon task N).value := by
  have hpointwise : ∀ k,
      powerLawKernel (bridge.gain * receipt.amplitude) temporal.value k ≤
        task.fidelity k := by
    intro k
    calc
      powerLawKernel (bridge.gain * receipt.amplitude) temporal.value k =
          bridge.gain * powerLawKernel receipt.amplitude temporal.value k := by
        simp only [powerLawKernel]
        ring
      _ ≤ bridge.gain * carrier.kernel k :=
        mul_le_mul_of_nonneg_left (receipt.lower k) bridge.gain_nonneg
      _ ≤ task.fidelity k := bridge.readable k
  exact (powerLaw_memoryHorizon_lower
    (mul_nonneg bridge.gain_nonneg receipt.amplitude_nonneg)
    receipt.exponent_nonneg N).trans
      (memoryHorizon_le_of_pointwise hpointwise N)

/-- Conditional composition of spatial scaling, dynamic scaling, carrier persistence, and task
readability.  The conclusion concerns an unbounded *family of cutoffs*; it is not a claim of
unbounded capacity in a fixed finite substrate. -/
theorem joint_scaling_yields_unbounded_task_horizon
    {carrier : TemporalCarrier} {task : TaskReadout}
    (law : SpatialDynamicTemporalLaw)
    (receipt : PowerLawTemporalReceipt carrier law.temporal)
    (bridge : TaskReadabilityBridge carrier task)
    (hspatial_dynamic : law.spatial.value ≤ law.dynamic.value)
    (hamplitude : 0 < receipt.amplitude) (hgain : 0 < bridge.gain) :
    Tendsto (fun N => (taskHorizon task N).value) atTop atTop := by
  have hpower : Tendsto
      (memoryHorizon
        (powerLawKernel (bridge.gain * receipt.amplitude) law.temporal.value))
      atTop atTop :=
    powerLaw_memoryHorizon_tendsto_atTop (mul_pos hgain hamplitude)
      (temporal_exponent_le_one law hspatial_dynamic)
  apply tendsto_atTop_mono (fun N => ?_) hpower
  have hpointwise : ∀ k,
      powerLawKernel (bridge.gain * receipt.amplitude) law.temporal.value k ≤
        task.fidelity k := by
    intro k
    calc
      powerLawKernel (bridge.gain * receipt.amplitude) law.temporal.value k =
          bridge.gain * powerLawKernel receipt.amplitude law.temporal.value k := by
        simp only [powerLawKernel]
        ring
      _ ≤ bridge.gain * carrier.kernel k :=
        mul_le_mul_of_nonneg_left (receipt.lower k) bridge.gain_nonneg
      _ ≤ task.fidelity k := bridge.readable k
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
  taskReadout : TaskReadout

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

def forgetTask (observation : CriticalMemoryCoordinates) : CarrierCoordinates where
  bareCoupling := observation.bareCoupling
  renormalizedStiffness := observation.renormalizedStiffness
  spatialDecay := observation.spatialDecay
  dynamicExponent := observation.dynamicExponent
  temporalDecay := observation.temporalDecay
  temporalHorizon := observation.temporalHorizon
  recursivePhaseDepth := observation.recursivePhaseDepth
  effectiveRank := observation.effectiveRank
  protectedRank := observation.protectedRank

/-- **Task-readability obstruction.** Carrier coordinates do not determine task readout.  Two
records can agree on `eta`, `z`, `alpha`, temporal horizon, NPD, effective rank, and protected rank,
yet differ maximally at the first task-readout sample.  Any theorem transporting critical carrier
persistence to task memory therefore needs a readout premise such as `TaskReadabilityBridge`. -/
theorem forgetTask_not_injective : ¬ Function.Injective forgetTask := by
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
      taskReadout := ⟨fun _ => 0⟩ }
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
      taskReadout := ⟨fun _ => 1⟩ }
  intro hinjective
  have heq : zeroObservation = oneObservation := by
    apply hinjective
    rfl
  have hsample := congrArg (fun observation => observation.taskReadout.fidelity 0) heq
  norm_num [zeroObservation, oneObservation] at hsample

end
end Foundation.Rung0.SpatialTemporalMemoryBridge
