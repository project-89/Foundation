/- Uncompiled translation instrument candidate. No scientific verdict.
Actual reference calls, same input bytes, full control snapshots. -/
import Foundation.Rung0_Substrate.ExecutableAssociationController
import Lean

open Lean
open Foundation.Rung0.BoundedLocalAssociationLearning

namespace SH06Translation
namespace E
export Foundation.Rung0.ExecutableAssociationKernel
  (cutoff predict alignment train guardedTrain)
end E
namespace C
export Foundation.Rung0.ExecutableAssociationController
  (Runtime fresh busy sense read query observe advance materialize expand
   checkpoint restart decodeWire unpack)
end C
abbrev Control := Foundation.Rung0.ContinualAssociationControls.Control

theorem acquisition_refines (k : State) (i : Cell) (observed : Bool) (w : TrainingWords) :
    E.guardedTrain k i false (E.alignment observed false) w =
      Foundation.Rung0.ContinualAssociationLineage.execute k (i, observed) w := rfl

structure ActiveControl where
  decoded : Option Cell
  prediction : Option Bool
  observed : Option Bool
  permitted : Bool
  remaining : Fin 9
  saturation : Bool

def embed (c : ActiveControl) : Control :=
  { decoded := c.decoded, prediction := c.prediction, observed := c.observed,
    permitted := c.permitted, remaining := c.remaining, saturation := c.saturation }

def defaultFields (c : Control) : Bool :=
  !c.probe && c.boundary.val == 0 && !c.branch && c.trial.val == 0 &&
  c.step.val == 0 && c.polynomial.val == 0 && c.minusTotal.val == 16384 &&
  c.plusTotal.val == 16384 && c.contrastNumerator.val == 32768 && c.proposal.val == 65536

theorem embed_default_fields (c : ActiveControl) : defaultFields (embed c) = true := by
  norm_num [defaultFields, embed]

structure Request where
  id : String
  kind : String
  memory : Array Int := #[0, 0]
  argument : Int := 0
  sample : Nat := 0
  cue : Bool := false
  observed : Bool := false
  cell : Nat := 0
  tape : Nat := 0
  wire : Nat := 0
  deriving FromJson

def checked {α : Type} (x : Except String α) : IO α :=
  match x with
  | .ok value => pure value
  | .error message => throw (IO.userError message)

def bounded (n limit : Nat) : IO (Fin limit) :=
  if h : n < limit then pure ⟨n, h⟩ else throw (IO.userError "out of domain")

def innovation (b : ByteArray) (offset : Nat) : Innovation :=
  (b[offset]!.toNat == 1,
   ⟨(b[offset+1]!.toNat + 256*b[offset+2]!.toNat) % 65536, Nat.mod_lt _ (by decide)⟩)

def predictionWords (b : ByteArray) : Fin 6 → Innovation :=
  fun step => innovation b (3*step.val)

def trainingWords (b : ByteArray) : TrainingWords :=
  fun plus trial step => innovation b
    (3*((if plus then 16384 else 0)*6 + trial.val*6 + step.val))

def getTape (tapes : Array ByteArray) (index length : Nat) : IO ByteArray := do
  if index ≥ tapes.size then throw (IO.userError "absent tape")
  let bytes := tapes[index]!
  unless bytes.size == length do throw (IO.userError "wrong tape length")
  for offset in List.range (length/3) do
    unless bytes[3*offset]!.toNat ≤ 1 do throw (IO.userError "noncanonical hold")
  return bytes

def memoryJson (k : State) : Json := toJson #[k 0, k 1]

def controlJson (c : Control) : Json := Json.mkObj [
  ("decoded", toJson (c.decoded.map Fin.val)), ("probe", toJson c.probe),
  ("prediction", toJson c.prediction), ("observed", toJson c.observed),
  ("permitted", toJson c.permitted), ("remaining", toJson c.remaining.val),
  ("saturation", toJson c.saturation), ("boundary", toJson c.boundary.val),
  ("branch", toJson c.branch), ("trial", toJson c.trial.val), ("step", toJson c.step.val),
  ("polynomial", toJson c.polynomial.val), ("minusTotal", toJson c.minusTotal.val),
  ("plusTotal", toJson c.plusTotal.val), ("contrastNumerator", toJson c.contrastNumerator.val),
  ("proposal", toJson c.proposal.val)]

