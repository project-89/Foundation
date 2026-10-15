import Mathlib
import Foundation.Meta

/-!
# Typed Nursery checkpoint transaction invariants

This file gives a small pure reference model for the Nursery checkpoint seam.  Identity, learned
state, causal metadata, and consequence ownership have distinct type parameters.  Answer-dependent
learning receives no constructor capable of changing identity, metadata, or ownership.  These are
type-level transaction invariants only; equivalence to a concrete serializer/runtime remains a
separate refinement proof.
-/

namespace Foundation.Rung0

open Foundation.Meta

/-- Minimal typed checkpoint state for one lineage. -/
structure NurseryCheckpoint (Identity Learned Metadata Owner : Type*) where
  immutableIdentity : Identity
  learnedState : Learned
  causalMetadata : Metadata
  consequenceOwner : Option Owner

/-- A restart in the pure checkpoint model reloads exactly the durable snapshot. -/
def NurseryCheckpoint.restart {Identity Learned Metadata Owner : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) := s

/-- Answer-dependent learning may replace learned state and nothing else. -/
def NurseryCheckpoint.learnFromAnswer {Identity Learned Metadata Owner Answer : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) (answer : Answer)
    (learn : Learned → Answer → Learned) : NurseryCheckpoint Identity Learned Metadata Owner :=
  { s with learnedState := learn s.learnedState answer }

/-- A lawful consequence transaction starts only from an unowned snapshot. -/
def NurseryCheckpoint.beginConsequence {Identity Learned Metadata Owner : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) (owner : Owner)
    (_ : s.consequenceOwner = none) : NurseryCheckpoint Identity Learned Metadata Owner :=
  { s with consequenceOwner := some owner }

/-- Restart preserves immutable lineage identity exactly. -/
theorem NurseryCheckpoint.restart_identity {Identity Learned Metadata Owner : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) :
    s.restart.immutableIdentity = s.immutableIdentity := rfl

/-- Restart preserves durable learned state exactly. -/
theorem NurseryCheckpoint.restart_learnedState {Identity Learned Metadata Owner : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) :
    s.restart.learnedState = s.learnedState := rfl

/-- Answer-dependent learning cannot alter immutable identity. -/
theorem NurseryCheckpoint.learnFromAnswer_identity
    {Identity Learned Metadata Owner Answer : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) (answer : Answer)
    (learn : Learned → Answer → Learned) :
    (s.learnFromAnswer answer learn).immutableIdentity = s.immutableIdentity := rfl

/-- Answer-dependent learning cannot alter causal execution metadata. -/
theorem NurseryCheckpoint.learnFromAnswer_metadata
    {Identity Learned Metadata Owner Answer : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) (answer : Answer)
    (learn : Learned → Answer → Learned) :
    (s.learnFromAnswer answer learn).causalMetadata = s.causalMetadata := rfl

/-- Answer-dependent learning cannot alter the in-flight consequence owner. -/
theorem NurseryCheckpoint.learnFromAnswer_owner
    {Identity Learned Metadata Owner Answer : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) (answer : Answer)
    (learn : Learned → Answer → Learned) :
    (s.learnFromAnswer answer learn).consequenceOwner = s.consequenceOwner := rfl

/-- Beginning a consequence transaction installs exactly one named owner. -/
theorem NurseryCheckpoint.beginConsequence_owner
    {Identity Learned Metadata Owner : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) (owner : Owner)
    (h : s.consequenceOwner = none) :
    (s.beginConsequence owner h).consequenceOwner = some owner := rfl

/-- The installed owner is unique by injectivity of `some`. -/
theorem NurseryCheckpoint.beginConsequence_owner_unique
    {Identity Learned Metadata Owner : Type*}
    (s : NurseryCheckpoint Identity Learned Metadata Owner) (owner owner' : Owner)
    (h : s.consequenceOwner = none)
    (howner : (s.beginConsequence owner h).consequenceOwner = some owner') :
    owner = owner' := by
  simpa [NurseryCheckpoint.beginConsequence] using Option.some.inj howner

def node_nurseryCheckpoint_learnFromAnswer_separation : NodeMeta :=
  { decl := ``NurseryCheckpoint.learnFromAnswer_metadata, rung := 0, kind := .proven, root := .controller,
    title := "NURSERY TYPED ANSWER-SEPARATION MODEL: answer-dependent learning can change only learned state and leaves causal metadata definitionally unchanged; SCOPE: pure reference transaction, not yet a concrete serializer/runtime refinement",
    paper := "LMHYP-0013 architecture boundary; Nursery checkpoint reference model" }

def node_nurseryCheckpoint_beginConsequence_owner_unique : NodeMeta :=
  { decl := ``NurseryCheckpoint.beginConsequence_owner_unique, rung := 0, kind := .proven, root := .controller,
    title := "NURSERY SINGLE-OWNER REFERENCE MODEL: a transaction begun from an unowned checkpoint installs one uniquely recoverable consequence owner; SCOPE: pure typed snapshot, not concurrency/runtime equivalence",
    paper := "LMHYP-0013 architecture boundary; Nursery checkpoint reference model" }

end Foundation.Rung0
