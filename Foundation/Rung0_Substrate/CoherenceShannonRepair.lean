/-
Rung 0 — conditional physical-current interpretation and deterministic Shannon
damage/repair accounting for the frozen budget-one authorizer.

No bridge in this file is global: a concrete experiment must supply its current,
residual-power, and candidate-representation witnesses.  Loss algebra proves no
bootstrap interval, empirical sign, or R35 verdict.
-/
import Mathlib
import Foundation.Rung0_Substrate.FrozenPhysicalCandidateLaw
import Foundation.Rung0_Substrate.ValueCurrentResidualPowerBridge
import Foundation.Rung0_Substrate.FiedlerEdgeIntegrity

namespace Foundation.Rung0

open scoped BigOperators

/-! ## H. Honest oscillator/current interpretation -/

/-- Explicit representation relation from a selected formal candidate to its
payload, owner-phase receipt, and measured path state. -/
structure SelectedPathRepresentation {candidate digest : Type*}
    (selected : candidate) (payloadDigest : candidate → digest)
    (phaseReceipt : CandidateOwnerPhaseUnitReceipt candidate)
    (stateOf : candidate → FoldDepthState)
    (representedPayload : digest) (representedPhase : ThreeOwnerPhaseUnits)
    (representedState : FoldDepthState) : Prop where
  payload_binding : representedPayload = payloadDigest selected
  phase_binding : representedPhase = phaseReceipt.phaseUnits selected
  state_binding : representedState = stateOf selected

/-- Honest name for the model-specific assumption: representations for the
selected physical and native candidates are bound to payload, phase, and state,
and current dominance is an additional premise rather than a derived feature. -/
structure AssumedSelectedPathCurrentDominance {candidate digest : Type*}
    (physical native : candidate) (payloadDigest : candidate → digest)
    (phaseReceipt : CandidateOwnerPhaseUnitReceipt candidate)
    (stateOf : candidate → FoldDepthState)
    (pathState nativeState : FoldDepthState) where
  physicalPayload : digest
  nativePayload : digest
  physicalPhase : ThreeOwnerPhaseUnits
  nativePhase : ThreeOwnerPhaseUnits
  physical_representation : SelectedPathRepresentation physical payloadDigest phaseReceipt
    stateOf physicalPayload physicalPhase pathState
  native_representation : SelectedPathRepresentation native payloadDigest phaseReceipt
    stateOf nativePayload nativePhase nativeState
  candidate_is_resolved_path : physical ≠ native
  current_integrity : CurrentIntegrityDominates pathState nativeState

/-- The narrow physical interpretation licensed by the two locks and an
explicit current bridge. -/
structure ResolvedPhysicalTransportWinner {candidate : Type*}
    (deployed physical native : candidate)
    (pathState nativeState : FoldDepthState)
    (ownerCoherence : candidate → ℤ) : Prop where
  deployed_is_physical : deployed = physical
  resolved_alternative : physical ≠ native
  owner_resultant_nonweakening : ownerCoherence native ≤ ownerCoherence physical
  directed_current_integrity : CurrentIntegrityDominates pathState nativeState

theorem frozenActiveDeployment_is_resolved_transport
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength)
    (stateOf : candidate → FoldDepthState) (pathState nativeState : FoldDepthState)
    (hactive : r.active)
    (hbridge : AssumedSelectedPathCurrentDominance r.selector.physical r.selector.native
      payloadDigest r.ownerPhaseReceipt stateOf pathState nativeState) :
    ResolvedPhysicalTransportWinner r.deployed r.selector.physical r.selector.native
      pathState nativeState r.coherence := by
  refine ⟨?_, hactive.1, hactive.2.2, hbridge.current_integrity⟩
  simp [FrozenDeploymentLawReceipt.deployed, hactive]

/-- Conditional transfer from the physical interpretation to actual directed
residual power.  Both one-sided empirical bridge inequalities remain premises. -/
theorem resolvedTransport_residualPower_of_bridge {candidate : Type*} {m n : ℕ}
    (deployed physical native : candidate)
    (pathState nativeState : FoldDepthState) (ownerCoherence : candidate → ℤ)
    (Kp : Fin m → Fin m → ℝ) (φp : EuclideanSpace ℝ (Fin m))
    (Kn : Fin n → Fin n → ℝ) (φn : EuclideanSpace ℝ (Fin n))
    (hresolved : ResolvedPhysicalTransportWinner deployed physical native
      pathState nativeState ownerCoherence)
    (hbridge : ValueCurrentResidualPowerBridge pathState nativeState Kp φp Kn φn) :
    DisruptiveInjectionNoGreater Kp φp Kn φn ∧
      GroundedRelaxationNoWeaker pathState nativeState :=
  currentIntegrityDominates_residualPower_groundedRelaxation
    pathState nativeState Kp φp Kn φn hresolved.directed_current_integrity hbridge

