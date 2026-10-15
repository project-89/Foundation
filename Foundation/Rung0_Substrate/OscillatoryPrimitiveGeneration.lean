/-
Rung 0 — the strong primitive-generation target for the oscillatory system.

This module states the second capstone without pretending to prove it.  A
primitive generation specification fixes the bare oscillator/coupling carrier,
the admissible initial states, the raw receipt binding, one non-vacuous system
contract, and its executable realization.  `PrimitiveGeneratesRealization`
then asks for a validated receipt for every admissible initial state.

The proved theorem below is conditional: if generation is established, the
generated receipt is primitive-bound and earns all six system guarantees.
Hostile controls show why bare carrier data and positive initial capital cannot
discharge generation by themselves.
-/
import Foundation.Meta
import Foundation.Rung0_Substrate.OscillatorySystemRealization

namespace Foundation.Rung0

open Foundation.Meta

universe u v w

/-- Bare carrier data rooted exactly in Foundation's two declared primitives. -/
structure OscillatoryPrimitiveSystem (Site : Type u) (State : Type v) where
  oscillator : State → Site → Oscillator
  coupling : State → Coupling Site

/-- A fixed prospective primitive-generation problem.

`primitiveBinding_of_substrate` prevents the runtime binding from floating as
an unrelated predicate: every receipt that earns substrate conformance must
also bind back to the nominated primitive state. -/
structure PrimitiveGenerationSpecification
    (Site : Type u) (State : Type v) (Raw : Type w) where
  primitives : OscillatoryPrimitiveSystem Site State
  contract : OscillatorySystemContract Raw
  realization : OscillatorySystemRealization contract
  admissibleInitial : State → Prop
  admissibleInitial_nonempty : ∃ initial, admissibleInitial initial
  receiptInitial : Raw → State
  primitiveBinding : Raw → Prop
  primitiveBinding_rejects : ∃ raw, ¬primitiveBinding raw
  primitiveBinding_of_substrate : ∀ raw,
    contract.substrateConforms raw → primitiveBinding raw

namespace PrimitiveGenerationSpecification

variable {Site : Type u} {State : Type v} {Raw : Type w}

/-- **OSR-C2, formal target.** Every admissible primitive state generates one
raw receipt accepted by the fixed realization.  No theorem in this module
asserts that the target holds for the Foundation runtime. -/
def PrimitiveGeneratesRealization
    (specification : PrimitiveGenerationSpecification Site State Raw) : Prop :=
  ∀ initial, specification.admissibleInitial initial →
    ∃ raw, specification.receiptInitial raw = initial ∧
      specification.realization.validate raw = true

/-- What closing OSR-C2 buys: a primitive-bound receipt and the entire checked
system guarantee bundle for every admissible initial state. -/
theorem generatedReceipt_sound
    (specification : PrimitiveGenerationSpecification Site State Raw)
    (hgenerates : specification.PrimitiveGeneratesRealization)
    {initial : State} (hadmissible : specification.admissibleInitial initial) :
    ∃ raw, specification.receiptInitial raw = initial ∧
      specification.primitiveBinding raw ∧
      OscillatorySystemGuarantees specification.contract raw := by
  obtain ⟨raw, hinitial, hvalid⟩ := hgenerates initial hadmissible
  have hguarantees := specification.realization.validate_sound hvalid
  exact ⟨raw, hinitial,
    specification.primitiveBinding_of_substrate raw hguarantees.substrate,
    hguarantees⟩

/-- Exact decomposition of the strong theorem into one *joint* raw witness.

Separate witnesses for learning, memory, or custody do not suffice: all six
guarantees and the primitive binding must hold for the same receipt and initial
state.  This equivalence is the formal gap ledger for OSR-C2. -/
theorem primitiveGenerates_iff_jointGuarantees
    (specification : PrimitiveGenerationSpecification Site State Raw) :
    specification.PrimitiveGeneratesRealization ↔
      ∀ initial, specification.admissibleInitial initial →
        ∃ raw, specification.receiptInitial raw = initial ∧
          specification.primitiveBinding raw ∧
          OscillatorySystemGuarantees specification.contract raw := by
  constructor
  · intro hgenerates initial hadmissible
    exact specification.generatedReceipt_sound hgenerates hadmissible
  · intro hjoint initial hadmissible
    obtain ⟨raw, hinitial, _hbinding, hguarantees⟩ :=
      hjoint initial hadmissible
    exact ⟨raw, hinitial,
      specification.realization.validate_complete hguarantees⟩

