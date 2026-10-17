/-
Rung 0 (mathematics of the W1 world) — THE OBSERVED-SITE OVERLAP f OF THE L1 LAW IS 11/16.

The L1 law (L1Law.lean) takes the mean overlap of two observations of one stimulus as ρ = f R², f the fraction of an
observation's sites that a fresh observation also sees and R the mean resultant length of the phase noise. The W1
world (world1.World1.present) masks exactly round(16/3) = 5 of the 16 sites of every presentation, uniformly at
random, so each presentation observes 11 sites. The nursery code uses f = 2/3 (`F_OBS`); this module derives the
exact value.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `card_filter_mem_powersetCard`: in a finite type of size m + 1, a fixed element lies in exactly m.choose k of the
  (k + 1)-element subsets.
* `sum_card_inter_powersetCard`: summed over all (k + 1)-element subsets t, the overlap #(s ∩ t) of a fixed s is
  #s · m.choose k (double counting, Mathlib's `Finset.sum_card_inter`).
* `w1_overlap_fraction`: for 16 sites and 11 observed per presentation, the mean overlap of a fixed presentation's
  11 sites with a fresh uniformly random 11-site observation, as a fraction of its own 11, is exactly 11/16
  (= C(15, 10) / C(16, 11)).

SCOPE: the overlap fraction only; R (= I₁(κ)/I₀(κ) for the von Mises noise, κ = 4) is not derived here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.MaskOverlap

open Finset Foundation.Meta

/-- In a finite type of size `m + 1`, a fixed element lies in exactly `m.choose k` of the `(k + 1)`-element subsets. -/
theorem card_filter_mem_powersetCard {α : Type*} [Fintype α] [DecidableEq α] (a : α) (k : ℕ) :
    #{b ∈ powersetCard (k + 1) (univ : Finset α) | a ∈ b} = (Fintype.card α - 1).choose k := by
  have hset : {b ∈ powersetCard (k + 1) (univ : Finset α) | a ∈ b} =
      (powersetCard k (univ.erase a)).image (insert a) := by
    ext b
    simp only [mem_filter, mem_powersetCard, mem_image, subset_univ, true_and]
    constructor
    · rintro ⟨hcard, ha⟩
      refine ⟨b.erase a, ⟨erase_subset_erase a (subset_univ b), ?_⟩, insert_erase ha⟩
      rw [card_erase_of_mem ha, hcard, Nat.add_sub_cancel]
    · rintro ⟨c, ⟨hc, hcard⟩, rfl⟩
      have hac : a ∉ c := fun h => by simpa using hc h
      exact ⟨by rw [card_insert_of_notMem hac, hcard], mem_insert_self a c⟩
  rw [hset, card_image_of_injOn, card_powersetCard, card_erase_of_mem (mem_univ a), card_univ]
  intro x hx y hy hxy
  have hxa : a ∉ x := fun h => by
    have := (mem_powersetCard.mp hx).1 h
    simp at this
  have hya : a ∉ y := fun h => by
    have := (mem_powersetCard.mp hy).1 h
    simp at this
  have := congrArg (fun z => z.erase a) hxy
  simpa [erase_insert hxa, erase_insert hya] using this

/-- **DOUBLE COUNTING.** Summed over all `(k + 1)`-element subsets `t`, the overlap `#(s ∩ t)` of a fixed `s` is
`#s · m.choose k` (`m + 1` the size of the type). -/
theorem sum_card_inter_powersetCard {α : Type*} [Fintype α] [DecidableEq α] (s : Finset α) (k : ℕ) :
    ∑ t ∈ powersetCard (k + 1) (univ : Finset α), #(s ∩ t) = #s * (Fintype.card α - 1).choose k :=
  sum_card_inter fun a _ => card_filter_mem_powersetCard a k

/-- **f = 11/16.** For the W1 mask (every presentation observes a uniformly random 11 of the 16 sites), the mean
overlap of a fixed presentation's 11 sites with a fresh observation, as a fraction of its own 11, is exactly 11/16. -/
theorem w1_overlap_fraction (s : Finset (Fin 16)) (hs : #s = 11) :
    ((∑ t ∈ powersetCard 11 (univ : Finset (Fin 16)), #(s ∩ t) : ℕ) : ℚ) /
      ((#(powersetCard 11 (univ : Finset (Fin 16))) : ℕ) * 11) = 11 / 16 := by
  rw [show (11 : ℕ) = 10 + 1 from rfl, sum_card_inter_powersetCard, card_powersetCard, card_univ, Fintype.card_fin, hs]
  have h1 : Nat.choose 15 10 = 3003 := by decide
  have h2 : Nat.choose 16 11 = 4368 := by decide
  norm_num [h1, h2]

/-! ## Bounded theorem-graph surface -/

def node_w1_overlap_fraction : NodeMeta :=
  { decl := ``w1_overlap_fraction, rung := 0, kind := .proven, root := .mathematics,
    imports := ["receipt: the W1 world masks round(16/3) = 5 of 16 sites per presentation, uniformly at random (world1.World1.present)"],
    title := "For 16 sites with 11 observed per presentation, a fresh observation sees on average exactly 11/16 of a fixed presentation's sites: the L1 law's f is 11/16, not the code's 2/3",
    paper := "MaskOverlap.lean; L1Law.lean scope note" }

end Foundation.Rung0.MaskOverlap
