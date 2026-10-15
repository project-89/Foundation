/-
# Transactional growth semantics (scratch)

This module separates the Nursery's exact durable rollback from the behavior of a physical write.
The pure logical transaction can always abort back to its free base state.  A physical observation
is called restored only when an explicit equality receipt is supplied; absence of that receipt
routes the observation to quarantine.  No serializer, scheduler, concurrent runtime, or physical
device is claimed to refine this reference machine.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.NurseryTransactionLifecycle
import Foundation.Rung0_Substrate.CertifiedCoherenceGrowth

namespace Foundation.Rung0.TransactionalGrowthSemantics

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.CertifiedCoherenceGrowth

/-- The three machine-visible dispositions of a proposed growth transaction. -/
inductive OutcomeKind where
  | committed
  | restored
  | quarantined
  deriving DecidableEq, Repr

/-- An explicit physical restore receipt.  Equality is evidence, not inferred from logical abort. -/
structure ExactPhysicalRestoreReceipt {Physical : Type*}
    (before observed : Physical) : Prop where
  exactRestore : observed = before

/-- Evidence available at an aborted physical boundary.

`unavailable` does not assert that restoration is impossible.  It says only that this transaction
does not possess the exact receipt required to release the observed state from quarantine.
-/
inductive PhysicalRestoreEvidence {Physical : Type*}
    (before observed : Physical) : Type _ where
  | exact (receipt : ExactPhysicalRestoreReceipt before observed)
  | unavailable

/-- A transaction result indexed by the pre-write and observed physical states.

The `restored` constructor itself requires the explicit receipt.  Quarantined observations are
carried for diagnosis but are not installed into the durable logical state.
-/
inductive TransactionalGrowthOutcome (Logical Physical : Type*)
    (physicalBefore physicalObserved : Physical) where
  | committed (logicalAfter : Logical)
  | restored (logicalAfter : Logical)
      (receipt : ExactPhysicalRestoreReceipt physicalBefore physicalObserved)
  | quarantined (logicalAfter : Logical)

namespace TransactionalGrowthOutcome

variable {Logical Physical : Type*} {physicalBefore physicalObserved : Physical}

/-- Durable logical state selected by the transaction boundary. -/
def logicalState :
    TransactionalGrowthOutcome Logical Physical physicalBefore physicalObserved → Logical
  | .committed logicalAfter => logicalAfter
  | .restored logicalAfter _ => logicalAfter
  | .quarantined logicalAfter => logicalAfter

/-- Observable disposition, deliberately separate from the durable logical state. -/
def kind :
    TransactionalGrowthOutcome Logical Physical physicalBefore physicalObserved → OutcomeKind
  | .committed _ => .committed
  | .restored _ _ => .restored
  | .quarantined _ => .quarantined

end TransactionalGrowthOutcome

section PureLifecycle

variable {Identity Learned Metadata Owner Physical : Type*}

/-- Begin from a free checkpoint and commit exactly the proposed learned state. -/
def commitFromFree
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (nextLearned : Learned) : NurseryTxnState Identity Learned Metadata Owner :=
  let active := base.beginConsequence owner hfree
  active.commitConsequence owner (by rfl) nextLearned

/-- Begin from a free checkpoint and abort the in-flight logical transaction. -/
def abortFromFree
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none) :
    NurseryTxnState Identity Learned Metadata Owner :=
  (base.beginConsequence owner hfree).abortConsequence

/-- Logical rollback is exact for the entire versioned checkpoint. -/
theorem abortFromFree_eq_base
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none) :
    abortFromFree base owner hfree = base := by
  exact NurseryTxnState.begin_abort_roundtrip base owner hfree

/-- A commit outcome installs the pure reference-machine commit as its durable state. -/
def commitOutcome
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (nextLearned : Learned) (physicalBefore physicalObserved : Physical) :
    TransactionalGrowthOutcome
      (NurseryTxnState Identity Learned Metadata Owner) Physical
      physicalBefore physicalObserved :=
  .committed (commitFromFree base owner hfree nextLearned)

