import Foundation.Rung0_Substrate.NurseryTransactionInvariants

/-!
# Pure Nursery transaction lifecycle

This module extends the typed Nursery checkpoint model with a versioned, pure reference machine.
A consequence transaction may be begun only from an unowned state.  Abort clears ownership without
changing any durable field or the version.  Commit clears ownership, installs the proposed learned
state, and advances the natural-number version exactly once.

`NurseryTxnTicket` is a comparison-and-swap witness supplied as data: `tryCommit` accepts it only
when both the expected version and expected owner match the current state.  The only equality
assumption is `DecidableEq Owner`; learned state is never compared.

This is not a refinement theorem for a serializer, filesystem, scheduler, database, or concurrent
executor.  Those systems need separate simulation/refinement proofs.
-/

namespace Foundation.Rung0

open Foundation.Meta

/-- A checkpoint paired with its monotone commit version. -/
structure NurseryTxnState (Identity Learned Metadata Owner : Type*) where
  checkpoint : NurseryCheckpoint Identity Learned Metadata Owner
  version : Nat

/-- Data carried by a compare-and-swap commit attempt. -/
structure NurseryTxnTicket (Owner : Type*) where
  expectedVersion : Nat
  expectedOwner : Owner

namespace NurseryTxnState

/-- Begin a consequence transaction without advancing the durable commit version. -/
def beginConsequence {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) (owner : Owner)
    (hfree : s.checkpoint.consequenceOwner = none) :
    NurseryTxnState Identity Learned Metadata Owner :=
  { s with checkpoint := s.checkpoint.beginConsequence owner hfree }

/-- Abort the in-flight consequence: clear ownership and preserve every durable field. -/
def abortConsequence {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) :
    NurseryTxnState Identity Learned Metadata Owner :=
  { s with checkpoint := { s.checkpoint with consequenceOwner := none } }

/-- Commit a proposed learned state for the current owner and advance the version exactly once. -/
def commitConsequence {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) (owner : Owner)
    (_ : s.checkpoint.consequenceOwner = some owner) (nextLearned : Learned) :
    NurseryTxnState Identity Learned Metadata Owner :=
  { checkpoint :=
      { s.checkpoint with learnedState := nextLearned, consequenceOwner := none }
    version := s.version + 1 }

/-- CAS-style commit: reject a stale version or wrong owner, otherwise commit. -/
def tryCommit {Identity Learned Metadata Owner : Type*} [DecidableEq Owner]
    (s : NurseryTxnState Identity Learned Metadata Owner) (ticket : NurseryTxnTicket Owner)
    (nextLearned : Learned) : Option (NurseryTxnState Identity Learned Metadata Owner) :=
  if _hver : s.version = ticket.expectedVersion then
    if howner : s.checkpoint.consequenceOwner = some ticket.expectedOwner then
      some (s.commitConsequence ticket.expectedOwner howner nextLearned)
    else
      none
  else
    none

theorem commitConsequence_owner_cleared {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) (owner : Owner)
    (howner : s.checkpoint.consequenceOwner = some owner) (nextLearned : Learned) :
    (s.commitConsequence owner howner nextLearned).checkpoint.consequenceOwner = none := rfl

theorem commitConsequence_identity {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) (owner : Owner)
    (howner : s.checkpoint.consequenceOwner = some owner) (nextLearned : Learned) :
    (s.commitConsequence owner howner nextLearned).checkpoint.immutableIdentity =
      s.checkpoint.immutableIdentity := rfl

theorem commitConsequence_learnedState {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) (owner : Owner)
    (howner : s.checkpoint.consequenceOwner = some owner) (nextLearned : Learned) :
    (s.commitConsequence owner howner nextLearned).checkpoint.learnedState = nextLearned := rfl

theorem commitConsequence_metadata {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) (owner : Owner)
    (howner : s.checkpoint.consequenceOwner = some owner) (nextLearned : Learned) :
    (s.commitConsequence owner howner nextLearned).checkpoint.causalMetadata =
      s.checkpoint.causalMetadata := rfl

theorem commitConsequence_version {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) (owner : Owner)
    (howner : s.checkpoint.consequenceOwner = some owner) (nextLearned : Learned) :
    (s.commitConsequence owner howner nextLearned).version = s.version + 1 := rfl

theorem abortConsequence_owner_cleared {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) :
    s.abortConsequence.checkpoint.consequenceOwner = none := rfl

theorem abortConsequence_identity {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) :
    s.abortConsequence.checkpoint.immutableIdentity = s.checkpoint.immutableIdentity := rfl

theorem abortConsequence_learnedState {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) :
    s.abortConsequence.checkpoint.learnedState = s.checkpoint.learnedState := rfl

theorem abortConsequence_metadata {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) :
    s.abortConsequence.checkpoint.causalMetadata = s.checkpoint.causalMetadata := rfl

theorem abortConsequence_version {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) :
    s.abortConsequence.version = s.version := rfl