def stateJson (s : C.Runtime) : Json := Json.mkObj [
  ("memory", memoryJson s.memory),
  ("pending", toJson (s.pending.map (fun (i, p) => (i.val, p)))),
  ("control", controlJson s.control)]

def initialProof (k : State) : IO (PLift (Initial k)) :=
  if h : |k 0| ≤ 32768 ∧ |k 1| ≤ 32768 then
    pure ⟨by intro i; fin_cases i; exact h.1; exact h.2⟩
  else throw (IO.userError "inadmissible state")

def compact (s : C.Runtime) : C.Runtime :=
  { s with memory := C.expand (C.materialize s.memory) }

def step (s : C.Runtime) (r : Request) (tapes : Array ByteArray) : IO (C.Runtime × Json) := do
  match r.kind with
  | "fresh" =>
    unless r.memory.size == 2 do throw (IO.userError "wrong memory width")
    let k : State := fun i => r.memory[i.val]!
    let _ ← initialProof k
    return (C.fresh k, Json.null)
  | "cutoff" =>
    unless -65536 ≤ r.argument && r.argument ≤ 65536 do throw (IO.userError "cutoff domain")
    return (s, toJson (E.cutoff r.argument))
  | "sense" =>
    let sample ← bounded r.sample 131073
    return (s, toJson ((C.sense sample).map Fin.val))
  | "predict" =>
    unless -32768 ≤ r.argument && r.argument ≤ 32768 do throw (IO.userError "predict domain")
    let tape ← getTape tapes r.tape 18
    return (s, toJson (E.predict r.argument r.cue (predictionWords tape)))
  | "train" =>
    let cell ← bounded r.cell 2
    let tape ← getTape tapes r.tape 589824
    let words := trainingWords tape
    let raw := C.materialize (E.train s.memory cell r.cue r.observed words)
    let next := E.guardedTrain s.memory cell r.cue r.observed words
    return (compact {s with memory := next}, Json.mkObj [
      ("proposal", toJson #[raw.1, raw.2]),
      ("saturated", toJson (decide (32768 < |(C.expand raw) cell|)))])
  | "acquire" =>
    let sample ← bounded r.sample 131073
    let tape ← getTape tapes r.tape 589824
    if C.busy s then return (s, Json.null)
    match C.sense sample with
    | none => return (s, Json.null)
    | some cell =>
      let next := E.guardedTrain s.memory cell false
        (E.alignment r.observed false) (trainingWords tape)
      return (compact {s with memory := next}, Json.null)
  | "query" =>
    let sample ← bounded r.sample 131073
    let tape ← getTape tapes r.tape 18
    let next := C.query s sample r.cue (predictionWords tape)
    return (next.1, toJson next.2)
  | "observe" => return (C.observe s r.observed, Json.null)
  | "advance" =>
    let tape ← getTape tapes r.tape 589824
    return (compact (C.advance s (trainingWords tape)), Json.null)
  | "checkpoint" =>
    let h ← initialProof s.memory
    return (s, toJson (C.checkpoint s.memory h.down).val)
  | "restart" =>
    let h ← initialProof s.memory
    match C.restart s.memory h.down with
    | none => throw (IO.userError "restart refused admitted memory")
    | some next => return (compact next, Json.null)
  | "decode" =>
    let wire ← bounded r.wire (2^34)
    return (s, match C.decodeWire wire with
      | none => Json.null
      | some decoded => memoryJson (C.unpack decoded))
  | _ => throw (IO.userError "unknown operation")

def main (args : List String) : IO UInt32 := do
  let [directory] := args | throw (IO.userError "one fixture directory required")
  let root : System.FilePath := directory
  let input ← IO.FS.readFile (root / "requests.json")
  let json ← checked (Json.parse input)
  let requests : Array Request ← checked (fromJson? json)
  unless requests.size == 399 do throw (IO.userError "wrong frozen request count")
  let mut tapes := #[]
  for index in List.range 19 do
    tapes := tapes.push (← IO.FS.readBinFile (root / s!"tape-{index}.bin"))
  let mut state := C.fresh (fun _ => 0)
  for request in requests do
    let (next, output) ← step state request tapes
    unless defaultFields next.control do throw (IO.userError "omitted control field changed")
    let _ ← initialProof next.memory
    state := compact next
    IO.println (Json.mkObj [("id", toJson request.id), ("kind", toJson request.kind),
      ("state", stateJson state), ("output", output)]).compress
  return 0

end SH06Translation

def main (args : List String) : IO UInt32 := SH06Translation.main args
