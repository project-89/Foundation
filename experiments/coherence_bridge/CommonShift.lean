/-
CB-003O post-lock diagnostic. A shift translates recorded errors without
altering the paths. The maximizing shift uses future observations.
This is an upper bound for translation alone, not a feedback experiment.
-/
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CoherenceBridge.CommonShift
open Finset
noncomputable section

variable {ι : Type*} {s : Finset ι}

/-- A single subtraction z must work at every check of the same start. -/
theorem interval (hs : s.Nonempty) (e : ι → ℝ) (h z : ℝ) :
    (∀ i ∈ s, |e i - z| < h) ↔ s.sup' hs e - h < z ∧ z < s.inf' hs e + h := by
  have lower : z < s.inf' hs e + h ↔ z - h < s.inf' hs e := sub_lt_iff_lt_add.symm
  rw [sub_lt_iff_lt_add, lower, sup'_lt_iff, lt_inf'_iff]
  constructor
  · intro ok
    constructor <;> intro i hi <;> have g := abs_lt.mp (ok i hi) <;> linarith
  · rintro ⟨a, b⟩ i hi
    rw [abs_lt]
    constructor <;> linarith [a i hi, b i hi]

variable (l u : ι → ℝ)

def covered (s : Finset ι) (z : ℝ) := s.filter (fun i => l i < z ∧ z < u i)
def rightOf (s : Finset ι) (j : ι) := s.filter (fun i => l i ≤ l j ∧ l j < u i)

/-- Choose the greatest lower endpoint among the covered starts. -/
theorem dominate (hs : s.Nonempty) (z : ℝ) :
    ∃ j ∈ s, covered l u s z ⊆ rightOf l u s j := by
  by_cases h : (covered l u s z).Nonempty
  · obtain ⟨j,hj,top⟩ := exists_max_image _ l h
    obtain ⟨js,jz,_⟩ := mem_filter.mp hj
    refine ⟨j,js,fun i hi => ?_⟩
    obtain ⟨is,_,zi⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨is,top i hi,jz.trans zi⟩
  · obtain ⟨j,hj⟩ := hs
    exact ⟨j,hj,fun i hi => (h ⟨i,hi⟩).elim⟩

/-- Stay strictly above the lower endpoint and below all qualifying uppers. -/
theorem realize (s : Finset ι) (j : ι) :
    ∃ z > l j, rightOf l u s j ⊆ covered l u s z := by
  by_cases h : (rightOf l u s j).Nonempty
  · obtain ⟨k,hk,bot⟩ := exists_min_image _ u h
    obtain ⟨z,jz,zk⟩ := exists_between (mem_filter.mp hk).2.2
    refine ⟨z,jz,fun i hi => ?_⟩
    obtain ⟨is,ij,_⟩ := mem_filter.mp hi
    exact mem_filter.mpr ⟨is,ij.trans_lt jz,zk.trans_le (bot i hi)⟩
  · exact ⟨l j + 1,by linarith,fun i hi => (h ⟨i,hi⟩).elim⟩

/-- Maximizing the finite right-limit counts gives an attained global optimum. -/
theorem optimum (hs : s.Nonempty) :
    ∃ j ∈ s, ∃ z > l j, (covered l u s z).card = (rightOf l u s j).card ∧
      ∀ t, (covered l u s t).card ≤ (rightOf l u s j).card := by
  obtain ⟨j,hj,top⟩ := exists_max_image s (fun i => (rightOf l u s i).card) hs
  obtain ⟨z,hz,sub⟩ := realize l u s j
  have upper (t : ℝ) : (covered l u s t).card ≤ (rightOf l u s j).card := by
    obtain ⟨i,hi,inc⟩ := dominate l u hs t
    exact (card_le_card inc).trans (top i hi)
  exact ⟨j,hj,z,hz,le_antisymm (upper z) (card_le_card sub),upper⟩

#print axioms interval
#print axioms dominate
#print axioms realize
#print axioms optimum

end
end CoherenceBridge.CommonShift
