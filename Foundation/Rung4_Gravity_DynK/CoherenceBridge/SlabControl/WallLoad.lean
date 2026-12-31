/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.WallLoad`
- Milestone: `CB-003G` (Even/odd Schur split & wall-load fold turn)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/WallLoad.lean`, sha256 `3eac012cd13936a87b917ba53ebde62b5c5323885260c5910a92739029281d2a`)
- Declarations: `6` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003G. Static response along a symmetric stationary branch of the living CLR.
The normalized even wall coordinate is (K_L + K_R)/√2 = √2 x. V contains
the other even directions. The source energy is −10 j (K_L + K_R).

The gradient derivative D = H − S, local stationarity, the interior solve
and any sign conditions are premises. No existence of a physical branch,
odd-sector stability or dynamical interpretation is assumed to follow.
-/
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.WallLoad
open Filter Set
open scoped Topology
noncomputable section

section Even
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- The even block of the unloaded Hessian in wall and interior coordinates. -/
def block (a : ℝ) (c : V →ₗ[ℝ] ℝ) (G : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (t : ℝ) (y : V) (s : ℝ) (z : V) : ℝ :=
  a*t*s + t*c z + s*c y + G y z

/-- u solves G u = c in the theorems below. No explicit inverse is required. -/
def schur (a : ℝ) (c : V →ₗ[ℝ] ℝ) (u : V) : ℝ := a - c u

variable {a : ℝ} {c : V →ₗ[ℝ] ℝ} {G : V →ₗ[ℝ] V →ₗ[ℝ] ℝ} {u : V}
    (hsym : ∀ y z, G y z = G z y) (hsol : G u = c)

include hsym hsol in
/-- Completing the square in both arguments also gives the bilinear identity
needed to test the differentiated stationarity equation. -/
theorem split_block (a t : ℝ) (y : V) (s : ℝ) (z : V) :
    block a c G t y s z = schur a c u * t * s + G (y + t • u) (z + s • u) := by
  unfold block schur
  simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul]
  rw [hsym y u, hsol]
  ring

include hsym hsol in
/-- Relaxing the interior leaves a residual only on the wall. The direction
(1, −u) is a nonzero null vector precisely at vanishing Schur complement. -/
theorem null_iff :
    (∀ s z, block a c G 1 (-u) s z = 0) ↔ schur a c u = 0 := by
  constructor
  · intro h
    simpa [split_block hsym hsol] using h 1 0
  · intro h s z
    simp [split_block hsym hsol, h]

include hsym hsol in
/-- If the interior stays positive, at the turn the entire even kernel
is the line spanned by the relaxed direction. -/
theorem kernel_at_turn (hpos : ∀ z ≠ 0, 0 < G z z) (he : schur a c u = 0)
    (t : ℝ) (y : V) :
    (∀ s z, block a c G t y s z = 0) ↔ y = -(t • u) := by
  constructor
  · intro h
    apply eq_neg_of_add_eq_zero_left
    by_contra hn
    exact (hpos _ hn).ne' (by simpa [split_block hsym hsol] using h 0 (y + t • u))
  · rintro rfl s z
    simp [split_block hsym hsol, he]

include hsym hsol in
/-- With a positive interior the sign of the relaxed wall stiffness
decides strict positivity on the entire even sector. -/
theorem even_positive_iff (hpos : ∀ z ≠ 0, 0 < G z z) :
    (∀ t y, t ≠ 0 ∨ y ≠ 0 → 0 < block a c G t y t y) ↔ 0 < schur a c u := by
  constructor
  · intro h
    simpa [split_block hsym hsol] using h 1 (-u) (Or.inl one_ne_zero)
  · intro he t y h
    rw [split_block hsym hsol, mul_assoc, ← sq]
    by_cases ht : t = 0
    · subst t
      simpa using hpos y (h.resolve_left (not_not.mpr rfl))
    have hn (z : V) : 0 ≤ G z z := by
      by_cases hz : z = 0
      · simp [hz]
      exact (hpos z hz).le
    exact add_pos_of_pos_of_nonneg (mul_pos he (sq_pos_of_ne_zero ht)) (hn _)

variable {x : ℝ} {j : ℝ → ℝ} {y : ℝ → V} {v : V}
    {F : ℝ → V → ℝ × V → ℝ}

