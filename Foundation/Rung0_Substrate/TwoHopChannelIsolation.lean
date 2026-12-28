import Foundation.Rung0_Substrate.CrystallizedL2WitnessLattice

/-!
# Two-hop agreement, living bond growth and channel isolation

Links act from source to destination (Uᵢⱼ = Rⱼᵢ in the hub convention).
Evidence identifiers are supplied by the caller. Disjointness models held-out
support, without certifying the provenance or statistical independence of data.
The geometry does not bound a nonlinear runtime score. The growth theorem
assumes sustained effective drive for the rational bistable_n3 law. It gives
no universal threshold shift, chemistry prediction or runtime conformance.
-/

namespace Foundation.Rung0.TwoHop

open Foundation.Meta Foundation.Rung0.CrystallizedL2WitnessLattice
open scoped RealInnerProductSpace

noncomputable section
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Support lists all observation IDs used to determine this transport.
A copied composition inherits the union of its parents' supports. -/
structure Link (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] where
  transport : E →ₗᵢ[ℝ] E
  support : Finset ℕ

def Link.thenLink (u v : Link E) : Link E :=
  ⟨v.transport.comp u.transport, u.support ∪ v.support⟩

def IndependentSupport (p d : Link E) : Prop :=
  d.support.Nonempty ∧ Disjoint d.support p.support

theorem no_self_support (p : Link E) : ¬ IndependentSupport p p := by
  rintro ⟨⟨i, hi⟩, h⟩
  exact Finset.disjoint_left.mp h hi hi

/-- A geometric overlap is admissible as corroboration only with separate support. -/
def Corroborates (p d : Link E) (x : E) (lower : ℝ) : Prop :=
  IndependentSupport p d ∧ lower ≤ ⟪p.transport x, d.transport x⟫

theorem defect_alignment (u v d : Link E) {x : E} (hx : ‖x‖ = 1)
    (hs : IndependentSupport (u.thenLink v) d) {m ε tol : ℝ}
    (hm : |m - ‖v.transport (u.transport x) - d.transport x‖| ≤ ε) :
    ⟪v.transport (u.transport x), d.transport x⟫ =
      1 - ‖v.transport (u.transport x) - d.transport x‖ ^ 2 / 2 ∧
    Corroborates (u.thenLink v) d x (1 - (m + ε) ^ 2 / 2) ∧
    (tol < m - ε → tol < ‖v.transport (u.transport x) - d.transport x‖) := by
  have heq := norm_sub_sq_real (v.transport (u.transport x)) (d.transport x)
  rw [v.transport.norm_map, u.transport.norm_map, d.transport.norm_map, hx] at heq
  obtain ⟨lo, hi⟩ := abs_le.mp hm
  have hub : ‖v.transport (u.transport x) - d.transport x‖ ≤ m + ε := by linarith
  refine ⟨by linarith, ⟨hs, ?_⟩, fun _ => by linarith⟩
  change 1 - (m + ε) ^ 2 / 2 ≤ ⟪v.transport (u.transport x), d.transport x⟫
  linarith [pow_le_pow_left₀ (norm_nonneg _) hub 2]

/-- Whole-operator agreement requires coverage beyond a single probe. -/
theorem routes_eq_of_spanning (u v d : Link E) {S : Set E} (hS : Submodule.span ℝ S = ⊤)
    (h : ∀ x ∈ S, ‖v.transport (u.transport x) - d.transport x‖ = 0) :
    (u.thenLink v).transport = d.transport := by
  have he : (u.thenLink v).transport.toLinearMap = d.transport.toLinearMap :=
    LinearMap.ext_on hS fun x hx => sub_eq_zero.mp (norm_eq_zero.mp (h x hx))
  ext x
  exact LinearMap.congr_fun he x

theorem blend_improves_iff (a c : ℝ) {α : ℝ} (hα : α ∈ Set.Ioc (0 : ℝ) 1) :
    c < (1 - α) * c + α * a ↔ c < a := by
  rw [show (1 - α) * c + α * a = c + α * (a - c) by ring, lt_add_iff_pos_right,
    mul_pos_iff_of_pos_left hα.1, sub_pos]

/-- Apply the fixed-alignment drift estimate at just this step. -/
theorem step_growth {η r c δ k : ℝ} (hη : 0 < η) (hcfl : 2 * η ≤ r)
    (hδ : 0 < δ) (hc : 4 + δ ≤ c * r) (hk : 0 < k) (hb : k ≤ 4 / 5) :
    (1 + η * δ / (2 * r)) * k ≤ clrStepGww η r c k := by
  have hr : 0 < r := by linarith
  have hd := ((clrTrajGww_regimeA_ignites (c := c) hη hr hcfl (by linarith)).1 k hk hb).1
  have hle : k * δ / (2 * r) ≤ k * (c * r - 4) / (2 * r) :=
    div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (by linarith) hk.le) (by positivity)
  calc
    _ = k + η * (k * δ / (2 * r)) := by ring
    _ ≤ _ := add_le_add_right (mul_le_mul_of_nonneg_left (hle.trans hd) hη.le) k

