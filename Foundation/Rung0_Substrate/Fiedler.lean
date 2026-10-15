/-
Rung 0 (substrate) — the Fiedler/structural channel of the CLR is BUDGET-NEUTRAL: `Σ_i S_i = 0`.

The CLR has two channels (COHERENCE_FIRST_FOUNDATION.md §3): the Shannon/bulk channel (proven to be
a gradient flow, N-CLR-GRAD) and the Fiedler/structural channel `S_i = ∂ρ/∂K_i − ⟨∂ρ/∂K⟩`, which
redistributes coupling onto graph bottlenecks (vortex cores). Because it subtracts the mean, it
sums to zero — so it can move coupling AROUND but **cannot move the scalar mean ⟨K⟩**. That is why
the bulk operating point is the Shannon channel's job (and why the structural channel cannot, by
itself, tune the bulk to any target).

The mathematical content is the mean-centering identity; we prove it in full generality.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

/-- The mean-centered (Fiedler) family `S_i = g_i − ⟨g⟩`, `⟨g⟩ = (1/n) Σ g`. Here `g_i = ∂ρ/∂K_i`. -/
noncomputable def fiedlerCentered {n : ℕ} (g : Fin n → ℝ) (i : Fin n) : ℝ :=
  g i - (∑ j, g j) / (n : ℝ)

/-- **N-CLR-FIEDLER (budget neutrality)**: the structural channel sums to zero, `Σ_i S_i = 0`.
So it redistributes coupling without changing the scalar mean — it cannot pin ⟨K⟩ at any value
(that is the Shannon channel; see N-CLR-GRAD / N-CLR-REPEL). -/
theorem fiedler_sum_zero {n : ℕ} (hn : 0 < n) (g : Fin n → ℝ) :
    ∑ i, fiedlerCentered g i = 0 := by
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hn.ne'
  unfold fiedlerCentered
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  field_simp
  ring

/-- Node record. -/
def node_fiedler_budget : NodeMeta :=
  { decl := ``fiedler_sum_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "N-CLR-FIEDLER budget neutrality: Σ_i (g_i − ⟨g⟩) = 0 (structural channel can't move ⟨K⟩)",
    paper := "foundation/docs/COHERENCE_FIRST_FOUNDATION.md §3; LT-174 (Shannon-sensitive/Fiedler CLR)" }

end Foundation.Rung0
