/-
Rung 0 — checked composition surface for an oscillatory system realization.

This module does not claim that a current runtime realizes the Foundation
system.  It establishes three smaller, load-bearing pieces:

1. a reusable executable-validator contract whose Boolean acceptance derives,
   rather than stores, the six system-layer meanings;
2. a concrete finite oscillator snapshot that reuses the existing runtime
   carrier bridge and exact reciprocal/directed flow decomposition;
3. an explicit CLR-to-finite-temperature-task bridge.  When that bridge is
   supplied, the expected task loss decreases at the exact local square rate
   along the CLR direction.

The bridge in item 3 is intentionally a field.  `CLR.lean` proves descent of
CLR's own von-Mises potential; `FiniteTempEP.lean` proves the task gradient.
Neither theorem identifies those two gradients for an arbitrary runtime.
-/
import Foundation.Meta
import Foundation.Rung0_Substrate.EngineRuntimeBridge
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.FiniteTempEP
import Foundation.Rung0_Substrate.NonreciprocalFlow
import Foundation.Rung0_Substrate.CertifiedCoherenceGrowth
import Foundation.Rung0_Substrate.FoldRuntimeNPDComposition

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

universe u v

/-! ## 1. Executable validators and the six-layer contract -/

/-- An executable Boolean validator with an exact logical specification.

The runtime contributes `raw`; the validator computes `check raw`.  The
meaning is not a caller-provided Boolean or conclusion.  Concrete realization
modules must prove `accepts_iff` from their raw receipt fields. -/
structure SoundBoolValidator (Raw : Type u) (meaning : Raw → Prop) where
  check : Raw → Bool
  accepts_iff : ∀ raw, check raw = true ↔ meaning raw

namespace SoundBoolValidator

variable {Raw : Type u} {meaning : Raw → Prop}

theorem sound (validator : SoundBoolValidator Raw meaning) {raw : Raw}
    (h : validator.check raw = true) : meaning raw :=
  (validator.accepts_iff raw).1 h

theorem complete (validator : SoundBoolValidator Raw meaning) {raw : Raw}
    (h : meaning raw) : validator.check raw = true :=
  (validator.accepts_iff raw).2 h

/-- Canonical executable validator for a decidable raw-receipt predicate. -/
def ofDecidable (meaning : Raw → Prop) [DecidablePred meaning] :
    SoundBoolValidator Raw meaning where
  check raw := decide (meaning raw)
  accepts_iff raw := by simp

end SoundBoolValidator

/-- The meanings that an end-to-end runtime receipt must earn.

The predicates remain separate so a concrete adapter cannot exchange one
channel for another: task fit is not capital legality, archive validity is not
semantic correctness, and source custody is not dynamics conformance. -/
structure OscillatorySystemContract (Raw : Type u) where
  substrateConforms : Raw → Prop
  learningConforms : Raw → Prop
  computationConforms : Raw → Prop
  memoryConforms : Raw → Prop
  capitalAndTransactionConform : Raw → Prop
  custodyConforms : Raw → Prop

/-- Non-vacuity boundary for a raw receipt contract.  Every layer must reject
at least one raw value on its own.  This rules out the all-`True` painted-door
contract while keeping the actual negative fixtures in concrete adapters. -/
structure OscillatorySystemContract.RejectsEachLayer {Raw : Type u}
    (contract : OscillatorySystemContract Raw) : Prop where
  substrate : ∃ raw, ¬contract.substrateConforms raw
  learning : ∃ raw, ¬contract.learningConforms raw
  computation : ∃ raw, ¬contract.computationConforms raw
  memory : ∃ raw, ¬contract.memoryConforms raw
  capitalAndTransaction : ∃ raw, ¬contract.capitalAndTransactionConform raw
  custody : ∃ raw, ¬contract.custodyConforms raw

/-- Executable validators for every layer of one fixed system contract. -/
structure OscillatorySystemRealization {Raw : Type u}
    (contract : OscillatorySystemContract Raw) where
  rejectsEachLayer : contract.RejectsEachLayer
  substrate : SoundBoolValidator Raw contract.substrateConforms
  learning : SoundBoolValidator Raw contract.learningConforms
  computation : SoundBoolValidator Raw contract.computationConforms
  memory : SoundBoolValidator Raw contract.memoryConforms
  capitalAndTransaction :
    SoundBoolValidator Raw contract.capitalAndTransactionConform
  custody : SoundBoolValidator Raw contract.custodyConforms

/-- The six conclusions derived from one accepted raw receipt. -/
structure OscillatorySystemGuarantees {Raw : Type u}
    (contract : OscillatorySystemContract Raw) (raw : Raw) : Prop where
  substrate : contract.substrateConforms raw
  learning : contract.learningConforms raw
  computation : contract.computationConforms raw
  memory : contract.memoryConforms raw
  capitalAndTransaction : contract.capitalAndTransactionConform raw
  custody : contract.custodyConforms raw

namespace OscillatorySystemRealization

variable {Raw : Type u} {contract : OscillatorySystemContract Raw}

