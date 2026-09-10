import Foundation.Rung0_Substrate.ExecutableAssociationKernel

open Foundation.Rung0.BoundedLocalAssociationLearning
namespace SH06ExecutableDiagnostics
namespace E
export Foundation.Rung0.ExecutableAssociationKernel
  (cutoff resample lazyStep endpoint replay guardedTrain encode decodeWire)
end E

def check (label : String) (ok : Bool) : IO Unit := do
  unless ok do throw (IO.userError s!"FAIL {label}")
  IO.println s!"PASS {label}"

def zero : State := fun _ => 0

-- Final forced resample gives the specified Boolean at every admitted argument.
def forced (b : Bool) : Fin 6 → Innovation := fun j =>
  if j.val == 5 then (false, if b then 0 else 65535) else (true, 0)

def oppositeBranches : TrainingWords := fun plus _ => forced plus

-- Both branches vary over trial index, with unequal signed totals:
-- minus has 1/4 true endpoints, plus has 1/2; cue=false gives 8192 and 0.
def mixedBatch : TrainingWords := fun plus j =>
  forced (if plus then j.val % 2 == 0 else j.val % 4 == 0)

def mixedWords : Fin 6 → Innovation := fun j =>
  if j.val == 0 then (false, 0)
  else if j.val == 4 then (false, 65535) else (true, 0)

def main : IO UInt32 := do
  check "cutoff -65536" (E.cutoff (-65536) == 17625)
  check "cutoff zero" (E.cutoff 0 == 32768)
  check "cutoff +65536" (E.cutoff 65536 == 47910)
  check "below strict threshold" (E.resample 0 32767)
  check "at strict threshold" (!E.resample 0 32768)
  check "hold preserves false" (!E.lazyStep 0 false (true, 0))
  check "resample ignores prior false" (E.lazyStep 0 false (false, 0))
  check "ordered nonconstant six words" (!E.endpoint 0 mixedWords)
  check "reversed nonconstant words differ" (E.replay 0 true (List.ofFn mixedWords).reverse)
  let acquired := E.guardedTrain zero 0 false false oppositeBranches
  check "full two-branch accepted write" (acquired 0 == -32768 && acquired 1 == 0)
  let rejected := E.guardedTrain acquired 0 false false oppositeBranches
  check "full proposal saturation retains current state" (rejected 0 == -32768 && rejected 1 == 0)
  let mixed := E.guardedTrain zero 1 false false mixedBatch
  check "nonconstant full trial batch" (mixed 0 == 0 && mixed 1 == -8192)
  check "wire exact offset/order" (E.encode acquired == (0, 32768))
  match E.decodeWire (0, 65536) with
  | none => throw (IO.userError "FAIL valid wire rejected")
  | some k => check "wire accepted endpoints" (k 0 == -32768 && k 1 == 32768)
  check "wire rejects negative coordinate" (E.decodeWire (-1, 0)).isNone
  check "wire rejects oversized coordinate" (E.decodeWire (0, 65537)).isNone
  match E.decodeWire (E.encode mixed) with
  | none => throw (IO.userError "FAIL roundtrip rejected")
  | some k => check "current-state roundtrip" (k 0 == mixed 0 && k 1 == mixed 1)
  IO.println "SH06_EXECUTABLE_DIAGNOSTICS_OK; deterministic instruments, no scientific verdict"
  return 0

end SH06ExecutableDiagnostics

def main : IO UInt32 := SH06ExecutableDiagnostics.main