include hsym hsol in
/-- F s z is the unloaded gradient tested on (s,z). The source derivative
follows from stationarity near x and the Fréchet derivative at x alone.
Testing on (1,−u) eliminates the unknown interior tangent v. -/
theorem source_slope
    (hy : HasDerivAt y v x)
    (hstat : ∀ᶠ r in 𝓝 x, ∀ s z, F s z (Real.sqrt 2 * r, y r) =
      (10 * Real.sqrt 2) * j r * s)
    (hD : ∀ s z, ∃ A : ℝ × V →L[ℝ] ℝ,
      HasFDerivAt (F s z) A (Real.sqrt 2 * x, y x) ∧
      ∀ t w, A (t, w) = block a c G t w s z) :
    HasDerivAt j (schur a c u / 10) x := by
  obtain ⟨A, hA, hb⟩ := hD 1 (-u)
  have hw : HasDerivAt (fun r => Real.sqrt 2 * r) (Real.sqrt 2) x := by
    simpa using (hasDerivAt_id x).const_mul (Real.sqrt 2)
  have hd := hA.comp_hasDerivAt x (hw.prodMk hy)
  have hn : 0 < Real.sqrt 2 := Real.sqrt_pos.2 (by norm_num)
  apply ((hd.div_const (10 * Real.sqrt 2)).congr_of_eventuallyEq
    (f₁ := j) ?_).congr_deriv
  · rw [hb, split_block hsym hsol]
    simp only [one_smul, neg_add_cancel, map_zero, add_zero, mul_one]
    field_simp
  · filter_upwards [hstat] with r hr
    simp only [Function.comp_apply, hr, mul_one]
    field_simp

end Even

/-- On a continuous branch with the slope law, strictly negative E on
the left and strictly positive E on the right force a strict minimum.
Every load above the minimum and below both endpoint loads occurs once
on each side. The pointwise equality E x = 0 alone would not suffice. -/
theorem source_turn {lo x hi : ℝ} {j E : ℝ → ℝ} (hx : x ∈ Ioo lo hi)
    (hc : ContinuousOn j (Icc lo hi))
    (hd : ∀ t ∈ Ioo lo hi, HasDerivAt j (E t / 10) t)
    (hl : ∀ t ∈ Ioo lo x, E t < 0) (hr : ∀ t ∈ Ioo x hi, 0 < E t) :
    E x = 0 ∧ (∀ t ∈ Icc lo hi, t ≠ x → j x < j t) ∧
    ∀ J ∈ Ioo (j x) (min (j lo) (j hi)),
      (∃! t, t ∈ Ioo lo x ∧ j t = J) ∧ (∃! t, t ∈ Ioo x hi ∧ j t = J) := by
  have cl := hc.mono (Icc_subset_Icc_right hx.2.le)
  have cr := hc.mono (Icc_subset_Icc_left hx.1.le)
  have left : StrictAntiOn j (Icc lo x) := by
    apply strictAntiOn_of_deriv_neg (convex_Icc _ _) cl
    rw [interior_Icc]
    intro t ht
    rw [(hd t ⟨ht.1, ht.2.trans hx.2⟩).deriv]
    exact div_neg_of_neg_of_pos (hl t ht) (by norm_num)
  have right : StrictMonoOn j (Icc x hi) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc _ _) cr
    rw [interior_Icc]
    intro t ht
    rw [(hd t ⟨hx.1.trans ht.1, ht.2⟩).deriv]
    exact div_pos (hr t ht) (by norm_num)
  have hmin (t : ℝ) (ht : t ∈ Icc lo hi) (hne : t ≠ x) : j x < j t := by
    rcases lt_or_gt_of_ne hne with h | h
    · exact left ⟨ht.1, h.le⟩ ⟨hx.1.le, le_rfl⟩ h
    · exact right ⟨le_rfl, hx.2.le⟩ ⟨h.le, ht.2⟩ h
  refine ⟨?_, hmin, ?_⟩
  · have hm : IsMinOn j (Icc lo hi) x := by
      intro t ht
      change j x ≤ j t
      by_cases h : t = x
      · exact (congrArg j h.symm).le
      exact (hmin t ht h).le
    have hz := (hm.isLocalMin (Icc_mem_nhds hx.1 hx.2)).hasDerivAt_eq_zero (hd x hx)
    linarith only [hz]
  · intro J hJ
    obtain ⟨l, hl', el⟩ := intermediate_value_Ioo' hx.1.le cl
      (show J ∈ Ioo (j x) (j lo) from ⟨hJ.1, (lt_min_iff.mp hJ.2).1⟩)
    obtain ⟨r, hr', er⟩ := intermediate_value_Ioo hx.2.le cr
      (show J ∈ Ioo (j x) (j hi) from ⟨hJ.1, (lt_min_iff.mp hJ.2).2⟩)
    exact ⟨⟨l, ⟨hl', el⟩, fun _ h => left.injOn (Ioo_subset_Icc_self h.1)
              (Ioo_subset_Icc_self hl') (h.2.trans el.symm)⟩,
           ⟨r, ⟨hr', er⟩, fun _ h => right.injOn (Ioo_subset_Icc_self h.1)
              (Ioo_subset_Icc_self hr') (h.2.trans er.symm)⟩⟩

#print axioms split_block
#print axioms null_iff
#print axioms kernel_at_turn
#print axioms even_positive_iff
#print axioms source_slope
#print axioms source_turn

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_source_turn : NodeMeta :=
  { decl := ``source_turn,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: symmetric/antisymmetric slab split; SCOPE: conditional on stationary branch (CB-003G)", "PROVENANCE: lock-introduced (CB-003G, sha256=3eac012cd13936a8)"],
    title := "CB-003G [lock-introduced] — Schur-complement fold turning point of supported wall load j(K)",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/WallLoad.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.WallLoad