/-- The scientifically distinct measured channels.  Merely packaging them
together creates no equality or implication between them. -/
structure PhysicalMeasurementChannels where
  amplitudeResidualStrength : ℝ
  phaseCoherencePower : ℝ
  directedCurrentIntegrity : ℝ
  directedResidualPower : ℝ
  fiedlerConnectivity : ℝ
  shannonTargetLoss : ℝ

/-- A bounded-proxy hypothesis is deliberately explicit and one-sided. -/
def PhysicalActionBoundedProxy
    (physicalAction measuredChannel proxyError : ℝ) : Prop :=
  0 ≤ proxyError ∧ |physicalAction - measuredChannel| ≤ proxyError

theorem physicalAction_proxy_interval
    (physicalAction measuredChannel proxyError : ℝ)
    (h : PhysicalActionBoundedProxy physicalAction measuredChannel proxyError) :
    measuredChannel - proxyError ≤ physicalAction ∧
      physicalAction ≤ measuredChannel + proxyError := by
  rcases h with ⟨_, h⟩
  have hb := abs_le.mp h
  constructor <;> linarith

/-! ## I. Deterministic Shannon damage and repair accounting -/

/-- Four lower-is-better losses for one matched cell. -/
structure ShannonRepairLosses where
  folded : ℝ
  nativeUnfold : ℝ
  coherentPhysicalUnfold : ℝ
  exactBudgetRandomUnfold : ℝ

/-- Fold damage relative to native unfold.  Positive means folding increased
target negative log-likelihood. -/
def foldDamage (loss : ShannonRepairLosses) : ℝ :=
  loss.folded - loss.nativeUnfold

/-- Damage repaired by coherent physical unfold, relative to Fold floor. -/
def physicalDamageRecovered (loss : ShannonRepairLosses) : ℝ :=
  loss.folded - loss.coherentPhysicalUnfold

/-- Recovery fraction is total.  It is meaningful only under positive Fold
damage; otherwise the frozen convention here returns zero. -/
noncomputable def damageRecoveryFraction (loss : ShannonRepairLosses) : ℝ :=
  if 0 < foldDamage loss
  then physicalDamageRecovered loss / foldDamage loss
  else 0

/-- Positive means the coherent choice has lower NLL than the exact-budget
random null. -/
def coherentSpecificAdvantage (loss : ShannonRepairLosses) : ℝ :=
  loss.exactBudgetRandomUnfold - loss.coherentPhysicalUnfold

/-- Deterministic, non-statistical premises corresponding to the cellwise
R35 repair requirements.  The quarter-recovery premise is cross-multiplied so
the theorem, rather than the witness, performs the division algebra. -/
structure DeterministicShannonRepairGate (loss : ShannonRepairLosses) : Prop where
  fold_damage_positive : 0 < foldDamage loss
  physical_improves_fold : loss.coherentPhysicalUnfold < loss.folded
  quarter_recovery_crossmultiplied :
    foldDamage loss ≤ 4 * physicalDamageRecovered loss
  physical_beats_native : loss.coherentPhysicalUnfold < loss.nativeUnfold
  physical_beats_exact_budget_random :
    loss.coherentPhysicalUnfold < loss.exactBudgetRandomUnfold

theorem deterministicShannonRepair_conclusions (loss : ShannonRepairLosses)
    (h : DeterministicShannonRepairGate loss) :
    0 < foldDamage loss ∧
    0 < physicalDamageRecovered loss ∧
    (1 / 4 : ℝ) ≤ damageRecoveryFraction loss ∧
    0 < coherentSpecificAdvantage loss := by
  have hd : 0 < foldDamage loss := h.fold_damage_positive
  have hr : 0 < physicalDamageRecovered loss := by
    unfold physicalDamageRecovered
    linarith [h.physical_improves_fold]
  have hfrac : (1 / 4 : ℝ) ≤ damageRecoveryFraction loss := by
    rw [damageRecoveryFraction, if_pos hd]
    apply (le_div_iff₀ hd).2
    linarith [h.quarter_recovery_crossmultiplied]
  have ha : 0 < coherentSpecificAdvantage loss := by
    unfold coherentSpecificAdvantage
    linarith [h.physical_beats_exact_budget_random]
  exact ⟨hd, hr, hfrac, ha⟩