/-- One fail-closed Boolean: all six independently specified validators must
accept the same raw receipt. -/
def validate (realization : OscillatorySystemRealization contract) (raw : Raw) : Bool :=
  realization.substrate.check raw &&
    realization.learning.check raw &&
    realization.computation.check raw &&
    realization.memory.check raw &&
    realization.capitalAndTransaction.check raw &&
    realization.custody.check raw

/-- Exact executable/logical correspondence for the composed validator. -/
theorem validate_iff (realization : OscillatorySystemRealization contract) (raw : Raw) :
    realization.validate raw = true ↔ OscillatorySystemGuarantees contract raw := by
  simp only [validate, Bool.and_eq_true]
  rw [realization.substrate.accepts_iff,
    realization.learning.accepts_iff,
    realization.computation.accepts_iff,
    realization.memory.accepts_iff,
    realization.capitalAndTransaction.accepts_iff,
    realization.custody.accepts_iff]
  constructor
  · rintro ⟨⟨⟨⟨⟨hsubstrate, hlearning⟩, hcomputation⟩, hmemory⟩, hcapital⟩, hcustody⟩
    exact ⟨hsubstrate, hlearning, hcomputation, hmemory, hcapital, hcustody⟩
  · rintro ⟨hsubstrate, hlearning, hcomputation, hmemory, hcapital, hcustody⟩
    exact ⟨⟨⟨⟨⟨hsubstrate, hlearning⟩, hcomputation⟩, hmemory⟩, hcapital⟩, hcustody⟩

/-- **Receipt-soundness composition kernel.** Acceptance derives all six
contract meanings.  The scientific work in later modules is to instantiate
those meanings and validators with non-vacuous raw runtime evidence. -/
theorem validate_sound (realization : OscillatorySystemRealization contract)
    {raw : Raw} (hvalid : realization.validate raw = true) :
    OscillatorySystemGuarantees contract raw :=
  (realization.validate_iff raw).1 hvalid

theorem validate_complete (realization : OscillatorySystemRealization contract)
    {raw : Raw} (hguarantees : OscillatorySystemGuarantees contract raw) :
    realization.validate raw = true :=
  (realization.validate_iff raw).2 hguarantees

/-- Fail-closed composition: one rejected layer rejects the whole receipt. -/
theorem validate_false_of_layer_rejection
    (realization : OscillatorySystemRealization contract) (raw : Raw)
    (hreject : realization.substrate.check raw = false ∨
      realization.learning.check raw = false ∨
      realization.computation.check raw = false ∨
      realization.memory.check raw = false ∨
      realization.capitalAndTransaction.check raw = false ∨
      realization.custody.check raw = false) :
    realization.validate raw = false := by
  rcases hreject with h | h | h | h | h | h <;> simp [validate, h]

/-- The composed realization is structurally capable of failing every layer;
none of its six meanings is the constant-`True` predicate. -/
theorem layer_nonvacuity
    (realization : OscillatorySystemRealization contract) :
    contract.RejectsEachLayer :=
  realization.rejectsEachLayer

end OscillatorySystemRealization

/-! ## 2. One concrete oscillator/dynamics realization slice -/

/-- A finite phase snapshot with an exactly reciprocal energy channel and a
separate directed overlay.  The overlay is not required to have a potential. -/
structure OscillatorySubstrateRealization (n : ℕ) where
  energySnapshot : EngineEnergySnapshot (Fin n)
  energyReciprocal : energySnapshot.Reciprocal
  phase : EuclideanSpace ℝ (Fin n)
  mass : Fin n → ℝ
  mass_pos : ∀ i, 0 < mass i
  directedOverlay : Fin n → Fin n → ℝ

namespace OscillatorySubstrateRealization

variable {n : ℕ}

/-- Total directly postulated coupling.  This is distinct from the half-scaled
matrix used by Foundation's double-summed reciprocal energy. -/
noncomputable def totalCoupling (realization : OscillatorySubstrateRealization n) :
    Fin n → Fin n → ℝ :=
  fun i j => realization.energySnapshot.energyCoupling i j +
    realization.directedOverlay i j

/-- The reciprocal runtime neighbor sum is exactly rooted in the Kuramoto
energy gradient, including the required factor-of-two normalization. -/
theorem reciprocal_runtime_drift_exact
    (realization : OscillatorySubstrateRealization n) (i : Fin n) :
    realization.energySnapshot.runtimeKuramotoDriftAt realization.phase i =
      -(kuramotoGrad realization.energySnapshot.toKuramotoMatrix realization.phase) i :=
  realization.energySnapshot.runtimeKuramotoDriftAt_eq_neg_kuramotoGrad
    realization.energyReciprocal realization.phase i

/-- The total directed field retains the exact gradient/current split.  This
does not identify the antisymmetric residual with learning, work, or capital. -/
theorem total_flow_decomposition
    (realization : OscillatorySubstrateRealization n) :
    directNonreciprocalFlow realization.totalCoupling realization.phase =
      (-1 / 2 : ℝ) • kuramotoGrad realization.totalCoupling realization.phase +
        directNonreciprocalFlow (antisymPart realization.totalCoupling)
          realization.phase :=
  directNonreciprocalFlow_eq_neg_half_kuramotoGrad_add_antisym
    realization.totalCoupling realization.phase

