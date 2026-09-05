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

theorem trial_address_bound (k r : ℕ) : (forcingAddress k r).1 ≤ k+1 := by
  unfold forcingAddress
  split_ifs <;> simp <;> omega

theorem trial_cell_mem (k j c b : ℕ) :
    (c,b) ∈ trialCells k j ↔ c < k+4 ∧ 84*j ≤ b ∧ b < 84*(j+1) := by
  simp [trialCells]

theorem trial_designated_data (k j r : ℕ) (hr : r < 84) (ω : Sample)
    (hω : ω ∈ forcingEvent k j) :
    count ω ((forcingAddress k r).1,84*j+r) = 1 ∧
    (mark ω ((forcingAddress k r).1,84*j+r) 0).1 ∈ Ioc (0 : ℝ) Δ ∧
    (mark ω ((forcingAddress k r).1,84*j+r) 0).2.1 = (forcingAddress k r).2 ∧
    (mark ω ((forcingAddress k r).1,84*j+r) 0).2.2 ≤ witnessAcceptance := by
  have hb := trial_address_bound k r
  have hm : ((forcingAddress k r).1,84*j+r) ∈ trialCells k j :=
    (trial_cell_mem _ _ _ _).mpr ⟨by omega, by omega, by omega⟩
  have hd := hω _ hm
  simpa [trialRegion, firstMarkCell, count, mark] using hd

theorem trial_other_zero (k j c b : ℕ) (ω : Sample)
    (hω : ω ∈ forcingEvent k j) (hm : (c,b) ∈ trialCells k j)
    (hne : c ≠ (forcingAddress k (b-84*j)).1) : count ω (c,b) = 0 := by
  have hd := hω _ hm
  simpa [trialRegion, hne, zeroMarkCell, count] using hd

theorem trial_time_bounds (j r : ℕ) (hr : r < 84) (c : ℕ) (ω : Sample)
    (hc : GoodClocks clockSlabWidth ω) :
    trialStart j < ringTime clockSlabWidth ω ((c,84*j+r),0) ∧
    ringTime clockSlabWidth ω ((c,84*j+r),0) ≤ trialEnd j := by
  have hd : (0 : ℝ) < Δ := by exact_mod_cast clockSlabWidth_positive
  have ht := hc.1 (c,84*j+r) 0
  have hr' : (r : ℝ) + 1 ≤ 84 := by exact_mod_cast (show r+1 ≤ 84 by omega)
  have hr0 : (0 : ℝ) ≤ r := Nat.cast_nonneg r
  dsimp [trialStart, trialEnd, ringTime, eventTime]
  push_cast
  constructor <;> nlinarith [ht.1, ht.2]

theorem trial_events_ordered (k j : ℕ) (ω : Sample)
    (hc : GoodClocks clockSlabWidth ω) :
    (trialEvents k j).Pairwise (fun i i' =>
      ringTime clockSlabWidth ω i < ringTime clockSlabWidth ω i') := by
  rw [trialEvents, List.pairwise_ofFn]
  intro r s hrs
  have hr := hc.1 ((forcingAddress k r.val).1,84*j+r.val) 0
  have hs := hc.1 ((forcingAddress k s.val).1,84*j+s.val) 0
  have hstep : (r.val : ℝ)+1 ≤ s.val := by
    exact_mod_cast (show r.val+1 ≤ s.val from hrs)
  have hd : (0 : ℝ) < Δ := by exact_mod_cast clockSlabWidth_positive
  dsimp [ringTime, eventTime]
  push_cast
  nlinarith [hr.2, hs.1]

theorem trial_events_active (k j : ℕ) (ω : Sample)
    (hc : GoodClocks clockSlabWidth ω) (hω : ω ∈ forcingEvent k j) :
    ∀ i ∈ trialEvents k j, RingActive ω i ∧ i.1.1 < k+2 ∧
      trialStart j < ringTime clockSlabWidth ω i ∧
      ringTime clockSlabWidth ω i ≤ trialEnd j := by
  intro i hi
  obtain ⟨r, rfl⟩ := List.mem_ofFn.mp hi
  have hd := trial_designated_data k j r.val r.isLt ω hω
  have hb := trial_address_bound k r.val
  exact ⟨by simpa [RingActive, hd.1], by dsimp; omega,
    trial_time_bounds j r.val r.isLt _ ω hc⟩

end
end Foundation.Rung0.SquareChainLearningLiveness
