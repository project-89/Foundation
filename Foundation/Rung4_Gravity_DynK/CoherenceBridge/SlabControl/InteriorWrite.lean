/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.InteriorWrite`
- Milestone: `CB-003R` (Interior slow-partner write storage & wall contrast)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/InteriorWrite.lean`, sha256 `f9616b337d98bffedf5a6557a5a0dd17e156c5bdf773177f3d8e56cada2dd842`)
- Declarations: `5` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003R. Only the nine interior horizontal partners are rewritten.
These checks concern the discrete storage ledger, the first unclipped
substep and a common sampled wall block. The static projection is not
the actual wall response. Later blocks need not share their drives.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.InteriorWrite
open Finset
noncomputable section

abbrev Profile := Fin 9 → ℝ
def d : ℝ := 3/64
def write (k u : Profile) (a : ℝ) : Profile := fun i => k i + a*u i
def storage (k s : Profile) : ℝ := (∑ i, (k i - s i)^2)/2
def proj (g u : Profile) : ℝ := ∑ i, g i*u i

/-- Both signs cost the same increase over the pre-existing lag.
Here 1/25 is the norm budget, and 1/1250 is half its square. -/
theorem storage_jump (k s u : Profile) (a : ℝ)
    (unit : proj u u = 1)
    (budget : a^2 = (1/25 : ℝ)^2 + 2*storage k s) :
    storage k (write k u a) - storage k s = 1/1250 ∧
    storage k (write k u (-a)) - storage k s = 1/1250 := by
  have value (b : ℝ) : storage k (write k u b) = b^2/2 := by
    have eq : (∑ i, (k i - write k u b i)^2) = b^2 * proj u u := by
      rw [proj, mul_sum]
      apply sum_congr rfl
      intro i _
      unfold write
      ring
    rw [storage, eq, unit, mul_one]
  rw [value, value, neg_sq]
  constructor <;> linarith only [budget]

def live (k s f : ℝ) : ℝ := k + d*(f-(k-s))
def slow (k s : ℝ) : ℝ := s + d*(k-s)

/-- Opposite writes share the same visible state and ordinary first drive. -/
theorem first_split (k u f : Profile) (a : ℝ) (i : Fin 9) :
    live (k i) (write k u a i) (f i) - live (k i) (write k u (-a) i) (f i)
      = 2*d*a*u i ∧
    slow (k i) (write k u a i) - slow (k i) (write k u (-a) i)
      = 2*(1-d)*a*u i := by
  unfold write live slow
  constructor <;> ring

def contrast (k u f : Profile) (a : ℝ) : Profile := fun i =>
  live (k i) (write k u a i) (f i) - live (k i) (write k u (-a) i) (f i)

/-- g is the prior, even wall sensitivity. A matched orthogonal write
cancels in this projection only, at the first interior substep. -/
theorem projected_split (k f g u v : Profile) (a r : ℝ)
    (aligned : ∀ i, g i = r*u i) (unit : proj u u = 1) (orth : proj u v = 0) :
    proj g (contrast k u f a) = 2*d*a*r ∧ proj g (contrast k v f a) = 0 := by
  have scaling (w : Profile) : proj g (contrast k w f a) = 2*d*a*r*proj u w := by
    unfold proj
    rw [mul_sum]
    apply sum_congr rfl
    intro i _
    rw [aligned i, contrast, (first_split k w f a i).1]
    ring
  rw [scaling, scaling, unit, orth, mul_one, mul_zero]
  exact ⟨rfl, rfl⟩

/-- Per wall, the same block alignment and load specify the same
ordinary rate function at equal live states. All substeps use old K,S.
An interior write alone therefore cannot move one wall relative to
another copy of that wall anywhere in the first block. -/
theorem wall_block (k s l t : ℕ → ℝ) (f : ℝ → ℝ)
    (init : k 0 = l 0 ∧ s 0 = t 0)
    (left : ∀ i < 32, k (i+1) = live (k i) (s i) (f (k i)) ∧
        s (i+1) = slow (k i) (s i))
    (right : ∀ i < 32, l (i+1) = live (l i) (t i) (f (l i)) ∧
        t (i+1) = slow (l i) (t i)) :
    ∀ n ≤ 32, k n = l n ∧ s n = t n := by
  intro n
  induction n with
  | zero => exact fun _ => init
  | succ n ih =>
    intro hn
    obtain ⟨hk, hs⟩ := ih (Nat.le_of_succ_le hn)
    obtain ⟨hk', hs'⟩ := left n hn
    obtain ⟨hl', ht'⟩ := right n hn
    rw [hk', hs', hl', ht', hk, hs]
    exact ⟨rfl, rfl⟩

/-- Later wall drives may diverge. Equal initial wall states suffice,
even with nonzero initial lag. The remaining lag difference contributes
beside the accumulated drive difference in this accounting identity. -/
theorem wall_contrast (k s l t f g : ℕ → ℝ) (n : ℕ)
    (init : k 0 = l 0 ∧ s 0 = t 0)
    (left : ∀ i < n, k (i+1) = live (k i) (s i) (f i) ∧
        s (i+1) = slow (k i) (s i))
    (right : ∀ i < n, l (i+1) = live (l i) (t i) (g i) ∧
        t (i+1) = slow (l i) (t i)) :
    2*(k n-l n) = (∑ i ∈ range n, d*(f i-g i)) + (k n-s n) - (l n-t n) := by
  induction n with
  | zero => simp [init.1, init.2]
  | succ n ih =>
    have prev := ih (fun i h => left i (Nat.lt_succ_of_lt h))
      (fun i h => right i (Nat.lt_succ_of_lt h))
    obtain ⟨hk, hs⟩ := left n (Nat.lt_succ_self n)
    obtain ⟨hl, ht⟩ := right n (Nat.lt_succ_self n)
    rw [sum_range_succ, hk, hl, hs, ht]
    unfold live slow
    linarith only [prev]

#print axioms storage_jump
#print axioms first_split
#print axioms projected_split
#print axioms wall_block
#print axioms wall_contrast

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_wall_contrast : NodeMeta :=
  { decl := ``wall_contrast,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: 9-layer interior intervention; SCOPE: CB-003R causal write ledger", "PROVENANCE: lock-introduced (CB-003R, sha256=f9616b337d98bffe)"],
    title := "CB-003R [lock-introduced] — Interior slow-partner write storage jump & signed wall contrast",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/InteriorWrite.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.InteriorWrite