end OscillatorySubstrateRealization

/-! ## 3. The explicit CLR-to-task-gradient junction -/

/-- A finite-temperature task realization at one scalar coupling value.

`clr_is_negative_taskGradient` is the load-bearing scientific bridge.  It says
the concrete CLR direction agrees with negative task gradient at this point.
It is neither derivable from CLR's own potential theorem nor from EP alone. -/
structure CLRFiniteTempTaskRealization (ι : Type u) [Fintype ι] [Nonempty ι] where
  eta : ℝ
  radius : ℝ
  alignment : ℝ
  coupling : ℝ
  beta : ℝ
  utility : ℝ → ι → ℝ
  utilityDerivative : ι → ℝ
  taskLoss : ι → ℝ
  utility_hasDerivAt :
    ∀ i, HasDerivAt (fun K => utility K i) (utilityDerivative i) coupling
  clr_is_negative_taskGradient :
    beta * gibbsCov beta (utility coupling) taskLoss utilityDerivative =
      -(clrDrift eta radius alignment coupling)

namespace CLRFiniteTempTaskRealization

variable {ι : Type u} [Fintype ι] [Nonempty ι]

noncomputable def expectedTaskLoss
    (realization : CLRFiniteTempTaskRealization ι) (K : ℝ) : ℝ :=
  gibbsMeanOf realization.beta (realization.utility K) realization.taskLoss

noncomputable def clrLine
    (realization : CLRFiniteTempTaskRealization ι) (t : ℝ) : ℝ :=
  realization.coupling +
    t * clrDrift realization.eta realization.radius realization.alignment
      realization.coupling

/-- EP plus the explicit CLR/task bridge identifies the local task gradient. -/
theorem expectedTaskLoss_hasDerivAt
    (realization : CLRFiniteTempTaskRealization ι) :
    HasDerivAt realization.expectedTaskLoss
      (-(clrDrift realization.eta realization.radius realization.alignment
        realization.coupling)) realization.coupling := by
  have h := gibbsLossGrad_hasDerivAt realization.beta realization.utility
    realization.utilityDerivative realization.taskLoss realization.coupling
    realization.utility_hasDerivAt
  change HasDerivAt
    (fun K => gibbsMeanOf realization.beta (realization.utility K)
      realization.taskLoss)
    (-(clrDrift realization.eta realization.radius realization.alignment
      realization.coupling)) realization.coupling
  simpa only [realization.clr_is_negative_taskGradient] using h

/-- The same CLR drift is kernel-certified as negative gradient of its own
von-Mises potential.  This theorem and `expectedTaskLoss_hasDerivAt` have the
same local derivative only because the realization supplied the named bridge. -/
theorem clrPotential_hasDerivAt
    (realization : CLRFiniteTempTaskRealization ι) :
    HasDerivAt
      (vonMisesPotential realization.eta realization.radius realization.alignment)
      (-(clrDrift realization.eta realization.radius realization.alignment
        realization.coupling)) realization.coupling :=
  clrDrift_eq_neg_grad_vonMisesPotential realization.eta realization.radius
    realization.alignment realization.coupling

/-- **Local CLR task descent.** Along the exact CLR tangent line, the expected
finite-temperature task loss has derivative `-clrDrift^2` at the bound point. -/
theorem expectedTaskLoss_alongCLRLine_hasDerivAt
    (realization : CLRFiniteTempTaskRealization ι) :
    HasDerivAt (fun t => realization.expectedTaskLoss (realization.clrLine t))
      (-(clrDrift realization.eta realization.radius realization.alignment
        realization.coupling) ^ 2) 0 := by
  let drift := clrDrift realization.eta realization.radius realization.alignment
    realization.coupling
  have hline : HasDerivAt realization.clrLine drift 0 := by
    change HasDerivAt
      (fun t : ℝ => realization.coupling + t * drift) drift 0
    convert ((hasDerivAt_const (x := (0 : ℝ)) (c := realization.coupling)).add
      ((hasDerivAt_id (x := (0 : ℝ))).mul_const drift)) using 1
    · ring
  have htaskAt : HasDerivAt realization.expectedTaskLoss (-drift)
      (realization.clrLine 0) := by
    simpa only [clrLine, zero_mul, add_zero, drift] using
      realization.expectedTaskLoss_hasDerivAt
  have hcomp := htaskAt.comp 0 hline
  convert hcomp using 1
  · dsimp only [drift]
    ring

theorem expectedTaskLoss_alongCLRLine_deriv_nonpos
    (realization : CLRFiniteTempTaskRealization ι) :
    deriv (fun t => realization.expectedTaskLoss (realization.clrLine t)) 0 ≤ 0 := by
  rw [realization.expectedTaskLoss_alongCLRLine_hasDerivAt.deriv]
  exact neg_nonpos.mpr (sq_nonneg _)

end CLRFiniteTempTaskRealization

/-! ## 4. Computation and memory/hierarchy realization layers -/

