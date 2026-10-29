/-
Rung 0 (a substrate design, stated over its own representation) — WHY A MEMORY'S ROW OVER THE BANK CANNOT CARRY WHAT
OTHER CUES LEARNED, AND WHAT SHARING NEEDS: A COMPONENT THE CONTEXTS OF A CLASS HAVE IN COMMON.

DESIGN 11.120 (d348, the transfer test). Each memory slot has a row W over the bank's bells, written by the delta rule
on the bank's readings a at its own trials: W ← W + η (y − ⟪W, a⟫) a, from W = 0 (a slot born for a new cue has no
row; a recruited sibling's imprint W = a is one more such reading). Target B's slots are trained only after half of
each class's contexts; in a held-out context b their match is ⟪W, b⟫, which sets their gain.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `deltaRun_mem_span`: a row written by the delta rule from 0 lies in the span of the readings it was trained on,
  whatever the targets, the rates and the order.
* `no_transfer_orthogonal`: a reading orthogonal to every training reading gets match 0 from such a row: the memory is
  neutral there whatever it learned, so nothing it learned elsewhere (nor anything other cues learned) reaches it.
* `match_only_shared_part`: if the held-out reading is b = u + v with v orthogonal to every training reading, the match
  is ⟪W, u⟫: only the part of b shared with the training readings can carry anything to the held-out context.
* `chord_share_transfer`: one trained reading a₁ = u + v₁ and a held-out reading b = u + v₂ sharing the component u
  (v₁, v₂, u mutually orthogonal): a row trained on a₁ alone matches b with its trained match scaled by u's share of
  a₁, ⟪W, b⟫ · ‖a₁‖² = ⟪W, a₁⟫ · ‖u‖². With normalized readings, a trained match of 1 transfers as ‖u‖²: the shared
  chord must carry more than the gain bar (0.15) of the reading's power for a held-out context to be lifted.
* `overlap_bound`: for W = Σ cᵢ aᵢ with every |⟪aᵢ, b⟫| ≤ μ, |⟪W, b⟫| ≤ μ Σ |cᵢ| (small bank overlaps, about 0.05 at
  the 99th percentile in d345a, leave held-out matches small unless the coefficients are large).

So a row over the bank transfers to a held-out context exactly through the component of that context's reading that
the trained contexts' readings share. The bank's readings of different contexts are nearly orthogonal (d345a), so as
built nothing is shared and B sits near chance (d348). Sharing needs the representation to change (contexts of a class
must come to ring a common chord), or the rows to read something that is already shared (another cue's memories).

SCOPE: the delta-rule row (row_rule "delta") from zero, as a vector in a real inner product space; the gain map, the
race, noise and the bank's dynamics are not modelled.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.SharedContextSpan

open Foundation.Meta

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- One delta-rule write of a row `W` on a sample (rate η, reading a, target y): `W + η (y − ⟪W, a⟫) a`. -/
def deltaStep (W : E) (s : ℝ × E × ℝ) : E := W + (s.1 * (s.2.2 - inner ℝ W s.2.1)) • s.2.1

/-- A run of delta writes over a list of samples, starting from `W`. -/
def deltaRun (W : E) (L : List (ℝ × E × ℝ)) : E := L.foldl deltaStep W

/-- The readings of a list of samples. -/
def readings (L : List (ℝ × E × ℝ)) : Set E := {a | ∃ s ∈ L, s.2.1 = a}

/-- Delta writes keep a row inside any subspace that holds its starting row and every reading it is trained on. -/
theorem deltaRun_mem_of_mem (S : Submodule ℝ E) :
    ∀ (L : List (ℝ × E × ℝ)) (W : E), W ∈ S → (∀ s ∈ L, s.2.1 ∈ S) → deltaRun W L ∈ S := by
  intro L
  induction L with
  | nil => intro W hW _; simpa [deltaRun] using hW
  | cons s L ih =>
      intro W hW hL
      have hs : s.2.1 ∈ S := hL s (List.mem_cons_self ..)
      have hstep : deltaStep W s ∈ S := S.add_mem hW (S.smul_mem _ hs)
      have hrest : ∀ t ∈ L, t.2.1 ∈ S := fun t ht => hL t (List.mem_cons_of_mem _ ht)
      simpa [deltaRun, List.foldl] using ih (deltaStep W s) hstep hrest

/-- **THE SPAN LEMMA.** A row written by the delta rule from 0 lies in the span of its training readings. -/
theorem deltaRun_mem_span (L : List (ℝ × E × ℝ)) :
    deltaRun 0 L ∈ Submodule.span ℝ (readings L) :=
  deltaRun_mem_of_mem _ L 0 (Submodule.zero_mem _)
    (fun s hs => Submodule.subset_span ⟨s, hs, rfl⟩)

/-- A vector orthogonal to every generator is orthogonal to their whole span. -/
theorem inner_eq_zero_of_mem_span {S : Set E} {b x : E} (hb : ∀ a ∈ S, inner ℝ a b = 0)
    (hx : x ∈ Submodule.span ℝ S) : inner ℝ x b = 0 := by
  induction hx using Submodule.span_induction with
  | mem y hy => exact hb y hy
  | zero => simp
  | add y z _ _ ihy ihz => simp [inner_add_left, ihy, ihz]
  | smul c y _ ih => simp [real_inner_smul_left, ih]

/-- **NO TRANSFER TO AN ORTHOGONAL CONTEXT.** A reading orthogonal to every training reading gets match 0. -/
theorem no_transfer_orthogonal (L : List (ℝ × E × ℝ)) (b : E) (hb : ∀ s ∈ L, inner ℝ s.2.1 b = 0) :
    inner ℝ (deltaRun 0 L) b = 0 := by
  refine inner_eq_zero_of_mem_span ?_ (deltaRun_mem_span L)
  rintro a ⟨s, hs, rfl⟩
  exact hb s hs

/-- **ONLY THE SHARED PART CARRIES.** With b = u + v and v orthogonal to every training reading, the match is ⟪W, u⟫. -/
theorem match_only_shared_part (L : List (ℝ × E × ℝ)) (u v : E) (hv : ∀ s ∈ L, inner ℝ s.2.1 v = 0) :
    inner ℝ (deltaRun 0 L) (u + v) = inner ℝ (deltaRun 0 L) u := by
  rw [inner_add_right, no_transfer_orthogonal L v hv, add_zero]

/-- **THE CHORD'S SHARE.** A row in the span of one reading a₁ = u + v₁ matches a held-out reading b = u + v₂ (u, v₁,
v₂ mutually orthogonal) with its match on a₁ scaled by u's share of a₁. -/
theorem chord_share_transfer (u v₁ v₂ W : E) (huv₁ : inner ℝ u v₁ = 0) (huv₂ : inner ℝ u v₂ = 0)
    (hv₁v₂ : inner ℝ v₁ v₂ = 0) (hW : W ∈ Submodule.span ℝ {u + v₁}) :
    inner ℝ W (u + v₂) * ‖u + v₁‖ ^ 2 = inner ℝ W (u + v₁) * ‖u‖ ^ 2 := by
  obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.mp hW
  have hv₁u : inner ℝ v₁ u = 0 := by rw [real_inner_comm]; exact huv₁
  have h1 : inner ℝ (u + v₁) (u + v₂) = ‖u‖ ^ 2 := by
    simp [inner_add_left, inner_add_right, huv₂, hv₁u, hv₁v₂]
  have h2 : inner ℝ (u + v₁) (u + v₁) = ‖u + v₁‖ ^ 2 := real_inner_self_eq_norm_sq _
  rw [real_inner_smul_left, real_inner_smul_left, h1, h2]
  ring

