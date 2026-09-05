/- IL-01 bounded authoring: unchanged-law prescribed-curriculum liveness.
   Only completed kernel proofs below are assertions; the frozen contract
   remains the separate, authoritative completion test. -/
import Foundation.Rung0_Substrate.SquareChainInfiniteVolume
import Mathlib.Algebra.BigOperators.Intervals

namespace Foundation.Rung0.SquareChainLearningLiveness

open MeasureTheory ProbabilityTheory Set Filter
open SquareChainLocalLearning SquareChainInfiniteVolume
open CountableMarkedLocalClocks FiniteRangeLineGraphicalProcess
open SizeParametricStarChainCLRWitness
open scoped BigOperators ENNReal NNReal Topology

noncomputable section

abbrev μ := clockMeasure columnClockRate clockSlabWidth
abbrev Δ : ℝ := clockSlabWidth
abbrev P := infinitePhysicalProcess

def Reached : ℕ → PhysicalState → Prop
  | 0, _ => True
  | k + 1, state => physicalField state (3*k+1) = taskBaseNat (k+1)

def forcingAddress (k r : ℕ) : ℕ × Fin 4 :=
  if r % 21 = 20 then (k+1, 1)
  else if (r % 21) % 5 = 4 then (k, 3)
  else (k, 1)

def forcingWord (k : ℕ) : List (ℕ × Fin 4) :=
  List.ofFn (fun r : Fin 84 => forcingAddress k r.val)

def wordState (k steps : ℕ) (state : PhysicalState) : PhysicalState :=
  (forcingWord k).take steps |>.foldl
    (fun s address => actualPhysicalUpdate address.1
      (labelSide address.2) (labelForward address.2) s) state

def trialStart (j : ℕ) : ℝ := ((84*j : ℕ) : ℝ)*Δ
def trialEnd (j : ℕ) : ℝ := ((84*(j+1) : ℕ) : ℝ)*Δ
def trialCells (k j : ℕ) : Finset Cell :=
  (Finset.range (k+4)).product (Finset.Ico (84*j) (84*(j+1)))

def trialRegion (k j : ℕ) (cell : Cell) : Set CellSample :=
  let address := forcingAddress k (cell.2 - 84*j)
  if cell.1 = address.1 then
    firstMarkCell (Ioc 0 Δ) address.2 witnessAcceptance
  else zeroMarkCell

def forcingEvent (k j : ℕ) : Set Sample :=
  Set.pi (trialCells k j : Set Cell) (trialRegion k j)

def trialEvents (k j : ℕ) : List EventIndex :=
  List.ofFn (fun r : Fin 84 => (( (forcingAddress k r.val).1, 84*j+r.val), 0))

def quietEvent (K : ℕ) : Set Sample :=
  Set.pi (((Finset.range 4).product (Finset.range K) : Finset Cell) : Set Cell)
    (fun _ => zeroMarkCell)

end
end Foundation.Rung0.SquareChainLearningLiveness