end PrimitiveGenerationSpecification

/-! ## A first constructive rung: decoded carriers to reciprocal dynamics -/

namespace OscillatorySubstrateRealization

/-- Build the mathematical reciprocal substrate slice from one decoded engine
snapshot and its reciprocity certificate.  This constructs carriers and the
exact real-arithmetic vector field; it is not a floating-point integrator
refinement. -/
noncomputable def ofReciprocalEngineSnapshot {n : ℕ}
    (snapshot : EngineEnergySnapshot (Fin n))
    (reciprocal : snapshot.Reciprocal) : OscillatorySubstrateRealization n where
  energySnapshot := snapshot
  energyReciprocal := reciprocal
  phase := WithLp.toLp 2 snapshot.phaseRadians
  mass := fun _ => 1
  mass_pos := fun _ => by norm_num
  directedOverlay := fun _ _ => 0

/-- The first generation rung is constructive: every reciprocal decoded
snapshot produces a substrate realization whose runtime neighbor sum is
exactly the normalized Kuramoto gradient at the decoded phase. -/
theorem reciprocalEngineSnapshot_generates_gradientDynamics {n : ℕ}
    (snapshot : EngineEnergySnapshot (Fin n))
    (reciprocal : snapshot.Reciprocal) :
    ∃ realization : OscillatorySubstrateRealization n,
      realization.energySnapshot = snapshot ∧
      realization.phase = WithLp.toLp 2 snapshot.phaseRadians ∧
      ∀ i,
        realization.energySnapshot.runtimeKuramotoDriftAt realization.phase i =
          -(kuramotoGrad realization.energySnapshot.toKuramotoMatrix
            realization.phase) i := by
  let realization := ofReciprocalEngineSnapshot snapshot reciprocal
  exact ⟨realization, rfl, rfl, realization.reciprocal_runtime_drift_exact⟩

end OscillatorySubstrateRealization

/-! ## A second constructive rung: one exact CLR/EP task family -/

/-- The centered binary observable on the two-state thermal ensemble. -/
def binaryThermalSign (i : Fin 2) : ℝ :=
  if i = 0 then -1 else 1

/-- A deliberately small but non-vacuous task family in which the finite-
temperature task gradient is generated by the CLR law rather than supplied as
an unrelated bridge.  At coupling zero the two thermal states have equal
weight; their centered signs have unit variance, so scaling the task loss by
the negative CLR drift makes the Gibbs covariance exactly that negative
drift.

This is an existence result for a controlled two-state task.  It does not say
that an arbitrary external task, decoder, or runtime loss has this form. -/
noncomputable def binaryCLRTaskRealization
    (eta radius alignment : ℝ) : CLRFiniteTempTaskRealization (Fin 2) where
  eta := eta
  radius := radius
  alignment := alignment
  coupling := 0
  beta := 1
  utility := fun K i => K * binaryThermalSign i
  utilityDerivative := binaryThermalSign
  taskLoss := fun i => -(clrDrift eta radius alignment 0) * binaryThermalSign i
  utility_hasDerivAt := by
    intro i
    simpa using (hasDerivAt_id (x := (0 : ℝ))).mul_const
      (binaryThermalSign i)
  clr_is_negative_taskGradient := by
    simp only [gibbsCov, gibbsMeanOf, binaryThermalSign, Fin.sum_univ_two]
    norm_num

/-- **Primitive-generation rung 2.** Every scalar CLR parameter triple has a
concrete two-state finite-temperature task at zero coupling whose expected
loss gradient is exactly the negative CLR drift.  Consequently its loss along
the CLR tangent has derivative `-drift²`.

The theorem proves realizability of the bridge for this frozen task family;
it is not a universal task-learning or semantic-readout theorem. -/
theorem binaryCLRTask_generates_exactTaskDescent
    (eta radius alignment : ℝ) :
    let realization := binaryCLRTaskRealization eta radius alignment
    HasDerivAt (fun t => realization.expectedTaskLoss (realization.clrLine t))
      (-(clrDrift eta radius alignment 0) ^ 2) 0 := by
  exact (binaryCLRTaskRealization eta radius alignment).expectedTaskLoss_alongCLRLine_hasDerivAt

/-! ## Hostile controls: why the target is genuinely stronger than carriers -/