/-- **SMALL OVERLAPS GIVE SMALL MATCHES.** For W = Σ cᵢ aᵢ with every |⟪aᵢ, b⟫| ≤ μ: |⟪W, b⟫| ≤ μ Σ |cᵢ|. -/
theorem overlap_bound {ι : Type*} (s : Finset ι) (c : ι → ℝ) (a : ι → E) (b : E) (μ : ℝ)
    (hμ : ∀ i ∈ s, |inner ℝ (a i) b| ≤ μ) :
    |inner ℝ (∑ i ∈ s, c i • a i) b| ≤ μ * ∑ i ∈ s, |c i| := by
  rw [sum_inner, Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun i hi => ?_)
  rw [real_inner_smul_left, abs_mul, mul_comm μ]
  exact mul_le_mul_of_nonneg_left (hμ i hi) (abs_nonneg _)

/-! ## Bounded theorem-graph surface -/

def node_deltaRun_mem_span : NodeMeta :=
  { decl := ``deltaRun_mem_span, rung := 0, kind := .proven, root := .mathematics,
    title := "A delta-rule row from zero lies in the span of the readings it was trained on",
    paper := "SharedContextSpan.lean" }

def node_no_transfer_orthogonal : NodeMeta :=
  { decl := ``no_transfer_orthogonal, rung := 0, kind := .proven, root := .mathematics,
    title := "A context whose reading is orthogonal to every trained reading gets match 0: no transfer reaches it",
    paper := "SharedContextSpan.lean" }

def node_match_only_shared_part : NodeMeta :=
  { decl := ``match_only_shared_part, rung := 0, kind := .proven, root := .mathematics,
    title := "Only the part of a held-out reading shared with the trained readings carries a row's match",
    paper := "SharedContextSpan.lean" }

def node_chord_share_transfer : NodeMeta :=
  { decl := ``chord_share_transfer, rung := 0, kind := .proven, root := .mathematics,
    title := "A shared chord u transfers a row's trained match scaled by u's share of the reading",
    paper := "SharedContextSpan.lean" }

def node_overlap_bound : NodeMeta :=
  { decl := ``overlap_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "Small overlaps between readings bound a row's match on an untrained context",
    paper := "SharedContextSpan.lean" }

end Foundation.Rung0.SharedContextSpan
