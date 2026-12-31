/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ReciprocalTangent`
- Milestone: `CB-003E` (Weighted reciprocal CLR tangent real-spectrum law)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/ReciprocalTangent.lean`, sha256 `4a6c4be623f142ecd7e832550d0f525110e924bc63e07886785485a677e351bd`)
- Declarations: `7` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003E, post-lock analytical follow-up. On the matched active branch
the instantaneous mean CLR tangent uses m = R/B, D = H − S and
c = R′ (A⟨P⟩ − d) coordinatewise. Only positive diagonal mobility and
symmetry of D are needed for reality, even away from zero drift.

This is a statement at a single K about the instantaneous response.
It gives no spectral claim for a dynamical bath, a product of tangents
along a living trajectory, or a change of active graph.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.ReciprocalTangent
noncomputable section
open Finset

variable {ι : Type*} [Fintype ι]

def weighted (m u v : ι → ℝ) : ℝ := ∑ i, u i * v i / m i

def stiffness (D : ι → ι → ℝ) (u v : ι → ℝ) : ℝ :=
  ∑ i, u i * ∑ j, D i j * v j

def tangent (m : ι → ℝ) (D : ι → ι → ℝ) (c v : ι → ℝ) (i : ι) : ℝ :=
  -m i * (∑ j, D i j * v j) + c i * v i

/-- The two real equations for J(p + iq) = (x + iy)(p + iq). -/
structure Mode (m : ι → ℝ) (D : ι → ι → ℝ) (c p q : ι → ℝ) (x y : ℝ) : Prop where
  nonzero : p ≠ 0 ∨ q ≠ 0
  re : ∀ i, tangent m D c p i = x * p i - y * q i
  im : ∀ i, tangent m D c q i = y * p i + x * q i

variable {m c p q : ι → ℝ} {D : ι → ι → ℝ} {x y : ℝ}

theorem weighted_pos (hm : ∀ i, 0 < m i) {v : ι → ℝ} (hv : v ≠ 0) :
    0 < weighted m v v := by
  obtain ⟨i, hi⟩ := Function.ne_iff.mp hv
  exact Finset.sum_pos' (fun j _ => div_nonneg (mul_self_nonneg _) (hm j).le)
    ⟨i, mem_univ _, div_pos (mul_self_pos.mpr hi) (hm i)⟩

/-- Multiplying by the inverse mobility cancels the row factor on D. -/
theorem weighted_tangent (hm : ∀ i, 0 < m i) (u v : ι → ℝ) :
    weighted m u (tangent m D c v) =
      (∑ i, c i * (u i * v i / m i)) - stiffness D u v := by
  unfold weighted tangent stiffness
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  field_simp [(hm i).ne']
  ring

/-- uᵀ M⁻¹ J v = vᵀ M⁻¹ J u, including the full diagonal residual. -/
theorem weighted_symmetry (hm : ∀ i, 0 < m i) (hD : ∀ i j, D i j = D j i)
    (c u v : ι → ℝ) :
    weighted m u (tangent m D c v) = weighted m v (tangent m D c u) := by
  rw [weighted_tangent hm, weighted_tangent hm]
  congr 1
  · exact Finset.sum_congr rfl fun i _ => by rw [mul_comm (u i) (v i)]
  · unfold stiffness
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by
      rw [hD i j]
      ring

/-- The imaginary part vanishes without a sign condition on D or c. -/
theorem imag_eq_zero (hm : ∀ i, 0 < m i) (hD : ∀ i j, D i j = D j i)
    (h : Mode m D c p q x y) : y = 0 := by
  have hn (v : ι → ℝ) : 0 ≤ weighted m v v :=
    Finset.sum_nonneg fun i _ => div_nonneg (mul_self_nonneg _) (hm i).le
  have hpos : 0 < weighted m p p + weighted m q q := by
    rcases h.nonzero with hp | hq
    · exact add_pos_of_pos_of_nonneg (weighted_pos hm hp) (hn q)
    · exact add_pos_of_nonneg_of_pos (hn p) (weighted_pos hm hq)
  refine (mul_eq_zero.mp ?_).resolve_right hpos.ne'
  calc
    y * (weighted m p p + weighted m q q) =
        weighted m p (tangent m D c q) - weighted m q (tangent m D c p) := by
      unfold weighted
      rw [← Finset.sum_add_distrib, Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => by rw [h.im, h.re]; ring
    _ = 0 := sub_eq_zero.mpr (weighted_symmetry hm hD c p q)

/-- At least one real component supplies the weighted Rayleigh identity. -/
theorem rayleigh (hm : ∀ i, 0 < m i) (hD : ∀ i j, D i j = D j i)
    (h : Mode m D c p q x y) :
    ∃ v : ι → ℝ, v ≠ 0 ∧ x * weighted m v v =
      (∑ i, c i * (v i * v i / m i)) - stiffness D v v := by
  have hy := imag_eq_zero hm hD h
  obtain ⟨v, hv, he⟩ : ∃ v : ι → ℝ, v ≠ 0 ∧ ∀ i, tangent m D c v i = x * v i := by
    rcases h.nonzero with hp | hq
    · exact ⟨p, hp, fun i => by rw [h.re, hy, zero_mul, sub_zero]⟩
    · exact ⟨q, hq, fun i => by rw [h.im, hy, zero_mul, zero_add]⟩
  refine ⟨v, hv, ?_⟩
  rw [← weighted_tangent hm]
  unfold weighted
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by rw [he]; ring

/-- Zero drift and positive definite stiffness imply strict decay. -/
theorem equilibrium_negative (hm : ∀ i, 0 < m i) (hD : ∀ i j, D i j = D j i)
    (hpos : ∀ v, v ≠ 0 → 0 < stiffness D v v) (h : Mode m D 0 p q x y) : x < 0 := by
  obtain ⟨v, hv, he⟩ := rayleigh hm hD h
  apply (mul_lt_mul_iff_left₀ (weighted_pos hm hv)).mp
  rw [he, zero_mul]
  simpa using hpos v hv

/-- A stiffness margin δ in the inverse mobility metric gives x ≤ −δ
at equilibrium. Off equilibrium, a uniform upper bound C on c suffices. -/
theorem rate_bound {δ C : ℝ} (hm : ∀ i, 0 < m i) (hD : ∀ i j, D i j = D j i)
    (hδ : ∀ v, δ * weighted m v v ≤ stiffness D v v) (hc : ∀ i, c i ≤ C)
    (h : Mode m D c p q x y) : x ≤ C - δ := by
  obtain ⟨v, hv, he⟩ := rayleigh hm hD h
  apply (mul_le_mul_iff_left₀ (weighted_pos hm hv)).mp
  rw [he, sub_mul]
  refine sub_le_sub ?_ (hδ v)
  unfold weighted
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_right (hc i) (div_nonneg (mul_self_nonneg _) (hm i).le)

#print axioms weighted_pos
#print axioms weighted_tangent
#print axioms weighted_symmetry
#print axioms imag_eq_zero
#print axioms rayleigh
#print axioms equilibrium_negative
#print axioms rate_bound

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_imag_eq_zero : NodeMeta :=
  { decl := ``imag_eq_zero,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: symmetric weighted CLR Jacobian; SCOPE: post-lock CB-003E real-spectrum theorem", "PROVENANCE: post-lock (CB-003E, sha256=4a6c4be623f142ec)"],
    title := "CB-003E [post-lock] — Instantaneous weighted reciprocal CLR tangent has purely real eigenvalues",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ReciprocalTangent.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.ReciprocalTangent