/-- The primitive coupling carrier permits an empty two-site support. -/
def emptyPrimitiveCoupling : Coupling (Fin 2) :=
  fun _ _ => 0

/-- The same primitive carrier also permits a nonempty two-site support. -/
def linkedPrimitiveCoupling : Coupling (Fin 2) :=
  fun i j => if i = j then 0 else 1

/-- Bare `Coupling` data do not determine a graph: two valid primitive
couplings disagree on the edge `0 -> 1`.  A generation theorem needs a
dynamics/selection law or a topology receipt. -/
theorem bareCoupling_does_not_determine_topology :
    emptyPrimitiveCoupling 0 1 = 0 ∧ linkedPrimitiveCoupling 0 1 = 1 := by
  norm_num [emptyPrimitiveCoupling, linkedPrimitiveCoupling]

/-- Positive capital at one instant is not a primitive-generation certificate;
the product can immediately decrease without a lawful dynamics premise. -/
theorem positiveCapital_is_not_generationCertificate :
    0 < capital (1 : ℝ) 1 ∧
      deriv (fun t : ℝ => capital (1 - t) 1) 0 < 0 :=
  UniversalCoherence.positive_capital_does_not_force_nonnegative_derivative

/-- The antisymmetric directed sector can carry strictly positive residual
power.  It cannot be erased by treating every primitive coupling as a CLR
gradient channel. -/
theorem directedCurrent_requires_separate_generationLaw :
    0 < nonreciprocalResidualPower nonreciprocalPowerWitnessK
      nonreciprocalPowerWitnessPhi := by
  rw [nonreciprocalPowerWitness_residualPower]
  norm_num

/-- CLR's own carrier law cannot manufacture the task-gradient bridge.  A
constant one-state task has zero finite-temperature gradient, while the CLR
drift at `eta=r=K=1, c=0` is `-2`. -/
theorem clrLaw_does_not_force_taskGradient :
    let utility : ℝ → Unit → ℝ := fun _ _ => 0
    let utilityDerivative : Unit → ℝ := fun _ => 0
    let taskLoss : Unit → ℝ := fun _ => 0
    (1 : ℝ) * gibbsCov 1 (utility 1) taskLoss utilityDerivative ≠
      -(clrDrift 1 1 0 1) := by
  dsimp
  simp [gibbsCov, gibbsMeanOf, clrDrift]

def node_generatedReceipt_sound : NodeMeta :=
  { decl := ``PrimitiveGenerationSpecification.generatedReceipt_sound
    rung := 0
    kind := .proven
    root := .unrooted
    title := "PRIMITIVE-GENERATION CAPSTONE SHAPE (CONDITIONAL): if every admissible oscillator/coupling state generates a receipt accepted by one fixed six-layer realization, then each state has a primitive-bound receipt carrying all system guarantees; existence remains OSR-C2, not asserted"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md OSR-C2" }

def node_bareCoupling_does_not_determine_topology : NodeMeta :=
  { decl := ``bareCoupling_does_not_determine_topology
    rung := 0
    kind := .proven
    root := .rooted
    title := "PRIMITIVE UNDERDETERMINATION CONTROL: Foundation's bare nonnegative Coupling carrier admits both empty and linked two-site supports, so graph emergence requires a dynamics/selection theorem or checked topology receipt"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md OSR-G1" }

def node_reciprocalEngineSnapshot_generates_gradientDynamics : NodeMeta :=
  { decl := ``OscillatorySubstrateRealization.reciprocalEngineSnapshot_generates_gradientDynamics
    rung := 0
    kind := .proven
    root := .rooted
    title := "PRIMITIVE-GENERATION RUNG 1: every nonnegative reciprocal decoded phase/coupling snapshot constructively yields Foundation oscillator/coupling carriers and the exact factor-correct reciprocal Kuramoto gradient field; numeric time-step conformance remains separate"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md Phase 5 / OSR-G2" }

def node_binaryCLRTask_generates_exactTaskDescent : NodeMeta :=
  { decl := ``binaryCLRTask_generates_exactTaskDescent
    rung := 0
    kind := .proven
    root := .rooted
    title := "PRIMITIVE-GENERATION RUNG 2: every scalar CLR parameter triple admits an explicit centered two-state finite-temperature task at zero coupling for which the EP task gradient equals negative CLR drift and the exact local loss rate is minus drift squared; arbitrary runtime tasks remain unbound"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md Phase 5 / OSR-G4" }

end Foundation.Rung0
