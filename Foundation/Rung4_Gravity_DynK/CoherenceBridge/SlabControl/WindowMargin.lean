/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.WindowMargin`
- Milestone: `CB-003O` (Window-hold equivalence in midpoint/halfgap coordinates)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/WindowMargin.lean`, sha256 `603fd0df407d9de191aa5ee67de70fbb476db95e51cea8cd8cd1ce1e72e560b4`)
- Declarations: `3` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003O. The index may be any recorded time and repeat. The two
signed errors in increasing order are m - g and m + g. Here m is
the midpoint error, and g is half the absolute separation.
-/
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.WindowMargin
open Finset
noncomputable section

variable {ι : Type*} {s : Finset ι} (hs : s.Nonempty) (m g : ι → ℝ)

def peak (hs : s.Nonempty) (m g : ι → ℝ) := s.sup' hs (fun i => |m i| + g i)

/-- Strict joint recovery at every recorded check, including both repeats. -/
theorem held_iff (R : ℝ) (hg : ∀ i ∈ s, 0 ≤ g i) :
    (∀ i ∈ s, |m i - g i| < R ∧ |m i + g i| < R) ↔ peak hs m g < R := by
  rw [peak, sup'_lt_iff]
  refine forall₂_congr fun i hi => ?_
  rw [abs_lt, abs_lt]
  conv_rhs => rw [← lt_sub_iff_add_lt, abs_lt]
  constructor
  · rintro ⟨⟨h₁, _⟩, ⟨_, h₂⟩⟩
    exact ⟨by linarith, by linarith⟩
  · rintro ⟨h₁, h₂⟩
    have h := hg i hi
    constructor <;> constructor <;> linarith

/-- The two separate peaks may occur at different times. -/
theorem bounds (hg : ∀ i ∈ s, 0 ≤ g i) :
    max (s.sup' hs fun i => |m i|) (s.sup' hs g) ≤ peak hs m g ∧
      peak hs m g ≤ (s.sup' hs fun i => |m i|) + s.sup' hs g := by
  refine ⟨max_le (sup'_le _ _ ?_) (sup'_le _ _ ?_), sup'_le _ _ ?_⟩
  · exact fun i hi => le_sup'_of_le (fun j => |m j| + g j) hi (le_add_of_nonneg_right (hg i hi))
  · exact fun i hi => le_sup'_of_le (fun j => |m j| + g j) hi (le_add_of_nonneg_left (abs_nonneg _))
  · exact fun i hi => add_le_add (le_sup' (fun j => |m j|) hi) (le_sup' g hi)

/-- With radius 5, separate peaks of 4 pass when they alternate.
Shrinking both peaks to 3 can fail when they coincide. -/
theorem coincident_peaks :
    let s : Finset Bool := {false, true}
    let hs : s.Nonempty := insert_nonempty _ _
    let m : Bool → ℝ := fun i => if i then 0 else 4
    let g : Bool → ℝ := fun i => if i then 4 else 0
    let u : Bool → ℝ := fun i => if i then 0 else 3
    (s.sup' hs fun i => |u i|) < (s.sup' hs fun i => |m i|) ∧
      s.sup' hs u < s.sup' hs g ∧ peak hs m g < 5 ∧ 5 < peak hs u u := by
  have pair (f : Bool → ℝ) :
      ({false, true} : Finset Bool).sup' (insert_nonempty _ _) f = max (f false) (f true) := by
    rw [sup'_insert (singleton_nonempty _), sup'_singleton]
  dsimp only [peak]
  simp only [pair]
  norm_num [max_def]

#print axioms held_iff
#print axioms bounds
#print axioms coincident_peaks

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_held_iff : NodeMeta :=
  { decl := ``held_iff,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: finite max norm over window; SCOPE: CB-003O margin equivalence", "PROVENANCE: lock-introduced (CB-003O, sha256=603fd0df407d9de1)"],
    title := "CB-003O [lock-introduced] — Window-hold equivalence in midpoint-plus-halfgap coordinates",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/WindowMargin.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.WindowMargin