/-- The optional upper cap acts after the Euler step. -/
def capped (cap : Option ℝ) (y : ℝ) : ℝ :=
  match cap with
  | none => y
  | some b => min b y

def trajectory (η r : ℝ) (c : ℕ → ℝ) (cap : Option ℝ) (seed : ℝ) : ℕ → ℝ
  | 0 => seed
  | t + 1 => capped cap (clrStepGww η r (c t) (trajectory η r c cap seed t))

theorem zero_stays_zero (η r : ℝ) (c : ℕ → ℝ) {cap : Option ℝ}
    (hb : ∀ b ∈ cap, 0 ≤ b) (t : ℕ) : trajectory η r c cap 0 t = 0 := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [trajectory, ih, clrStepGww_zero]
    cases cap with
    | none => rfl
    | some b => exact min_eq_right (hb b rfl)

/-- Until crossing, any step ending below target was unclipped. Compare with
a geometric sequence on that prefix only. The cap may equal the target. -/
theorem varying_ignites {η r δ seed : ℝ} (hη : 0 < η) (hcfl : 2 * η ≤ r)
    (hδ : 0 < δ) (c : ℕ → ℝ) (hc : ∀ t, 4 + δ ≤ c t * r)
    {cap : Option ℝ} (hb : ∀ b ∈ cap, 4 / 5 ≤ b) (hs : 0 < seed) :
    ∃ t, 4 / 5 ≤ trajectory η r c cap seed t := by
  have hr : 0 < r := by linarith
  let g := 1 + η * δ / (2 * r)
  have hg : 1 < g := lt_add_of_pos_right _ (by positivity)
  have hg0 : 0 < g := by linarith
  by_contra! h
  have growth (t : ℕ) : g ^ t * seed ≤ trajectory η r c cap seed t := by
    induction t with
    | zero => simp [trajectory]
    | succ t ih =>
      have hp := lt_of_lt_of_le (mul_pos (pow_pos hg0 t) hs) ih
      have hstep := step_growth hη hcfl hδ (hc t) hp (h t).le
      rw [pow_succ', mul_assoc, trajectory]
      have hraw := (mul_le_mul_of_nonneg_left ih hg0.le).trans hstep
      have hnext := h (t + 1)
      rw [trajectory] at hnext
      cases cap with
      | none => exact hraw
      | some b =>
        have hlt := (min_lt_iff.mp hnext).resolve_left (not_lt.mpr (hb b rfl))
        exact le_min (hraw.trans (hlt.le.trans (hb b rfl))) hraw
  obtain ⟨t, ht⟩ := pow_unbounded_of_one_lt ((4 / 5) / seed) hg
  exact (h t).not_ge (((div_lt_iff₀ hs).mp ht).le.trans (growth t))

/-- For different arguments the bilinear pairing is skew, so its diagonal
vanishes. A nonzero input has a distinct partner with identical output. -/
theorem channel_isolation (I J : E →ₗᵢ[ℝ] E) (hI : ∀ x, I (I x) = -x)
    (hJ : ∀ x, J (J x) = -x) (hanti : ∀ x, I (J x) = -J (I x)) :
    (∀ x y, ⟪I x, J y⟫ = -⟪I y, J x⟫) ∧
    (∀ x, ⟪I x, J x⟫ = 0) ∧
    (∀ x, J (-J (I x)) = I x ∧
      (x ≠ 0 → -J (I x) ≠ x ∧ 0 < ⟪I x, J (-J (I x))⟫)) := by
  have skew (x y : E) : ⟪I x, J y⟫ = -⟪I y, J x⟫ := by
    rw [← I.inner_map_map (I x) (J y), hI, hanti, inner_neg_neg,
      ← J.inner_map_map x (J (I y)), hJ, inner_neg_right, real_inner_comm (I y)]
  have diag (x : E) : ⟪I x, J x⟫ = 0 := by linarith [skew x x]
  refine ⟨skew, diag, fun x => ?_⟩
  have hit : J (-J (I x)) = I x := by rw [map_neg, hJ, neg_neg]
  refine ⟨hit, fun hx => ?_⟩
  have hp : 0 < ⟪I x, J (-J (I x))⟫ := by
    rw [hit, real_inner_self_eq_norm_sq, I.norm_map]
    exact pow_pos (norm_pos_iff.mpr hx) 2
  exact ⟨fun h => by rw [h, diag] at hp; exact lt_irrefl _ hp, hp⟩

section Erasure
variable [FiniteDimensional ℝ E]

/-- Right composition with the orthogonal complement projector.
For S = span{s} and unit s this is W (1 - s sᵀ). -/
def peel (W : E →ₗ[ℝ] E) (S : Submodule ℝ E) : E →ₗ[ℝ] E :=
  W.comp (LinearMap.id - S.starProjection.toLinearMap)

theorem unit_peel (W : E →ₗ[ℝ] E) {s : E} (hs : ‖s‖ = 1) (x : E) :
    peel W (ℝ ∙ s) x = W (x - ⟪s, x⟫ • s) ∧
    (peel W (ℝ ∙ s) - W) x = -⟪s, x⟫ • W s ∧ peel W (ℝ ∙ s) s = 0 := by
  have h (y : E) : peel W (ℝ ∙ s) y = W (y - ⟪s, y⟫ • s) := by
    change W (y - (ℝ ∙ s).starProjection y) = _
    rw [Submodule.starProjection_unit_singleton ℝ hs]
  refine ⟨h x, ?_, ?_⟩
  · rw [LinearMap.sub_apply, h, map_sub, map_smul, neg_smul]
    abel
  · rw [h, real_inner_self_eq_norm_sq, hs, one_pow, one_smul, sub_self, map_zero]

/-- Rebase both the input and the output by Q. -/
def rebase (Q : E ≃ₗᵢ[ℝ] E) (W : E →ₗ[ℝ] E) : E →ₗ[ℝ] E :=
  Q.toLinearEquiv.toLinearMap.comp (W.comp Q.symm.toLinearEquiv.toLinearMap)

theorem peel_covariant (Q : E ≃ₗᵢ[ℝ] E) (W : E →ₗ[ℝ] E) (S : Submodule ℝ E) :
    peel (rebase Q W) (S.map Q.toLinearEquiv.toLinearMap) = rebase Q (peel W S) := by
  ext x
  change Q (W (Q.symm (x - (S.map Q.toLinearEquiv.toLinearMap).starProjection x))) =
    Q (W (Q.symm x - S.starProjection (Q.symm x)))
  rw [Submodule.starProjection_map_apply, map_sub, Q.symm_apply_apply]

theorem seed_peel_covariant (Q : E ≃ₗᵢ[ℝ] E) (W : E →ₗ[ℝ] E) (s : E) :
    peel (rebase Q W) (ℝ ∙ Q s) = rebase Q (peel W (ℝ ∙ s)) := by
  simpa only [Submodule.map_span, Set.image_singleton] using! peel_covariant Q W (ℝ ∙ s)

/-- All keys, including previously removed keys in a growing erasure set,
vanish together. Every orthogonal query keeps its original readout. -/
theorem joint_span (W : E →ₗ[ℝ] E) (keys : Set E) :
    (∀ x ∈ Submodule.span ℝ keys, peel W (Submodule.span ℝ keys) x = 0) ∧
    (∀ x ∈ (Submodule.span ℝ keys)ᗮ, peel W (Submodule.span ℝ keys) x = W x) := by
  constructor
  · intro x hx
    change W (x - (Submodule.span ℝ keys).starProjection x) = 0
    rw [Submodule.starProjection_eq_self_iff.mpr hx, sub_self, map_zero]
  · intro x hx
    change W (x - (Submodule.span ℝ keys).starProjection x) = W x
    rw [((Submodule.span ℝ keys).starProjection_apply_eq_zero_iff).mpr hx, sub_zero]

/-- With W = identity, erasing (1,0) and then (3/5,4/5) restores a
second coordinate of -12/25 at the first key. The joint peel erases both. -/
theorem overlapping_peels :
    ∃ s t : EuclideanSpace ℝ (Fin 2), ‖s‖ = 1 ∧ ‖t‖ = 1 ∧ ⟪s, t⟫ = 3 / 5 ∧
      peel LinearMap.id (ℝ ∙ s) s = 0 ∧
      (peel (peel LinearMap.id (ℝ ∙ s)) (ℝ ∙ t) s) 1 = -12 / 25 ∧
      peel LinearMap.id (Submodule.span ℝ {s, t}) s = 0 ∧
      peel LinearMap.id (Submodule.span ℝ {s, t}) t = 0 := by
  let s : EuclideanSpace ℝ (Fin 2) := !₂[1, 0]
  let t : EuclideanSpace ℝ (Fin 2) := !₂[3/5, 4/5]
  have hs : ‖s‖ = 1 := by
    have h : ⟪s, s⟫ = 1 := by
      rw [PiLp.inner_apply]
      norm_num [s, Fin.sum_univ_two]
    rw [real_inner_self_eq_norm_sq] at h
    nlinarith [norm_nonneg s]
  have ht : ‖t‖ = 1 := by
    have h : ⟪t, t⟫ = 1 := by
      rw [PiLp.inner_apply]
      norm_num [t, Fin.sum_univ_two]
    rw [real_inner_self_eq_norm_sq] at h
    nlinarith [norm_nonneg t]
  have hst : ⟪s, t⟫ = 3 / 5 := by norm_num [s, t, PiLp.inner_apply, Fin.sum_univ_two]
  have hj := (joint_span LinearMap.id {s, t}).1
  refine ⟨s, t, hs, ht, hst, (unit_peel LinearMap.id hs s).2.2, ?_,
    hj s (Submodule.subset_span (by simp)), hj t (Submodule.subset_span (by simp))⟩
  rw [(unit_peel _ ht _).1, (unit_peel _ hs _).1, real_inner_comm s t, hst]
  norm_num [s, t]

end Erasure
end

def node_no_self_support : NodeMeta :=
  { decl := ``no_self_support, rung := 0, kind := .proven, root := .mathematics,
    title := "A composed route cannot provide its own independent direct support",
    paper := "TwoHopChannelIsolation.lean" }

def node_defect_alignment : NodeMeta :=
  { decl := ``defect_alignment, rung := 0, kind := .proven, root := .mathematics,
    title := "On a unit probe, independently supported two-hop agreement bounds alignment and certifies rejection beyond tolerance",
    paper := "TwoHopChannelIsolation.lean" }

def node_routes_eq_of_spanning : NodeMeta :=
  { decl := ``routes_eq_of_spanning, rung := 0, kind := .proven, root := .mathematics,
    title := "Zero defect on a spanning set identifies the direct and composed transports",
    paper := "TwoHopChannelIsolation.lean" }

def node_blend_improves_iff : NodeMeta :=
  { decl := ``blend_improves_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A positive convex blend improves alignment exactly when the new overlap is higher",
    paper := "TwoHopChannelIsolation.lean" }

def node_step_growth : NodeMeta :=
  { decl := ``step_growth, rung := 0, kind := .proven, root := .mathematics,
    title := "A uniform positive effective-drive margin bounds each subtarget bistable_n3 Euler growth factor",
    paper := "TwoHopChannelIsolation.lean" }

def node_zero_stays_zero : NodeMeta :=
  { decl := ``zero_stays_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "A varying alignment cannot ignite zero under a nonnegative optional cap",
    paper := "TwoHopChannelIsolation.lean" }

def node_varying_ignites : NodeMeta :=
  { decl := ``varying_ignites, rung := 0, kind := .proven, root := .mathematics,
    title := "Under sustained supercritical drive a positive bistable_n3 seed reaches four fifths in finite time, with or without a cap at or above target",
    paper := "TwoHopChannelIsolation.lean" }

def node_channel_isolation : NodeMeta :=
  { decl := ``channel_isolation, rung := 0, kind := .proven, root := .mathematics,
    title := "Anticommuting orthogonal complex structures separate a common input but admit distinct-input collisions",
    paper := "TwoHopChannelIsolation.lean" }

def node_unit_peel : NodeMeta :=
  { decl := ``unit_peel, rung := 0, kind := .proven, root := .mathematics,
    title := "Unit-seed erasure removes the exact rank-one response and annihilates the seed",
    paper := "TwoHopChannelIsolation.lean" }

def node_peel_covariant : NodeMeta :=
  { decl := ``peel_covariant, rung := 0, kind := .proven, root := .mathematics,
    title := "Joint orthogonal erasure commutes with simultaneous orthogonal rebasing",
    paper := "TwoHopChannelIsolation.lean" }

def node_seed_peel_covariant : NodeMeta :=
  { decl := ``seed_peel_covariant, rung := 0, kind := .proven, root := .mathematics,
    title := "Single-key erasure commutes with simultaneous orthogonal rebasing",
    paper := "TwoHopChannelIsolation.lean" }

def node_joint_span : NodeMeta :=
  { decl := ``joint_span, rung := 0, kind := .proven, root := .mathematics,
    title := "Joint erasure annihilates the entire key span and preserves orthogonal readout",
    paper := "TwoHopChannelIsolation.lean" }

def node_overlapping_peels : NodeMeta :=
  { decl := ``overlapping_peels, rung := 0, kind := .proven, root := .mathematics,
    title := "Two overlapping unit peels restore a response at the first key while joint erasure removes both",
    paper := "TwoHopChannelIsolation.lean" }

end Foundation.Rung0.TwoHop
