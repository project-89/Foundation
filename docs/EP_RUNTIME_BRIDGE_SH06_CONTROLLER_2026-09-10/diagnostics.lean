import Foundation.Rung0_Substrate.ExecutableAssociationController

open Foundation.Rung0.BoundedLocalAssociationLearning
namespace SH06ControllerDiagnostics
namespace C
export Foundation.Rung0.ExecutableAssociationController
  (sense read grant tick series fresh query observe advance checkpoint decodeWire restart)
end C
namespace E
export Foundation.Rung0.ExecutableAssociationKernel (predict run)
end E

def check (label : String) (ok : Bool) : IO Unit := do
  unless ok do throw (IO.userError s!"FAIL {label}")
  IO.println s!"PASS {label}"

def zero : State := fun _ => 0
def holds : Fin 6 → Innovation := fun _ => (true, 0)
def holdBatch : TrainingWords := fun _ _ => holds
def forced (b : Bool) : Fin 6 → Innovation := fun j =>
  if j.val == 5 then (false, if b then 0 else 65535) else (true, 0)
def opposite : TrainingWords := fun plus _ => forced plus
def holdTape : (n : Nat) → Foundation.Rung0.ContinualAssociationLineage.Tape n
  | 0 => ()
  | n+1 => (holdBatch, holdTape n)

def main : IO UInt32 := do
  check "port just below negative threshold" (C.sense 49151 == some 0)
  check "port exact negative threshold abstains" (C.sense 49152 == none)
  check "port zero abstains" (C.sense 65536 == none)
  check "port exact positive threshold abstains" (C.sense 81920 == none)
  check "port just above positive threshold" (C.sense 81921 == some 1)
  check "port negative endpoint" (C.sense 0 == some 0)
  check "port positive endpoint" (C.sense 131072 == some 1)
  check "direct predict executes" (E.predict 0 false holds)
  let held := E.run zero [{cell := 1, cue := false, outcome := true, words := holdBatch}]
  check "direct nonempty kernel run executes" (held 0 == 0 && held 1 == 0)
  check "cell-zero read uses alignment" (C.read zero 32768 false holds == some false)
  check "cell-one read uses alignment" (C.read zero 98304 true holds == some true)
  check "neutral read abstains" (C.read zero 65536 false holds == none)
  let q := C.query (C.fresh zero) 32768 false holds
  check "own sampled prediction returned and latched"
    (q.2 == some false && q.1.pending == some (0, false))
  let busy := C.query q.1 98304 true holds
  check "pending query refused and latch retained"
    (busy.2.isNone && busy.1.pending == q.1.pending && busy.1.memory 0 == 0)
  let matched := C.observe q.1 false
  check "matched observation consumes without permission"
    (matched.pending.isNone && !matched.control.permitted)
  let missing := C.observe (C.fresh zero) true
  check "absent own prediction cannot grant" (!missing.control.permitted)
  let other := C.observe (C.query (C.fresh zero) 98304 false holds).1 true
  check "other port mismatch cannot grant" (!other.control.permitted)
  let granted := C.observe q.1 true
  check "own mismatch grants eight and consumes latch"
    (granted.control.permitted && granted.control.remaining.val == 8 && granted.pending.isNone)
  let repeated := C.observe granted false
  check "repeated observation does not replace outcome or refill permission"
    (repeated.control.observed == some true && repeated.control.remaining.val == 8)
  let active := C.query granted 98304 true holds
  check "active revision refuses new query"
    (active.2.isNone && active.1.pending.isNone && active.1.control.remaining.val == 8)
  let first := C.advance granted opposite
  check "full accepted controller update with protected other cell"
    (first.memory 0 == -32768 && first.memory 1 == 0 && first.control.remaining.val == 7)
  let replayed := C.observe first false
  check "consumed observation cannot refill after tick"
    (replayed.control.remaining.val == 7 && replayed.control.observed == some true)
  let done := C.series 8 zero granted.control (holdTape 8)
  check "eight-write permission exhausted and fields erased"
    (!done.2.permitted && done.2.remaining.val == 0 && done.2.decoded.isNone &&
      done.2.observed.isNone && done.2.prediction.isNone && done.1 1 == 0)
  let exhausted := C.tick done.1 done.2 opposite
  check "ninth write is refused" (exhausted.1 0 == done.1 0 && !exhausted.2.permitted)
  let k : State := fun i => if i == 0 then -32768 else 32768
  have hk : Initial k := by intro i; fin_cases i <;> norm_num [k]
  let wire := C.checkpoint k hk
  check "exact SH05 base and coordinate order" (wire.val == 65536)
  check "unused low-coordinate code rejected" (C.decodeWire 65537).isNone
  match C.decodeWire 8589934592 with
  | none => throw (IO.userError "FAIL valid upper high-coordinate rejected")
  | some p => check "upper high-coordinate accepted in exact order"
      ((p 0).val == 65536 && (p 1).val == 0)
  check "unused high-coordinate code rejected" (C.decodeWire 8590065664).isNone
  check "all-one 34-bit code rejected" (C.decodeWire 17179869183).isNone
  match C.restart k hk with
  | none => throw (IO.userError "FAIL restart rejected current memory")
  | some s => check "restart retains current endpoints and clears pending/control"
      (s.memory 0 == -32768 && s.memory 1 == 32768 && s.pending.isNone && !s.control.permitted)
  IO.println "SH06_CONTROLLER_DIAGNOSTICS_OK; deterministic instruments, no scientific verdict"
  return 0

end SH06ControllerDiagnostics

def main : IO UInt32 := SH06ControllerDiagnostics.main