/-- A candidate-scoring computation whose folded scores are produced by the
actual populated quotient chain and whose exact winner has enough margin. -/
structure OscillatoryComputationRealization
    (candidate : Type u) [Fintype candidate] (depth : ℕ) where
  scoreProcess : CandidateDirectedFoldProcess candidate depth
  exactWinner : candidate
  winnerMargin : HasWinnerMargin scoreProcess.exactScore exactWinner
    (foldErrorEnvelope (fun _ ↦ 1) scoreProcess.uniformLocalError 0 depth)

namespace OscillatoryComputationRealization

variable {candidate : Type u} [Fintype candidate] {depth : ℕ}

/-- Bounded NPD/Fold quotient error preserves the nominated exact winner. -/
theorem foldedWinner_strict
    (realization : OscillatoryComputationRealization candidate depth) :
    IsStrictTopOne realization.scoreProcess.foldedScore realization.exactWinner :=
  topOne_stable_of_candidateDirectedFoldProcess realization.scoreProcess
    realization.exactWinner realization.winnerMargin

end OscillatoryComputationRealization

/-- The already-completed Fold/NPD composition witness, promoted to the memory
layer of the system realization together with its load-bearing winner margin. -/
structure OscillatoryMemoryRealization
    (Leaf candidate digest : Type*)
    [Fintype candidate] [Nonempty candidate] [LinearOrder digest]
    (T W branching contraction : ℕ)
    (aggregateResidual idealAction : candidate → ℝ)
    (nativeRank : candidate → ℕ) (payloadDigest : candidate → digest)
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (physicalEmission : EmittedPhysicalScoreReceipt idealAction)
    (referenceStrength : Fin 32 → ℝ) where
  foldNPD : FoldRuntimeNPDCompositionWitness Leaf candidate digest
    T W branching contraction aggregateResidual idealAction nativeRank
    payloadDigest nativeEmission physicalEmission referenceStrength
  winnerMargin : HasWinnerMargin (emittedPhysicalAction physicalEmission)
    foldNPD.deployment.selector.physical
    (foldErrorEnvelope (fun _ ↦ 1) foldNPD.scoreProcess.uniformLocalError 0
      foldNPD.hierarchy.depth)

namespace OscillatoryMemoryRealization

