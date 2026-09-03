/-
Phase51: explicit countable independent count/time/label/thinning coordinates.
No Poisson-process or graphical-existence property is supplied as a premise.
-/
import Foundation.Rung0_Substrate.TimedFiniteWordLawProjectivity
import Foundation.Rung0_Substrate.OrderedArrivalOrderStatisticsAll
import Mathlib.Probability.Independence.InfinitePi
import Mathlib.Probability.BorelCantelli
import Mathlib.Probability.Distributions.Poisson.Basic

namespace Foundation.Rung0
namespace CountableMarkedLocalClocks

open MeasureTheory ProbabilityTheory Set Filter
open scoped BigOperators ENNReal NNReal Topology

noncomputable section

abbrev Cell := ℕ × ℕ
abbrev Label := Fin 4
abbrev Mark := ℝ × (Label × ℝ)
abbrev CellSample := ℕ × (ℕ → Mark)
abbrev Sample := Cell → CellSample

def labelMeasure : Measure Label := (PMF.uniformOfFintype Label).toMeasure

instance labelMeasure_probability : IsProbabilityMeasure labelMeasure := by
  unfold labelMeasure
  infer_instance

def markMeasure (duration : ℝ≥0) : Measure Mark :=
  (TimedFiniteWordLaw.intervalTimeLaw duration).prod
    (labelMeasure.prod (TimedFiniteWordLaw.intervalTimeLaw 1))

instance markMeasure_probability (duration : ℝ≥0) : IsProbabilityMeasure (markMeasure duration) := by
  unfold markMeasure
  infer_instance

def markSequenceMeasure (duration : ℝ≥0) : Measure (ℕ → Mark) :=
  Measure.infinitePi (fun _ : ℕ => markMeasure duration)

instance markSequenceMeasure_probability (duration : ℝ≥0) :
    IsProbabilityMeasure (markSequenceMeasure duration) := by
  unfold markSequenceMeasure
  infer_instance

def cellMeasure (rate duration : ℝ≥0) : Measure CellSample :=
  (poissonMeasure (rate * duration)).prod (markSequenceMeasure duration)

instance cellMeasure_probability (rate duration : ℝ≥0) :
    IsProbabilityMeasure (cellMeasure rate duration) := by
  unfold cellMeasure
  infer_instance

/-- Count, times, four labels and thinning marks are explicit independent products. -/
def clockMeasure (rate duration : ℝ≥0) : Measure Sample :=
  Measure.infinitePi (fun _ : Cell => cellMeasure rate duration)

instance clockMeasure_isProbabilityMeasure (rate duration : ℝ≥0) :
    IsProbabilityMeasure (clockMeasure rate duration) := by
  unfold clockMeasure
  infer_instance

theorem clockMeasure_probability (rate duration : ℝ≥0) :
    IsProbabilityMeasure (clockMeasure rate duration) := inferInstance

def count (sample : Sample) (cell : Cell) : ℕ := (sample cell).1

def mark (sample : Sample) (cell : Cell) (rank : ℕ) : Mark := (sample cell).2 rank

def eventTime (duration : ℝ≥0) (sample : Sample) (cell : Cell) (rank : ℕ) : ℝ :=
  (cell.2 : ℝ) * duration + (mark sample cell rank).1

def word (sample : Sample) (cell : Cell) : List Mark :=
  List.ofFn (fun rank : Fin (count sample cell) => mark sample cell rank.val)

theorem word_length (sample : Sample) (cell : Cell) :
    (word sample cell).length = count sample cell := by simp [word]

theorem measurable_count (cell : Cell) : Measurable (fun sample => count sample cell) := by
  unfold count
  fun_prop

theorem measurable_mark (cell : Cell) (rank : ℕ) :
    Measurable (fun sample => mark sample cell rank) := by
  unfold mark
  fun_prop

theorem measurable_eventTime (duration : ℝ≥0) (cell : Cell) (rank : ℕ) :
    Measurable (fun sample => eventTime duration sample cell rank) := by
  unfold eventTime mark
  fun_prop

theorem clockMeasure_map_cell (rate duration : ℝ≥0) (cell : Cell) :
    (clockMeasure rate duration).map (fun sample => sample cell) = cellMeasure rate duration := by
  exact Measure.infinitePi_map_eval _ _

theorem cellMeasure_map_count (rate duration : ℝ≥0) :
    (cellMeasure rate duration).map Prod.fst = poissonMeasure (rate * duration) := by
  simp [cellMeasure]

theorem cellMeasure_map_marks (rate duration : ℝ≥0) :
    (cellMeasure rate duration).map Prod.snd = markSequenceMeasure duration := by
  simp [cellMeasure]

theorem clockMeasure_map_count (rate duration : ℝ≥0) (cell : Cell) :
    (clockMeasure rate duration).map (fun sample => count sample cell) =
      poissonMeasure (rate * duration) := by
  rw [show (fun sample => count sample cell) = Prod.fst ∘ (fun sample => sample cell) by rfl,
    ← Measure.map_map (by fun_prop) (by fun_prop), clockMeasure_map_cell,
    cellMeasure_map_count]

theorem clockMeasure_map_mark (rate duration : ℝ≥0) (cell : Cell) (rank : ℕ) :
    (clockMeasure rate duration).map (fun sample => mark sample cell rank) = markMeasure duration := by
  rw [show (fun sample => mark sample cell rank) =
      (fun marks : ℕ → Mark => marks rank) ∘ Prod.snd ∘ (fun sample => sample cell) by rfl,
    ← Measure.map_map (by fun_prop) (by fun_prop), clockMeasure_map_cell,
    ← Measure.map_map (by fun_prop) (by fun_prop), cellMeasure_map_marks]
  exact Measure.infinitePi_map_eval _ _

theorem clock_cells_independent (rate duration : ℝ≥0) :
    iIndepFun (fun cell (sample : Sample) => sample cell) (clockMeasure rate duration) :=
  iIndepFun_infinitePi (X := fun _ => id) (fun _ => measurable_id)

theorem clock_counts_independent (rate duration : ℝ≥0) :
    iIndepFun (fun cell (sample : Sample) => count sample cell) (clockMeasure rate duration) :=
  iIndepFun_infinitePi (X := fun _ => Prod.fst) (fun _ => by fun_prop)

theorem cell_count_marks_independent (rate duration : ℝ≥0) :
    IndepFun Prod.fst Prod.snd (cellMeasure rate duration) := by
  exact indepFun_prod measurable_id measurable_id

theorem cell_count_atom (rate duration : ℝ≥0) (cell : Cell) (n : ℕ) :
    clockMeasure rate duration {sample | count sample cell = n} =
      ENNReal.ofReal (Real.exp (-(rate * duration : ℝ≥0)) *
        ((rate * duration : ℝ≥0) : ℝ) ^ n / (n.factorial : ℝ)) := by
  rw [← poissonMeasure_singleton]
  rw [← clockMeasure_map_count rate duration cell, Measure.map_apply (measurable_count cell)
    (measurableSet_singleton n)]
  rfl

theorem inactive_cell_probability (rate duration : ℝ≥0) (cell : Cell) :
    clockMeasure rate duration {sample | count sample cell = 0} =
      ENNReal.ofReal (Real.exp (-(rate * duration : ℝ≥0))) := by
  rw [cell_count_atom]
  simp

end
end CountableMarkedLocalClocks
end Foundation.Rung0