/-- Abort settlement: an exact physical receipt releases a restored result; no receipt quarantines
the observation.  Both branches retain the same exact logical rollback.
-/
def settleAbort
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : Physical)
    (evidence : PhysicalRestoreEvidence physicalBefore physicalObserved) :
    TransactionalGrowthOutcome
      (NurseryTxnState Identity Learned Metadata Owner) Physical
      physicalBefore physicalObserved :=
  match evidence with
  | .exact receipt => .restored (abortFromFree base owner hfree) receipt
  | .unavailable => .quarantined (abortFromFree base owner hfree)

theorem commitOutcome_kind
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (nextLearned : Learned) (physicalBefore physicalObserved : Physical) :
    (commitOutcome base owner hfree nextLearned physicalBefore physicalObserved).kind =
      .committed := rfl

theorem commitOutcome_logicalState
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (nextLearned : Learned) (physicalBefore physicalObserved : Physical) :
    (commitOutcome base owner hfree nextLearned physicalBefore physicalObserved).logicalState =
      commitFromFree base owner hfree nextLearned := rfl

/-- Every abort disposition rolls the durable logical state back exactly. -/
theorem settleAbort_logicalState_eq_base
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : Physical)
    (evidence : PhysicalRestoreEvidence physicalBefore physicalObserved) :
    (settleAbort base owner hfree physicalBefore physicalObserved evidence).logicalState =
      base := by
  cases evidence <;>
    change abortFromFree base owner hfree = base <;>
    exact abortFromFree_eq_base base owner hfree

/-- An explicit receipt produces the restored disposition. -/
theorem settleAbort_exact_kind
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : Physical)
    (receipt : ExactPhysicalRestoreReceipt physicalBefore physicalObserved) :
    (settleAbort base owner hfree physicalBefore physicalObserved
      (.exact receipt)).kind = .restored := rfl

/-- The physical equality in a restored branch comes only from the explicit receipt. -/
theorem physical_eq_before_of_exactRestore
    {physicalBefore physicalObserved : Physical}
    (receipt : ExactPhysicalRestoreReceipt physicalBefore physicalObserved) :
    physicalObserved = physicalBefore :=
  receipt.exactRestore

/-- Without an exact restore receipt, the physical observation is quarantined. -/
theorem settleAbort_unavailable_kind
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : Physical) :
    (settleAbort base owner hfree physicalBefore physicalObserved
      (.unavailable)).kind = .quarantined := rfl

/-- Exact logical abort is a certified rollback for every chosen learned-state capital measure. -/
theorem settleAbort_certifiedRollback
    (capitalMeasure : Learned → ℝ)
    (base : NurseryTxnState Identity Learned Metadata Owner)
    (owner : Owner) (hfree : base.checkpoint.consequenceOwner = none)
    (physicalBefore physicalObserved : Physical)
    (evidence : PhysicalRestoreEvidence physicalBefore physicalObserved) :
    CertifiedStep (nurseryLearnedCapital capitalMeasure) base
      (settleAbort base owner hfree physicalBefore physicalObserved evidence).logicalState := by
  rw [settleAbort_logicalState_eq_base base owner hfree physicalBefore physicalObserved evidence]
  exact CertifiedStep.rollback base

end PureLifecycle

/-! ## Bounded theorem-graph surface -/

def node_settleAbort_unavailable_kind : NodeMeta :=
  { decl := ``settleAbort_unavailable_kind
    rung := 0
    kind := .proven
    root := .controller
    title := "PHYSICALLY HONEST ABORT DISPOSITION: an abort without an exact restore receipt is quarantined; the restored branch is available only through ExactPhysicalRestoreReceipt, while durable logical rollback remains exact"
    paper := "TransactionalGrowthSemantics.lean; NurseryTransactionLifecycle.lean" }

end Foundation.Rung0.TransactionalGrowthSemantics