variable {Leaf candidate digest : Type*}
  [Fintype candidate] [Nonempty candidate] [LinearOrder digest]
  {T W branching contraction : ℕ}
  {aggregateResidual idealAction : candidate → ℝ}
  {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
  {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
  {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
  {referenceStrength : Fin 32 → ℝ}

theorem physicalWinner_survivesHierarchy
    (realization : OscillatoryMemoryRealization Leaf candidate digest
      T W branching contraction aggregateResidual idealAction nativeRank
      payloadDigest nativeEmission physicalEmission referenceStrength) :
    IsStrictTopOne realization.foldNPD.scoreProcess.foldedScore
      realization.foldNPD.deployment.selector.physical :=
  (realization.foldNPD.physicalWinner_preserved_by_bound_hierarchy
    realization.winnerMargin).1

/-- Recursive selection returns to the deployed flat node and its retained
archive unfolds to exactly the registered ordered leaves. -/
theorem selectedPath_exactRecovery
    (realization : OscillatoryMemoryRealization Leaf candidate digest
      T W branching contraction aggregateResidual idealAction nativeRank
      payloadDigest nativeEmission physicalEmission referenceStrength) :
    realization.foldNPD.hierarchy.ascendIndex realization.foldNPD.hierarchy.depth
        (Nat.le_refl _)
        (realization.foldNPD.candidateLeaf
          realization.foldNPD.deployment.deployed) =
        realization.foldNPD.selectedTop ∧
      (realization.foldNPD.storageReceipt
        (realization.foldNPD.candidateLeaf
          realization.foldNPD.deployment.deployed)).archive.recursiveUnfold =
        (realization.foldNPD.baseNode
          (realization.foldNPD.candidateLeaf
            realization.foldNPD.deployment.deployed)).coveredLeaves ∧
      ((realization.foldNPD.baseNode
          (realization.foldNPD.candidateLeaf
            realization.foldNPD.deployment.deployed)).archiveRef,
        (realization.foldNPD.baseNode
          (realization.foldNPD.candidateLeaf
            realization.foldNPD.deployment.deployed)).coldArchive) ∈
        (realization.foldNPD.storedParentAt realization.foldNPD.hierarchy.depth
          (Nat.le_refl _) realization.foldNPD.selectedTop).archivedBaseChildren :=
  realization.foldNPD.selectedPath_twoStageRecovery_exact

theorem liveWork_logarithmicBound
    (realization : OscillatoryMemoryRealization Leaf candidate digest
      T W branching contraction aggregateResidual idealAction nativeRank
      payloadDigest nativeEmission physicalEmission referenceStrength) :
    realization.foldNPD.frontier.recent.length +
        traversalScoreWork realization.foldNPD.candidatesScored
          realization.foldNPD.hierarchy.depth ≤
      W + branching * Nat.log contraction (T ⌈/⌉ W) :=
  realization.foldNPD.activeWork_le_window_add_branching_mul_log

/-- Joint memory conclusions earned by one bound Fold/NPD realization. -/
structure Guarantees
    (realization : OscillatoryMemoryRealization Leaf candidate digest
      T W branching contraction aggregateResidual idealAction nativeRank
      payloadDigest nativeEmission physicalEmission referenceStrength) : Prop where
  winner : IsStrictTopOne realization.foldNPD.scoreProcess.foldedScore
    realization.foldNPD.deployment.selector.physical
  selectedPath :
    realization.foldNPD.hierarchy.ascendIndex realization.foldNPD.hierarchy.depth
        (Nat.le_refl _)
        (realization.foldNPD.candidateLeaf
          realization.foldNPD.deployment.deployed) =
      realization.foldNPD.selectedTop
  archive :
    (realization.foldNPD.storageReceipt
      (realization.foldNPD.candidateLeaf
        realization.foldNPD.deployment.deployed)).archive.recursiveUnfold =
      (realization.foldNPD.baseNode
        (realization.foldNPD.candidateLeaf
          realization.foldNPD.deployment.deployed)).coveredLeaves
  stored :
    ((realization.foldNPD.baseNode
        (realization.foldNPD.candidateLeaf
          realization.foldNPD.deployment.deployed)).archiveRef,
      (realization.foldNPD.baseNode
        (realization.foldNPD.candidateLeaf
          realization.foldNPD.deployment.deployed)).coldArchive) ∈
      (realization.foldNPD.storedParentAt realization.foldNPD.hierarchy.depth
        (Nat.le_refl _) realization.foldNPD.selectedTop).archivedBaseChildren
  liveWork :
    realization.foldNPD.frontier.recent.length +
        traversalScoreWork realization.foldNPD.candidatesScored
          realization.foldNPD.hierarchy.depth ≤
      W + branching * Nat.log contraction (T ⌈/⌉ W)

theorem guarantees
    (realization : OscillatoryMemoryRealization Leaf candidate digest
      T W branching contraction aggregateResidual idealAction nativeRank
      payloadDigest nativeEmission physicalEmission referenceStrength) :
    Guarantees realization := by
  obtain ⟨hpath, harchive, hstored⟩ := realization.selectedPath_exactRecovery
  exact ⟨realization.physicalWinner_survivesHierarchy, hpath, harchive,
    hstored, realization.liveWork_logarithmicBound⟩

end OscillatoryMemoryRealization

/-! ## 5. A named task-to-capital layer, still explicitly bridged -/

/-- Concrete choice of physical capital and an explicit task-to-capital bridge.
The bridge cannot be inferred from task-score improvement alone. -/
structure OscillatoryCapitalRealization
    (State Address : Type*) where
  phaseAlignment : State → ℝ
  structuralRichness : State → ℝ
  protectedReadout : State → Address → ℝ
  taskScore : State → ℝ
  taskToCapital : CertifiedCoherenceGrowth.ProtectedTaskCapitalBridge
    protectedReadout taskScore
      (CertifiedCoherenceGrowth.stateCapital phaseAlignment structuralRichness)

namespace OscillatoryCapitalRealization

variable {State Address : Type*}

noncomputable def physicalCapital
    (realization : OscillatoryCapitalRealization State Address) : State → ℝ :=
  CertifiedCoherenceGrowth.stateCapital realization.phaseAlignment
    realization.structuralRichness

theorem protectedTaskStep_capitalLegal
    (realization : OscillatoryCapitalRealization State Address)
    {before after : State}
    (hstep : CertifiedCoherenceGrowth.ProtectedTaskStep
      realization.protectedReadout realization.taskScore before after) :
    CertifiedCoherenceGrowth.CapitalLegal realization.physicalCapital before after :=
  realization.taskToCapital.reflects hstep

end OscillatoryCapitalRealization

/-! ## 6. One mathematical-core composition -/

/-- The presently derivable mathematical core, bundled without runtime or
semantic overclaim.  Every field is one of the concrete realization slices
above; no field stores any conclusion of `coreConsequences`. -/
structure OscillatoryCoreRealization
    (n : ℕ) (thermalState : Type u) [Fintype thermalState]
    [Nonempty thermalState]
    (candidate : Type v) [Fintype candidate] (depth : ℕ)
    (State Address : Type*) where
  substrate : OscillatorySubstrateRealization n
  learning : CLRFiniteTempTaskRealization thermalState
  computation : OscillatoryComputationRealization candidate depth
  capital : OscillatoryCapitalRealization State Address

namespace OscillatoryCoreRealization

variable {n : ℕ} {thermalState : Type u} [Fintype thermalState]
  [Nonempty thermalState]
  {candidate : Type v} [Fintype candidate] {depth : ℕ}
  {State Address : Type*}

/-- Joint consequences of the mathematical core for one protected task step. -/
structure Guarantees
    (realization : OscillatoryCoreRealization n thermalState candidate depth
      State Address)
    (before after : State) : Prop where
  reciprocalDynamics : ∀ i,
    realization.substrate.energySnapshot.runtimeKuramotoDriftAt
        realization.substrate.phase i =
      -(kuramotoGrad realization.substrate.energySnapshot.toKuramotoMatrix
        realization.substrate.phase) i
  directedSplit :
    directNonreciprocalFlow realization.substrate.totalCoupling
        realization.substrate.phase =
      (-1 / 2 : ℝ) • kuramotoGrad realization.substrate.totalCoupling
        realization.substrate.phase +
      directNonreciprocalFlow
        (antisymPart realization.substrate.totalCoupling)
        realization.substrate.phase
  taskDescent : HasDerivAt
    (fun t => realization.learning.expectedTaskLoss
      (realization.learning.clrLine t))
    (-(clrDrift realization.learning.eta realization.learning.radius
      realization.learning.alignment realization.learning.coupling) ^ 2) 0
  foldedWinner : IsStrictTopOne
    realization.computation.scoreProcess.foldedScore
    realization.computation.exactWinner
  capitalLegal : CertifiedCoherenceGrowth.CapitalLegal
    realization.capital.physicalCapital before after

/-- A single theorem exposes exactly what the currently linked mathematical
core earns: rooted reciprocal dynamics, explicit directed-current placement,
local CLR task descent, quotient-stable winner selection, and capital legality
for a separately certified protected task step. -/
theorem coreConsequences
    (realization : OscillatoryCoreRealization n thermalState candidate depth
      State Address)
    {before after : State}
    (hstep : CertifiedCoherenceGrowth.ProtectedTaskStep
      realization.capital.protectedReadout realization.capital.taskScore
      before after) :
    Guarantees realization before after := by
  exact ⟨realization.substrate.reciprocal_runtime_drift_exact,
    realization.substrate.total_flow_decomposition,
    realization.learning.expectedTaskLoss_alongCLRLine_hasDerivAt,
    realization.computation.foldedWinner_strict,
    realization.capital.protectedTaskStep_capitalLegal hstep⟩

end OscillatoryCoreRealization

/-! ## 7. Cross-bound mathematical realization -/

/-- A genuinely joined mathematical realization.  The core is indexed by the
memory hierarchy's actual base size, and the explicit equalities bind phase,
mass, total directed coupling, quotient score process, and winner across the
two layers.  Constructing these equalities from runtime evidence is part of
OSR-C2; they are not inferred here. -/
structure OscillatoryFullMathematicalRealization
    (thermalState : Type u) [Fintype thermalState] [Nonempty thermalState]
    (Leaf candidate digest : Type v)
    [Fintype candidate] [Nonempty candidate] [LinearOrder digest]
    (T W branching contraction : ℕ)
    (aggregateResidual idealAction : candidate → ℝ)
    (nativeRank : candidate → ℕ) (payloadDigest : candidate → digest)
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (physicalEmission : EmittedPhysicalScoreReceipt idealAction)
    (referenceStrength : Fin 32 → ℝ)
    (State Address : Type*) where
  memory : OscillatoryMemoryRealization Leaf candidate digest
    T W branching contraction aggregateResidual idealAction nativeRank
    payloadDigest nativeEmission physicalEmission referenceStrength
  core : OscillatoryCoreRealization
    (memory.foldNPD.hierarchy.activeSize 0) thermalState candidate
    memory.foldNPD.hierarchy.depth State Address
  phase_is_hierarchyBase :
    core.substrate.phase =
      memory.foldNPD.hierarchy.phase (memory.foldNPD.hierarchy.activeSize 0)
  mass_is_hierarchyBase :
    core.substrate.mass =
      memory.foldNPD.hierarchy.mass (memory.foldNPD.hierarchy.activeSize 0)
  coupling_is_hierarchyBase :
    core.substrate.totalCoupling =
      memory.foldNPD.hierarchy.coupling (memory.foldNPD.hierarchy.activeSize 0)
  scoreProcess_is_memoryProcess :
    core.computation.scoreProcess = memory.foldNPD.scoreProcess
  winner_is_memoryWinner :
    core.computation.exactWinner = memory.foldNPD.deployment.selector.physical
  learnedSource : Fin (memory.foldNPD.hierarchy.activeSize 0)
  learnedTarget : Fin (memory.foldNPD.hierarchy.activeSize 0)
  learningCoupling_is_baseBond :
    core.learning.coupling =
      core.substrate.totalCoupling learnedSource learnedTarget
  learningAlignment_is_basePhase :
    core.learning.alignment =
      Real.cos (core.substrate.phase learnedSource -
        core.substrate.phase learnedTarget)
  statePhase : State →
    EuclideanSpace ℝ (Fin (memory.foldNPD.hierarchy.activeSize 0))
  phaseIntegrity :
    EuclideanSpace ℝ (Fin (memory.foldNPD.hierarchy.activeSize 0)) → ℝ
  capitalAlignment_is_statePhase : ∀ state,
    core.capital.phaseAlignment state = phaseIntegrity (statePhase state)
  stateDepth : State → ℕ
  richnessBase : ℝ
  richnessBeta : ℝ
  capitalRichness_is_stateDepth : ∀ state,
    core.capital.structuralRichness state =
      UniversalCoherence.nestedStructuralRichness richnessBase richnessBeta
        (stateDepth state)
  baseState : State
  baseState_phase : statePhase baseState = core.substrate.phase
  baseState_depth : stateDepth baseState = memory.foldNPD.hierarchy.depth

namespace OscillatoryFullMathematicalRealization

variable {thermalState : Type u} [Fintype thermalState] [Nonempty thermalState]
  {Leaf candidate digest : Type v}
  [Fintype candidate] [Nonempty candidate] [LinearOrder digest]
  {T W branching contraction : ℕ}
  {aggregateResidual idealAction : candidate → ℝ}
  {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
  {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
  {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
  {referenceStrength : Fin 32 → ℝ}
  {State Address : Type*}

/-- Cross-layer conclusions whose proofs load-bearingly use the exact bindings. -/
structure CrossLayerGuarantees
    (realization : OscillatoryFullMathematicalRealization thermalState
      Leaf candidate digest T W branching contraction aggregateResidual
      idealAction nativeRank payloadDigest nativeEmission physicalEmission
      referenceStrength State Address) : Prop where
  hierarchyBaseMassPositive : ∀ i,
    0 < realization.memory.foldNPD.hierarchy.mass
      (realization.memory.foldNPD.hierarchy.activeSize 0) i
  hierarchyBaseDirectedSplit :
    directNonreciprocalFlow
        (realization.memory.foldNPD.hierarchy.coupling
          (realization.memory.foldNPD.hierarchy.activeSize 0))
        (realization.memory.foldNPD.hierarchy.phase
          (realization.memory.foldNPD.hierarchy.activeSize 0)) =
      (-1 / 2 : ℝ) • kuramotoGrad
        (realization.memory.foldNPD.hierarchy.coupling
          (realization.memory.foldNPD.hierarchy.activeSize 0))
        (realization.memory.foldNPD.hierarchy.phase
          (realization.memory.foldNPD.hierarchy.activeSize 0)) +
      directNonreciprocalFlow
        (antisymPart
          (realization.memory.foldNPD.hierarchy.coupling
            (realization.memory.foldNPD.hierarchy.activeSize 0)))
        (realization.memory.foldNPD.hierarchy.phase
          (realization.memory.foldNPD.hierarchy.activeSize 0))
  coreWinnerIsPhysicalWinner :
    IsStrictTopOne realization.memory.foldNPD.scoreProcess.foldedScore
      realization.memory.foldNPD.deployment.selector.physical
  clrCouplingIsHierarchyBaseBond :
    realization.core.learning.coupling =
      realization.memory.foldNPD.hierarchy.coupling
        (realization.memory.foldNPD.hierarchy.activeSize 0)
        realization.learnedSource realization.learnedTarget
  clrAlignmentIsHierarchyBasePhase :
    realization.core.learning.alignment =
      Real.cos
        (realization.memory.foldNPD.hierarchy.phase
            (realization.memory.foldNPD.hierarchy.activeSize 0)
            realization.learnedSource -
          realization.memory.foldNPD.hierarchy.phase
            (realization.memory.foldNPD.hierarchy.activeSize 0)
            realization.learnedTarget)

theorem crossLayerConsequences
    (realization : OscillatoryFullMathematicalRealization thermalState
      Leaf candidate digest T W branching contraction aggregateResidual
      idealAction nativeRank payloadDigest nativeEmission physicalEmission
      referenceStrength State Address) :
    CrossLayerGuarantees realization := by
  constructor
  · intro i
    rw [← realization.mass_is_hierarchyBase]
    exact realization.core.substrate.mass_pos i
  · rw [← realization.phase_is_hierarchyBase,
      ← realization.coupling_is_hierarchyBase]
    exact realization.core.substrate.total_flow_decomposition
  · rw [← realization.scoreProcess_is_memoryProcess,
      ← realization.winner_is_memoryWinner]
    exact realization.core.computation.foldedWinner_strict
  · rw [← realization.coupling_is_hierarchyBase]
    exact realization.learningCoupling_is_baseBond
  · rw [← realization.phase_is_hierarchyBase]
    exact realization.learningAlignment_is_basePhase

/-- The chosen physical-capital channels are tied to the supplied state-phase
measurement and nested NPD-depth richness model. -/
theorem capitalChannels_boundToOscillatoryState
    (realization : OscillatoryFullMathematicalRealization thermalState
      Leaf candidate digest T W branching contraction aggregateResidual
      idealAction nativeRank payloadDigest nativeEmission physicalEmission
      referenceStrength State Address)
    (state : State) :
    realization.core.capital.phaseAlignment state =
        realization.phaseIntegrity (realization.statePhase state) ∧
      realization.core.capital.structuralRichness state =
        UniversalCoherence.nestedStructuralRichness realization.richnessBase
          realization.richnessBeta (realization.stateDepth state) :=
  ⟨realization.capitalAlignment_is_statePhase state,
    realization.capitalRichness_is_stateDepth state⟩

/-- At the bound base state, the capital channels use the actual oscillator
phase and actual NPD hierarchy depth. -/
theorem baseCapitalChannels_bound
    (realization : OscillatoryFullMathematicalRealization thermalState
      Leaf candidate digest T W branching contraction aggregateResidual
      idealAction nativeRank payloadDigest nativeEmission physicalEmission
      referenceStrength State Address) :
    realization.core.capital.phaseAlignment realization.baseState =
        realization.phaseIntegrity realization.core.substrate.phase ∧
      realization.core.capital.structuralRichness realization.baseState =
        UniversalCoherence.nestedStructuralRichness realization.richnessBase
          realization.richnessBeta realization.memory.foldNPD.hierarchy.depth := by
  constructor
  · rw [realization.capitalAlignment_is_statePhase,
      realization.baseState_phase]
  · rw [realization.capitalRichness_is_stateDepth,
      realization.baseState_depth]

/-- The joined first-chunk capstone: one protected task step earns the core,
memory, and cross-layer conclusions together. -/
theorem fullMathematicalConsequences
    (realization : OscillatoryFullMathematicalRealization thermalState
      Leaf candidate digest T W branching contraction aggregateResidual
      idealAction nativeRank payloadDigest nativeEmission physicalEmission
      referenceStrength State Address)
    {after : State}
    (hstep : CertifiedCoherenceGrowth.ProtectedTaskStep
      realization.core.capital.protectedReadout
      realization.core.capital.taskScore realization.baseState after) :
    OscillatoryCoreRealization.Guarantees realization.core realization.baseState after ∧
      OscillatoryMemoryRealization.Guarantees realization.memory ∧
      CrossLayerGuarantees realization ∧
      (realization.core.capital.phaseAlignment realization.baseState =
          realization.phaseIntegrity realization.core.substrate.phase ∧
        realization.core.capital.structuralRichness realization.baseState =
          UniversalCoherence.nestedStructuralRichness realization.richnessBase
            realization.richnessBeta realization.memory.foldNPD.hierarchy.depth) :=
  ⟨realization.core.coreConsequences hstep, realization.memory.guarantees,
    realization.crossLayerConsequences,
    realization.baseCapitalChannels_bound⟩

end OscillatoryFullMathematicalRealization

/-! ## Theorem metadata -/

def node_oscillatorySystem_validate_sound : NodeMeta :=
  { decl := ``OscillatorySystemRealization.validate_sound
    rung := 0
    kind := .proven
    root := .unrooted
    title := "OSCILLATORY REALIZATION RECEIPT KERNEL: one composed Boolean accepts iff six independently specified raw-receipt validators earn substrate, learning, computation, memory, capital/transaction, and custody meanings; conditional interface, not current-runtime conformance"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md OSR-C1" }

def node_CLRFiniteTempTask_localDescent : NodeMeta :=
  { decl := ``CLRFiniteTempTaskRealization.expectedTaskLoss_alongCLRLine_hasDerivAt
    rung := 0
    kind := .proven
    root := .rooted
    title := "CLR/TASK JUNCTION (EXPLICIT BRIDGE): when finite-temperature EP's exact task gradient is certified equal to negative CLR drift at one coupling state, expected task loss changes at -clrDrift^2 along the CLR tangent; the equality is a named realization premise"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md OSR-G3/G4" }

def node_oscillatoryMemory_exactRecovery : NodeMeta :=
  { decl := ``OscillatoryMemoryRealization.selectedPath_exactRecovery
    rung := 0
    kind := .proven
    root := .unrooted
    imports := ["receipt: EmittedNativeScoreReceipt", "receipt: EmittedPhysicalScoreReceipt"]
    title := "OSCILLATORY MEMORY REALIZATION: a Fold/NPD composition witness plus its winner margin preserves the physical candidate through quotienting and recursively returns through the deployed flat node to exactly its retained ordered archive leaves"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md OSR-G9" }

def node_oscillatoryCoreConsequences : NodeMeta :=
  { decl := ``OscillatoryCoreRealization.coreConsequences
    rung := 0
    kind := .proven
    root := .unrooted
    title := "OSCILLATORY MATHEMATICAL CORE: one explicit bundle simultaneously earns factor-correct reciprocal Kuramoto dynamics, separate directed-current decomposition, local CLR/EP task descent at -drift^2, NPD/Fold winner stability, and capital legality for a protected task step; runtime and semantic generation remain open"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md OSR-C1 / Phase 3" }

def node_fullOscillatoryMathematicalConsequences : NodeMeta :=
  { decl := ``OscillatoryFullMathematicalRealization.fullMathematicalConsequences
    rung := 0
    kind := .proven
    root := .unrooted
    imports := ["receipt: EmittedNativeScoreReceipt", "receipt: EmittedPhysicalScoreReceipt"]
    title := "CROSS-BOUND OSCILLATORY SYSTEM CORE: exact phase/mass/coupling/score/winner bindings join the reciprocal+directed oscillator, CLR/EP learning, quotient computation, NPD/Fold archive, winner stability, live-work, and capital-legality consequences in one theorem; constructing the bindings from runtime primitives remains OSR-C2"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md OSR-C1/C2" }

end Foundation.Rung0