/-- Beginning and then aborting is an exact round trip for an initially unowned state. -/
theorem begin_abort_roundtrip {Identity Learned Metadata Owner : Type*}
    (s : NurseryTxnState Identity Learned Metadata Owner) (owner : Owner)
    (hfree : s.checkpoint.consequenceOwner = none) :
    (s.beginConsequence owner hfree).abortConsequence = s := by
  cases s with
  | mk checkpoint version =>
      cases checkpoint with
      | mk identity learned metadata consequenceOwner =>
          change consequenceOwner = none at hfree
          subst consequenceOwner
          rfl

/-- Hostile control: a stale version is rejected even when owner data might otherwise match. -/
theorem tryCommit_stale {Identity Learned Metadata Owner : Type*} [DecidableEq Owner]
    (s : NurseryTxnState Identity Learned Metadata Owner) (ticket : NurseryTxnTicket Owner)
    (nextLearned : Learned) (hstale : s.version ≠ ticket.expectedVersion) :
    s.tryCommit ticket nextLearned = none := by
  simp [tryCommit, hstale]

/-- Hostile control: a wrong owner is rejected even at the expected version. -/
theorem tryCommit_wrongOwner {Identity Learned Metadata Owner : Type*} [DecidableEq Owner]
    (s : NurseryTxnState Identity Learned Metadata Owner) (ticket : NurseryTxnTicket Owner)
    (nextLearned : Learned)
    (hver : s.version = ticket.expectedVersion)
    (hwrong : s.checkpoint.consequenceOwner ≠ some ticket.expectedOwner) :
    s.tryCommit ticket nextLearned = none := by
  simp [tryCommit, hver, hwrong]

/-- Matching owner and version return exactly the committed reference state. -/
theorem tryCommit_valid {Identity Learned Metadata Owner : Type*} [DecidableEq Owner]
    (s : NurseryTxnState Identity Learned Metadata Owner) (ticket : NurseryTxnTicket Owner)
    (nextLearned : Learned)
    (hver : s.version = ticket.expectedVersion)
    (howner : s.checkpoint.consequenceOwner = some ticket.expectedOwner) :
    s.tryCommit ticket nextLearned =
      some (s.commitConsequence ticket.expectedOwner howner nextLearned) := by
  simp [tryCommit, hver, howner]

/-- A successful CAS commit clears ownership, installs learned state, and increments version. -/
theorem tryCommit_valid_fields {Identity Learned Metadata Owner : Type*} [DecidableEq Owner]
    (s out : NurseryTxnState Identity Learned Metadata Owner) (ticket : NurseryTxnTicket Owner)
    (nextLearned : Learned)
    (hver : s.version = ticket.expectedVersion)
    (howner : s.checkpoint.consequenceOwner = some ticket.expectedOwner)
    (hsuccess : s.tryCommit ticket nextLearned = some out) :
    out.checkpoint.immutableIdentity = s.checkpoint.immutableIdentity ∧
      out.checkpoint.learnedState = nextLearned ∧
      out.checkpoint.causalMetadata = s.checkpoint.causalMetadata ∧
      out.checkpoint.consequenceOwner = none ∧
      out.version = s.version + 1 := by
  rw [tryCommit_valid s ticket nextLearned hver howner] at hsuccess
  have hout : out = s.commitConsequence ticket.expectedOwner howner nextLearned :=
    Option.some.inj hsuccess.symm
  subst out
  exact ⟨rfl, rfl, rfl, rfl, rfl⟩

end NurseryTxnState

def node_nurseryTxn_begin_abort_roundtrip : NodeMeta :=
  { decl := ``NurseryTxnState.begin_abort_roundtrip, rung := 0, kind := .proven, root := .controller,
    title := "NURSERY PURE ABORT ROUNDTRIP: beginning then aborting an unowned reference transaction restores the entire versioned checkpoint exactly; SCOPE: pure typed model, not serializer/filesystem/scheduler refinement",
    paper := "Nursery transaction lifecycle; LMHYP-0013 typed checkpoint boundary" }

def node_nurseryTxn_tryCommit_rejects_stale : NodeMeta :=
  { decl := ``NurseryTxnState.tryCommit_stale, rung := 0, kind := .proven, root := .controller,
    title := "NURSERY CAS STALE-TICKET REJECTION: a mismatched expected version returns none before any pure state transition; SCOPE: reference machine, not concurrent-executor equivalence",
    paper := "Nursery transaction lifecycle; compare-and-swap hostile control" }

def node_nurseryTxn_tryCommit_rejects_wrongOwner : NodeMeta :=
  { decl := ``NurseryTxnState.tryCommit_wrongOwner, rung := 0, kind := .proven, root := .controller,
    title := "NURSERY CAS WRONG-OWNER REJECTION: at the expected version, a mismatched consequence owner returns none; SCOPE: decidable owner equality in a pure reference machine",
    paper := "Nursery transaction lifecycle; single-owner hostile control" }

def node_nurseryTxn_tryCommit_valid_fields : NodeMeta :=
  { decl := ``NurseryTxnState.tryCommit_valid_fields, rung := 0, kind := .proven, root := .controller,
    title := "NURSERY CAS VALID COMMIT: matching owner and version preserve identity and metadata, install learned state, clear ownership, and increment version once; SCOPE: pure reference transition only",
    paper := "Nursery transaction lifecycle; typed commit boundary" }

end Foundation.Rung0