/-- R35 aggregates damage and recovery over the active cells before dividing;
it does not average the per-cell recovery fractions. -/
def aggregateFoldDamage {cell : Type*} (cells : Finset cell)
    (loss : cell → ShannonRepairLosses) : ℝ :=
  ∑ c ∈ cells, foldDamage (loss c)

def aggregatePhysicalDamageRecovered {cell : Type*} (cells : Finset cell)
    (loss : cell → ShannonRepairLosses) : ℝ :=
  ∑ c ∈ cells, physicalDamageRecovered (loss c)

noncomputable def aggregateDamageRecoveryFraction {cell : Type*}
    (cells : Finset cell) (loss : cell → ShannonRepairLosses) : ℝ :=
  if 0 < aggregateFoldDamage cells loss
  then aggregatePhysicalDamageRecovered cells loss / aggregateFoldDamage cells loss
  else 0

theorem aggregateDamageRecoveryFraction_quarter {cell : Type*}
    (cells : Finset cell) (loss : cell → ShannonRepairLosses)
    (hdamage : 0 < aggregateFoldDamage cells loss)
    (hquarter : aggregateFoldDamage cells loss ≤
      4 * aggregatePhysicalDamageRecovered cells loss) :
    (1 / 4 : ℝ) ≤ aggregateDamageRecoveryFraction cells loss := by
  rw [aggregateDamageRecoveryFraction, if_pos hdamage]
  apply (le_div_iff₀ hdamage).2
  linarith

/-- The deployed loss follows the authorizer: physical on active cells and
byte-identical native fallback otherwise. -/
noncomputable def deployedRepairLoss (active : Prop) [Decidable active]
    (loss : ShannonRepairLosses) : ℝ :=
  if active then loss.coherentPhysicalUnfold else loss.nativeUnfold

@[simp] theorem deployedRepairLoss_active (loss : ShannonRepairLosses) :
    deployedRepairLoss True loss = loss.coherentPhysicalUnfold := by
  simp [deployedRepairLoss]

@[simp] theorem deployedRepairLoss_inactive (loss : ShannonRepairLosses) :
    deployedRepairLoss False loss = loss.nativeUnfold := by
  simp [deployedRepairLoss]

/-- Exact native fallback under any proposition known to be inactive. -/
theorem deployedRepairLoss_eq_native_of_inactive (active : Prop) [Decidable active]
    (loss : ShannonRepairLosses) (h : ¬ active) :
    deployedRepairLoss active loss = loss.nativeUnfold := by
  simp [deployedRepairLoss, h]

/-- Inactive cells contribute exactly zero deployed-minus-native damage, so
adding them to an active-cell sum cannot manufacture an inactive effect. -/
theorem inactiveCells_sum_zero {cell : Type*} [DecidableEq cell]
    (cells : Finset cell) (active : cell → Prop) [DecidablePred active]
    (loss : cell → ShannonRepairLosses)
    (hinactive : ∀ c ∈ cells, ¬ active c) :
    ∑ c ∈ cells,
      (deployedRepairLoss (active c) (loss c) - (loss c).nativeUnfold) = 0 := by
  apply Finset.sum_eq_zero
  intro c hc
  simp [deployedRepairLoss, hinactive c hc]

/-- Splitting a finite grid into active and inactive cells leaves the total
deployed-minus-native contrast equal to the active contribution alone. -/
theorem deployedContrast_eq_active_sum {cell : Type*} [DecidableEq cell]
    (cells : Finset cell) (active : cell → Bool)
    (loss : cell → ShannonRepairLosses) :
    ∑ c ∈ cells,
        (deployedRepairLoss (active c = true) (loss c) - (loss c).nativeUnfold) =
      ∑ c ∈ cells.filter (fun c ↦ active c = true),
        ((loss c).coherentPhysicalUnfold - (loss c).nativeUnfold) := by
  classical
  rw [Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro c hc
  by_cases ha : active c = true
  · simp [deployedRepairLoss, ha]
  · simp [deployedRepairLoss, ha]

/-- Deterministic gate composition records only supplied pointwise facts.  It
does not prove confidence intervals, effect signs in data, or an R35 pass. -/
def AllActiveCellsPass {cell : Type*}
    (active : cell → Prop) (loss : cell → ShannonRepairLosses) : Prop :=
  ∀ c, active c → DeterministicShannonRepairGate (loss c)

theorem allActiveCells_quarter_recovery {cell : Type*}
    (active : cell → Prop) (loss : cell → ShannonRepairLosses)
    (h : AllActiveCellsPass active loss) {c : cell} (hc : active c) :
    (1 / 4 : ℝ) ≤ damageRecoveryFraction (loss c) :=
  (deterministicShannonRepair_conclusions (loss c) (h c hc)).2.2.1

end Foundation.Rung0
